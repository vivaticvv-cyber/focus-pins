"""FOCUS social: планирование постов Facebook и X в Buffer (по social.csv).

Запуск:
  python social_publish.py              обычный: запланировать в Buffer посты текущего дня (Киев)
  python social_publish.py --dry-run    только показать, что было бы сделано
  python social_publish.py --check      проверка связи: токен, каналы, пауза очереди, очереди (только чтение)
  python social_publish.py --lint       проверка готовых строк social.csv без обращения к Buffer
  python social_publish.py --plan [N]   план по дням и примерное время публикации на N дней (по умолчанию 30)

Дополняет Metricool (Facebook) и Typefully (X), а не заменяет их: их запланированные посты перечислены в
external_posts.csv (network, datetime, source). В дни, где у сети уже есть такой пост, Buffer не публикует.
Файл надо обновлять по живому расписанию Metricool/Typefully (раз в неделю).

Время: окна заданы в поясе США (America/New_York) — переход на зимнее время в США (1 нояб.) и в Европе (25 окт.)
учитывается сам. Минуты случайные (не кратны 5), час не повторяет часы предыдущих постов этой сети, поэтому
расписание выглядит как у человека. Для одного дня время детерминированно (план и боевой запуск совпадают).

Правила: Facebook — ссылки в теле поста нет, ссылка только в первом комментарии (колонка first_comment, токен {link});
X — ссылка в тексте не чаще чем в 1 из LINK_GAP_X постов; ссылки и код BF30 строит social.build_link.
Картинки: колонка image (images/social/...), строки со status=ready.
"""
import csv
import json
import os
import random
import sys
from datetime import date, datetime, time as dtime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import publish as P
import social as S

CONFIG = dict(
    ORG_ID=P.CONFIG["ORG_ID"],
    CHANNELS={"facebook": "6ac9c9376a5c39ccb66d4b86", "x": "6ac9c83c6a5c39ccb66d328e"},
    QUEUE_LIMIT=10,
    # Начало публикации через Buffer; можно переопределить переменными репозитория FB_START / X_START.
    START={"facebook": "2026-10-16", "x": "2026-10-16"},
    # (период в днях, номера дней периода, в которые публикуем)
    PATTERN={"facebook": (3, (0,)), "x": (1, (0,))},   # Facebook: Buffer каждый 3-й день (остальные дни — Metricool); X: каждый день, кроме дней Typefully (SKIP_BUSY_DAYS по external_posts.csv)
    # Часы публикации по времени США (Восток) -> вес. Будни: утро и обед/после обеда; выходные — только середина дня.
    HOURS_ET={
        "facebook": {8: 3, 9: 5, 10: 5, 11: 3, 12: 6, 13: 5, 14: 5, 15: 3, 16: 1},
        "x": {8: 3, 9: 4, 10: 3, 11: 4, 12: 6, 13: 6, 14: 5, 15: 3},
    },
    WEEKEND_HOURS_ET=(10, 11, 12, 13, 14),
    MIN_GAP_MIN=120,
    LEAD_MIN=20,
    RECENT_HOURS_N=3,        # час (ET) не повторяет часы трёх последних постов этой сети
    LINK_GAP_X=6,            # ссылка в тексте X не чаще чем раз в 7 постов
    LINK_GAP_X_SALE=2,       # в окне акции (26.11 10:00 — 1.12 10:00 Киев) ссылка в X примерно в каждом 3-м посте (решение владельца 3 нояб.)
    BF_PRE=("2026-11-05T00:00", "2026-11-26T10:00"),   # прогрев: посты акции (kind bf_pre / bf_any) не чаще чем через BF_PRE_GAP обычных
    BF_WIN=("2026-11-26T10:00", "2026-12-01T10:00"),   # окно акции: посты акции идут первыми (kind bf_win / bf_any / bf_last)
    BF_LAST_DAY="2026-11-30",                          # в этот день первым идёт kind bf_last
    BF_PRE_GAP=2,                                      # в прогрев пост акции через каждый второй пост сети
    SHOWCASE_GAP=3,          # витринные посты не чаще 1 из 4 в каждой сети
    X_LIMIT=280, X_LINK_LEN=23,
    FB_TEXT_MIN=180, FB_TEXT_MAX=700,
    HASHTAGS_MAX=2,
    SKIP_BUSY_DAYS=True,     # в дни, когда у сети уже есть пост Metricool/Typefully, Buffer не публикует
    # Пауза X (Twitter) из‑за предупреждения о видимости. До этой даты (включительно) X не планируем.
    ENGAGE_GAP=4,            # kind=engage (style solid/grad): не чаще 1 из 5 постов Facebook через Buffer
    X_PAUSE_UNTIL="2027-01-15",  # временная пауза из-за Buffer FORBIDDEN на X канал; владелец проверит токен/доступ
)
CSV = "social.csv"
EXTERNAL = "external_posts.csv"
ET = ZoneInfo("America/New_York")


