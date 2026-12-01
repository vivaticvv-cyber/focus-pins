#!/usr/bin/env python3
"""trim_hashtags.py — приводит хэштеги в неопубликованных пинах к правилу SEO «0–2».

Что делает
  * Работает только со строками pins.csv, у которых status = new или ready
    (scheduled / published НЕ трогает: они уже в Buffer или на Pinterest).
  * Меняет только колонку description: убирает хвостовой блок хэштегов и
    оставляет не более MAX_TAGS (по умолчанию 2).
  * Приоритет: сначала конкретные тематические теги (#BrainDump, #PrintAtHome...),
    затем общие (#ADHDTips, #Focus, #ADHD). Порядок внутри группы сохраняется.
  * Если после обрезки описание стало короче DESC_MIN (300, лимит lint) —
    строка НЕ меняется и попадает в отчёт «пропущены (слишком короткие)».
    Дописывать текст автоматически нельзя: это решение Грока.
  * Список пропущенных id пишется в trim_hashtags_skipped.csv.
  * Остальные колонки и формат CSV (кодировка, переводы строк, кавычки) не меняет.

Использование (из корня репозитория focus-pins)
  python3 trim_hashtags.py                 # сухой прогон: только отчёт, файл не меняется
  python3 trim_hashtags.py --apply         # записать pins.csv (сделает pins.csv.bak)
  python3 trim_hashtags.py --max-tags 1    # другой лимит
  python3 trim_hashtags.py --path other.csv

После --apply:  python3 publish.py --lint
Рекомендуется также в publish.py (CONFIG) поставить HASHTAGS_MAX=2, чтобы lint
ловил нарушения в будущих партиях:
  sed -i 's/HASHTAGS_MAX=4/HASHTAGS_MAX=2/' publish.py
"""
import argparse, csv, re, shutil, sys

DESC_MIN = 300
GENERIC = {"#adhd", "#adhdtips", "#focus"}          # общие теги: убираем первыми
TAIL_RE = re.compile(r"(?:\s+#\w+)+\s*$")           # хвостовой блок хэштегов
TAG_RE = re.compile(r"#\w+")


def pick(tags, k):
    """Выбрать k тегов: сначала конкретные, потом общие; порядок в группах сохраняется."""
    specific = [t for t in tags if t.lower() not in GENERIC]
    generic = [t for t in tags if t.lower() in GENERIC]
    chosen = (specific + generic)[:k]
    return [t for t in tags if t in chosen]          # вернуть исходный порядок


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--path", default="pins.csv")
    ap.add_argument("--max-tags", type=int, default=2)
    ap.add_argument("--apply", action="store_true", help="записать изменения (по умолчанию — только отчёт)")
    a = ap.parse_args()

    raw = open(a.path, "rb").read()
    eol = "\r\n" if b"\r\n" in raw else "\n"
    with open(a.path, encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f)
        fields = rd.fieldnames
        rows = list(rd)

    changed, short, untouched_nontail = [], [], []
    for r in rows:
        if r["status"] not in ("new", "ready"):
            continue
        d = r["description"]
        tags = TAG_RE.findall(d)
        if len(tags) <= a.max_tags:
            continue
        m = TAIL_RE.search(d)
        if not m or len(TAG_RE.findall(m.group(0))) != len(tags):
            untouched_nontail.append(r["id"])        # хэштеги не только в конце — вручную
            continue
        keep = pick(tags, a.max_tags)
        body = d[:m.start()].rstrip()
        new = body + ((" " + " ".join(keep)) if keep else "")
        if len(new) < DESC_MIN:
            short.append((r["id"], len(d), len(new)))
            continue
        changed.append((r["id"], len(tags), len(keep), len(d), len(new)))
        r["description"] = new

    print(f"Файл: {a.path}; лимит тегов: {a.max_tags}")
    print(f"Будет изменено строк: {len(changed)}")
    print(f"Пропущено (после обрезки < {DESC_MIN} знаков): {len(short)}")
    if short:
        with open("trim_hashtags_skipped.csv", "w", encoding="utf-8", newline="") as sf:
            sw = csv.writer(sf)
            sw.writerow(["id", "len_now", "len_after_trim"])
            sw.writerows(short)
        print("   список id → trim_hashtags_skipped.csv (длина до/после; нужно дописать 1 предложение пользы или решить, что 280–299 допустимо)")
    print(f"Пропущено (хэштеги не в конце описания): {len(untouched_nontail)} {untouched_nontail}")
    for c in changed[:5]:
        print(f"   пример id {c[0]}: тегов {c[1]}→{c[2]}, длина {c[3]}→{c[4]}")

    if not a.apply:
        print("\nСухой прогон: файл не изменён. Для записи добавьте --apply.")
        return
    shutil.copyfile(a.path, a.path + ".bak")
    with open(a.path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator=eol)
        w.writeheader()
        w.writerows(rows)
    print(f"\nЗаписано. Резервная копия: {a.path}.bak. Проверьте: python3 publish.py --lint")


if __name__ == "__main__":
    sys.exit(main())