def cfg(name):
    return CONFIG[name]

def x_paused(today=None):
    """True если сегодня ещё действует пауза X (включительно до X_PAUSE_UNTIL)."""
    until = (cfg("X_PAUSE_UNTIL") or "").strip()
    if not until:
        return False
    d = today or date.today()
    try:
        end = date.fromisoformat(until)
    except ValueError:
        return False
    return d <= end



# ------------------------------------------------------------------ CSV
def load(path=CSV):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rd = csv.DictReader(f)
        rows = [dict(r) for r in rd]
        header = list(rd.fieldnames or [])
    return rows, header


def save(rows, header, path=CSV):
    fields = list(header) + [c for c in S.FIELDS if c not in header]
    tmp = f"{path}.tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, restval="", extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, path)


def load_external(path=None):
    """{сеть: [datetime (Киев)]} запланированных внешних постов (Metricool/Typefully). Нет файла — пусто."""
    path = path or os.environ.get("EXTERNAL_CSV") or EXTERNAL
    ext = {n: [] for n in cfg("CHANNELS")}
    if not Path(path).exists():
        return ext
    with open(path, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            dt = P.parse_dt(r.get("datetime"))
            if dt and r.get("network") in ext:
                ext[r["network"]].append(dt)
    return ext


# ------------------------------------------------------------------ план по дням и время
def net_start(net):
    v = (os.environ.get("FB_START" if net == "facebook" else "X_START") or "").strip()
    return date.fromisoformat(v or cfg("START")[net])


def posts_for_day(net, day, external=None):
    k = (day - net_start(net)).days
    if k < 0:
        return 0
    period, slots = cfg("PATTERN")[net]
    if (k % period) not in slots:
        return 0
    if cfg("SKIP_BUSY_DAYS") and external and any(d.date() == day for d in external.get(net, ())):
        return 0
    return 1


def recent_hours(net, rows, external, before):
    """Часы (ET) последних постов сети — чтобы не повторять один и тот же час."""
    times = [P.parse_dt(r.get("scheduled_at")) for r in rows
             if r.get("network") == net and P.status(r) in ("scheduled", "published")]
    times += external.get(net, [])
    times = sorted(t for t in times if t and t < before)
    return {t.astimezone(ET).hour for t in times[-cfg("RECENT_HOURS_N"):]}


def make_time(net, day, now, taken, rng, avoid_hours=()):
    """Время поста для дня `day` (по Киеву) в окне по США; None, если не поместилось."""
    kyiv = P.kyiv()
    hours = dict(cfg("HOURS_ET")[net])
    if datetime.combine(day, dtime(12), tzinfo=kyiv).astimezone(ET).weekday() >= 5:
        hours = {h: w for h, w in hours.items() if h in cfg("WEEKEND_HOURS_ET")}
    preferred = {h: w for h, w in hours.items() if h not in avoid_hours} or hours
    lo = now + timedelta(minutes=cfg("LEAD_MIN")) if day == now.date() else None
    gap = timedelta(minutes=cfg("MIN_GAP_MIN"))
    for pool in (preferred, hours):
        hs = sorted(pool)
        ws = [pool[h] for h in hs]
        for _ in range(500):
            h = rng.choices(hs, ws)[0]
            m = rng.randrange(60)
            if m % 5 == 0:
                continue
            et_day = datetime.combine(day, dtime(12), tzinfo=kyiv).astimezone(ET).date()
            t = datetime.combine(et_day, dtime(h, m), tzinfo=ET).astimezone(kyiv)
            if t.date() != day or (lo and t < lo) or any(abs(t - x) < gap for x in taken):
                continue
            return t
    return None


# ------------------------------------------------------------------ выбор и сборка поста
def status(r):
    return P.status(r)


def _hist(rows, net):
    h = [r for r in rows if r["network"] == net and status(r) in ("scheduled", "published")]
    h.sort(key=lambda r: (P.parse_dt(r.get("scheduled_at")) or datetime.min.replace(tzinfo=timezone.utc), r["id"]))
    return h


def since_kind(rows, net, kind):
    n = 0
    for r in reversed(_hist(rows, net)):
        if r.get("kind") == kind:
            return n
        n += 1
    return n


def since_x_link(rows):
    n = 0
    for r in reversed(_hist(rows, "x")):
        if (r.get("link_key") or "").strip():
            return n
        n += 1
    return n


# --- Black Friday: посты акции выходят только в своё время (иначе «окно открыто» может выйти в декабре) ---
BF_LEGACY = {"SX026": "bf_pre", "SX027": "bf_any", "SX028": "bf_win", "SX029": "bf_win", "SX030": "bf_win",
             "SX031": "bf_any", "SX032": "bf_any", "SX033": "bf_any", "SX034": "bf_win"}


def bf_kind(r):
    """bf_pre / bf_win / bf_any / bf_last для постов акции, иначе ''. Старые строки — по таблице BF_LEGACY,
    любая другая строка с кодом BF30 в тексте считается bf_any."""
    k = (r.get("kind") or "").strip()
    if k in ("bf_pre", "bf_win", "bf_any", "bf_last"):
        return k
    if r["id"] in BF_LEGACY:
        return BF_LEGACY[r["id"]]
    if "BF30" in (r.get("text") or "") or "BF30" in (r.get("first_comment") or ""):
        return "bf_any"
    return ""


def _dt(s):
    return datetime.fromisoformat(s).replace(tzinfo=P.kyiv())


def bf_phase(when):
    """'pre' (16.11—26.11 10:00), 'win' (окно акции) или '' (вне акции)."""
    if when is None:
        return ""
    if _dt(cfg("BF_WIN")[0]) <= when < _dt(cfg("BF_WIN")[1]):
        return "win"
    if _dt(cfg("BF_PRE")[0]) <= when < _dt(cfg("BF_PRE")[1]):
        return "pre"
    return ""


def since_bf(rows, net):
    n = 0
    for r in reversed(_hist(rows, net)):
        if bf_kind(r):
            return n
        n += 1
    return n


def choose(rows, net, when=None):
    """Обычные посты идут по возрастанию id; витринные (showcase) вставляются не чаще 1 из SHOWCASE_GAP+1.
    Посты акции (BF30): вне 16.11—1.12 не выходят; в прогрев — не чаще чем через BF_PRE_GAP обычных;
    в окне акции — первыми (в последний день — bf_last)."""
    phase = bf_phase(when)
    last_day = when is not None and when.date().isoformat() == cfg("BF_LAST_DAY") and phase == "win"
    ok_kinds = {"pre": ("bf_pre", "bf_any"), "win": ("bf_win", "bf_any", "bf_last")}.get(phase, ())
    if net == "x" and x_paused():
        return []
    cands = sorted((r for r in rows if r["network"] == net and status(r) == "ready"
                    and not r["id"].startswith("M")), key=lambda r: r["id"])      # M-строки — для Metricool; expired/другие статусы игнорируются
    cands = [r for r in cands if not bf_kind(r) or bf_kind(r) in ok_kinds]
    if not last_day:
        cands = [r for r in cands if bf_kind(r) != "bf_last"]
    xl = since_x_link(rows) if net == "x" else 0
    gap = cfg("LINK_GAP_X_SALE") if phase == "win" else cfg("LINK_GAP_X")

    def link_ok(r):
        return not (net == "x" and (r.get("link_key") or "").strip() and xl < gap)

    bf = [r for r in cands if bf_kind(r) and link_ok(r)]
    if last_day:
        lastp = [r for r in bf if bf_kind(r) == "bf_last"]
        if lastp:
            return lastp[0]
    if bf and (phase == "win" or (phase == "pre" and since_bf(rows, net) >= cfg("BF_PRE_GAP"))):
        # в окне сначала посты со ссылкой, если ссылка сейчас допустима и в последних постах её не было
        linked = [r for r in bf if (r.get("link_key") or "").strip()] if (net == "x" and phase == "win") else []
        return (linked or bf)[0]
    # engage (solid/grad) НЕ публикуем через Buffer автоматически.
    # Владелец постит их вручную в ADHD-группы. Картинки генерируются, status=ready остаётся.
    # eng = [r for r in cands if r.get("kind") == "engage" and (r.get("style") or "").strip() in ("solid", "grad")]
    # if eng and net == "facebook" and since_kind(rows, net, "engage") >= cfg("ENGAGE_GAP"):
    #     return eng[0]
    show = [r for r in cands if r.get("kind") == "showcase" and link_ok(r)]
    if show and since_kind(rows, net, "showcase") >= cfg("SHOWCASE_GAP"):
        return show[0]
    for r in cands:
        if r.get("kind") not in ("showcase", "engage") and not bf_kind(r) and link_ok(r):
            return r
    return show[0] if show else None


def compose_text(r, when):
    """(текст поста, первый комментарий или '')."""
    net = r["network"]
    text = (r.get("text") or "").strip()
    fc = (r.get("first_comment") or "").strip()
    key = (r.get("link_key") or "").strip()
    link = S.build_link(key, net, r["id"], r.get("kind") or "post", when) if key else ""
    if net == "facebook":
        return text, (fc.replace("{link}", link) if fc else "")
    return (f"{text} {link}".strip() if link else text), ""


def x_length(text):
    """X считает любую ссылку как 23 символа."""
    words = text.split(" ")
    return sum(cfg("X_LINK_LEN") if w.startswith("http") else len(w) for w in words) + max(len(words) - 1, 0)


def validate(r, root=".", when=None):
    errs = []
    net = r["network"]
    if net not in cfg("CHANNELS"):
        return [f"неизвестная сеть {net!r}"]
    text, fc = compose_text(r, when or P.now_kyiv())
    if not text:
        errs.append("пустой текст")
    if net == "x" and x_length(text) > cfg("X_LIMIT"):
        errs.append(f"текст X {x_length(text)} симв. > {cfg('X_LIMIT')}")
    if net == "facebook":
        tmin = 20 if r.get("kind") == "engage" else cfg("FB_TEXT_MIN")
        if not tmin <= len(text) <= cfg("FB_TEXT_MAX"):
            errs.append(f"текст Facebook {len(text)} симв. (нужно {tmin}–{cfg('FB_TEXT_MAX')})")
        if "http" in text:
            errs.append("ссылка в теле поста Facebook (она должна быть только в первом комментарии)")
    tags = [w for w in (r.get("text") or "").split() if w.startswith("#")]
    if len(tags) > cfg("HASHTAGS_MAX"):
        errs.append(f"хэштегов {len(tags)} (нужно не больше {cfg('HASHTAGS_MAX')})")
    key = (r.get("link_key") or "").strip()
    if key and key not in S.LINKS:
        errs.append(f"неизвестный link_key {key!r}")
    if "{link}" in (r.get("first_comment") or "") and not key:
        errs.append("в first_comment есть {link}, но link_key пуст")
    img = (r.get("image") or "").strip()
    if not img:
        errs.append("не указана картинка")
    elif not Path(root, img).exists():
        errs.append(f"нет файла {img}")
    return errs


# ------------------------------------------------------------------ Buffer
def image_url(rel):
    return f"https://raw.githubusercontent.com/{P.REPO}/{P.BRANCH}/{rel}"


def create_social(client, *, net, text, first_comment, image_rel, due_utc, use_first_comment=True):
    """Создаёт пост в Buffer. Для Facebook first_comment — платная фича; при Free-плане
    выставляем use_first_comment=False и ссылку не кладём в комментарий."""
    inp = {
        "channelId": cfg("CHANNELS")[net],
        "text": text,
        "schedulingType": "automatic",
        "mode": "customScheduled",
        "dueAt": due_utc,
        "assets": [{"image": {"url": image_url(image_rel)}}],
    }
    if net == "facebook":
        meta = {"type": "post"}
        if first_comment and use_first_comment:
            meta["firstComment"] = first_comment
        inp["metadata"] = {"facebook": meta}
    data = client.graphql(P.CREATE_POST, {"input": inp}, mutation=True)
    res = data.get("createPost") or {}
    post = res.get("post")
    if post and post.get("id"):
        return post["id"], post.get("dueAt")
    raise P.BufferError(f"{res.get('__typename', 'MutationError')}: {res.get('message', 'неизвестная ошибка')}")


def fetch_scheduled(client, channel_id):
    q = ("query { posts(first: 50, input: {organizationId: %s, sort: [{field: dueAt, direction: ASC}], filter: {channelIds: [\"%s\"], statuses: [scheduled]}}) { edges { node { id dueAt } } } }" % (cfg("ORG_ID"), channel_id))
    data = client.graphql(q)
    posts = data.get("posts", {}).get("edges", [])
    return [e["node"] for e in posts]


def check_connection(client):
    """Проверка токена и каналов. Возвращает True если всё ок."""
    try:
        data = client.graphql("query { me { id name } }")
        me = data.get("me")
        if not me:
            print("::error::Не удалось получить me")
            return False
        print(f"OK: {me.get('name')} ({me.get('id')})")
        for net, cid in cfg("CHANNELS").items():
            posts = fetch_scheduled(client, cid)
            print(f"{net}: {len(posts)} scheduled")
        return True
    except Exception as e:
        print(f"::error:: {e}")
        return False


def run(mode, client=None):
    rows, header = load()
    external = load_external()
    today = P.now_kyiv()
    d = today.date()
    planned = 0
    for net in cfg("CHANNELS"):
        if net == "x" and x_paused(today.date()):
            print(f"[{net}] пауза до {cfg('X_PAUSE_UNTIL')} включительно — сегодня не публикуем")
            continue
        n = posts_for_day(net, d, external)
        if not n:
            continue
        chosen = choose(rows, net, today)
        if not chosen:
            print(f"[{net}] нет подходящего ready поста")
            continue
        errs = validate(chosen)
        if errs:
            print(f"[{net}] {chosen['id']} ошибки: {errs}")
            continue
        when = make_time(net, d, today, [], random.Random(f"social-{net}-{d.isoformat()}"),
                         recent_hours(net, rows, external, today))
        if not when:
            print(f"[{net}] не удалось выбрать время")
            continue
        text, fc = compose_text(chosen, when)
        due_utc = when.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        if mode == "dry-run":
            print(f"[{net}] would post {chosen['id']} at {when} ({due_utc})")
            planned += 1
            continue
        try:
            post_id, due = create_social(client, net=net, text=text, first_comment=fc,
                                         image_rel=chosen["image"], due_utc=due_utc)
            chosen["status"] = "scheduled"
            chosen["scheduled_at"] = due or due_utc
            chosen["buffer_id"] = post_id
            save(rows, header)
            print(f"[{net}] scheduled {chosen['id']} -> {post_id}")
            planned += 1
        except Exception as e:
            print(f"[{net}] error {chosen['id']}: {e}")
    return 0 if planned or mode == "dry-run" else 0


def lint():
    rows, _ = load()
    errs = 0
    for r in rows:
        if P.status(r) != "ready":
            continue
        e = validate(r)
        if e:
            print(f"{r['id']}: {e}")
            errs += 1
    print(f"ready с замечаниями: {errs}")
    return 1 if errs else 0


def print_plan(days=30):
    external = load_external()
    today = P.now_kyiv()
    d0 = min(net_start(n) for n in cfg("CHANNELS"))
    d0 = max(d0, today.date())
    print("дата         Facebook                          X       (B = Buffer, время Киев/ET; m, t = Metricool, Typefully)")
    tot = {n: 0 for n in cfg("CHANNELS")}
    chron = {n: list(external.get(n, [])) for n in cfg("CHANNELS")}
    for i in range(days):
        d = d0 + timedelta(days=i)
        cells = []
        for net in ("facebook", "x"):
            c = ""
            if posts_for_day(net, d, external):
                prev = sorted(x for x in chron[net] if x.date() < d)[-cfg("RECENT_HOURS_N"):]
                t = make_time(net, d, today - timedelta(days=2), [], random.Random(f"social-{net}-{d.isoformat()}"),
                              {x.astimezone(ET).hour for x in prev})
                c = f"B {t:%H:%M}/{t.astimezone(ET):%H:%M}" if t else "B ?"
                if t:
                    chron[net].append(t)
                tot[net] += 1
            ext = [e for e in external.get(net, []) if e.date() == d]
            if ext:
                c += (" " if c else "") + ("m" if net == "facebook" else "t") + f" {ext[0]:%H:%M}"
            cells.append(c)
        print(f"{d} {d:%a}  {cells[0]:<32} {cells[1]}")
    print(f"Всего за {days} дн. через Buffer: Facebook {tot['facebook']}, X {tot['x']}")


def main(argv):
    if "--plan" in argv:
        i = argv.index("--plan")
        print_plan(int(argv[i + 1]) if len(argv) > i + 1 and argv[i + 1].isdigit() else 30)
        return 0
    if "--lint" in argv:
        return lint()
    token = (os.environ.get("BUFFER_TOKEN") or "").strip()
    client = P.BufferClient(token) if token else None
    try:
        if "--check" in argv:
            if not client:
                print("::error::BUFFER_TOKEN не задан")
                return 1
            return 0 if check_connection(client) else 1
        if "--dry-run" in argv:
            return run("dry-run", client=client)
        if not client:
            print("::error::BUFFER_TOKEN не задан")
            return 1
        return run("run", client=client)
    except P.BufferAuthError as e:
        print(f"::error::Buffer отклонил ключ: {e}. Проверьте секрет BUFFER_TOKEN.")
        return 1
    except P.BufferError as e:
        print(f"::error::Buffer: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
