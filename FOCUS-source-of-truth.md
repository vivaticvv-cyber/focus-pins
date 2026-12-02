# FOCUS — Source of Truth (единый актуальный снимок проекта)

**Обновлено:** 02 декабря 2026, ~03:40 EET (Grok — trim_hashtags)  
**Назначение:** единый источник правды для Grok и Claude.  
Claude: при получении этого файла или ссылки на него в репозитории — синхронизируй свои project docs / memory / handoff с ним. Не спрашивай владельца то, что уже здесь. При расхождении приоритет у этого файла + живой `ops/status.md` / `ops/auto-status.md` в репо.

**Репозиторий:** https://github.com/vivaticvv-cyber/focus-pins  
**Gumroad:** https://vivatic.gumroad.com  
**Сайт:** https://focus-mini.pages.dev  

---

## 1. Главная цель и ограничения

- **Единственная метрика успеха:** платные продажи на Gumroad.
- Максимум автоматизации, минимум участия владельца (только исключения: токены, цены, редкие решения, metrics screenshots).
- Аудитория: люди с ADHD. Тон всегда спокойный, без стыда, без FOMO, один маленький шаг, без медицинских обещаний.

**Daily report rule (с 26.11, усилено 27.11):**  
Автоматизация «FOCUS daily ops check» (04:30 Kyiv) **не присылает** утренний отчёт владельцу, если всё в порядке (Actions зелёные, запас ≥21 день, 0 rejects, root чистый).  
В нормальные дни отвечает только «OK idle…» (notification = off).  
Полный отчёт владельцу — **только** при аварии, красном Action, низком запасе, leftover-файлах или когда нужно действие владельца.  
Внутренние файлы (ops/status.md, ops/log.md) обновляются всегда.

**Правило загрузки в репозиторий (с 29.11.2026):**  
Grok **никогда** не загружает в репозиторий файлы размером >18 КБ напрямую (это приводит к повреждению). Все файлы >18 КБ загружает только владелец вручную. Мелкие файлы (≤18 КБ) Grok может пушить сам, но предпочтительно тоже через владельца.

---

## 2. Продукты (live)

| Продукт | URL | Цена | Статус |
|---------|-----|------|--------|
| FOCUS Starter (7 Gentle Days) | https://vivatic.gumroad.com/l/focus-starter | Free | Live, lead-magnet |
| Soft Structure Printable (3 размера) | https://vivatic.gumroad.com/l/soft-structure-printable | $5 | Live, entry paid |
| FOCUS HTML (one-task) | https://vivatic.gumroad.com/l/seqen | $9 | Live |
| Soft Structure PRO | (см. storefront) | $29 | Live |
| Premium / другие | storefront | — | Live |

**Приоритет ссылок в пинах (сейчас):**  
60–70 % новых пинов → free Starter или $5 Soft Structure Printable.  
Остальное — tips с мягким мостом на free.

**LINKS fallback в publish.py (с 20.11.2026):**  
- info: Starter 55 / Soft Structure $5 25 / pages.dev 12 / dwshkr 8  
- promo: Starter 40 / Soft Structure $5 40 / seqen 12 / pages.dev 8  
Явная ссылка в CSV всегда побеждает fallback.

Workflows (email follow-up): Starter workflow в DRAFT (нужно ≥$100 earnings + payout, чтобы Publish). Mini deferred.

**BF30 закрыт:** окно 08–30.11.2026. После 01.12 10:00 Kyiv код BF30 выключен в Gumroad. Баннер на /products скрыт. Баннер на главной скрывается после 01.12 23:59 (логика inclusive).

---

## 3. Текущий статус (01.12.2026)

**Pinterest / pins.csv**
- Строк: **636**
- Статусы (ops/auto-status 30.11): new 177, published 383, ready 72, scheduled 4
- Неопубликованных info (new+ready): ~152 → запас **~36 дней** (>21, норма)
- Next batch due: **2026-12-02**
- Root чист, 0 rejects
- **MAX_PER_DAY = 6** (постоянно с 27.11.2026)
- CHANNEL_ID: `6aeb6ecfe29c69a17160459d`
- 10+ досок (включая «ADHD Calm Window — BF30»), altText включён
- HASHTAGS_MIN=0, HASHTAGS_MAX=4 (снижение до 2 отложено: lint проверяет все строки, включая published; после trim на new/ready чистый с MAX=4)
- **trim_hashtags 02.12 выполнен локально:** 70 строк new/ready обрезаны до ≤2 тегов; 71 коротких после trim получили Free-CTA («Download the free FOCUS Starter…») и тоже обрезаны. new/ready теперь все ≥300 и ≤2 тегов. lint чистый.
- **PRIORITY_IDS=(701, 722), PRIORITY_MAX_PER_DAY=3** — продуктовые пины Starter/$5 выходят в приоритете

**BF30**
- Active phase 26–30.11 завершена.
- Date-filter в publish.py работает (BF_WINDOW до 2026-11-30).
- 01.12: убрать BF30 из описаний профилей / страниц / баннера (в процессе).

**Gumroad (на 27.11)**
- Free Starter downloads: **6** (из них 4 с Facebook mid-Nov).
- Paid sales: **0**.
- Источники (16.09–25.11): прямые/почта 195, Facebook 31, Gumroad 24, pages.dev 6. **Pinterest в источниках не виден**.

**Сайт**
- focus-mini.pages.dev: homepage + /products indexed, Product schema OK, favicon live.
- Sitemap на shared Cloudflare-домене «Не получено» — нормально.
- **Прогресс SEO 01.12:** в выдаче Google по запросам уже отображается favicon сайта focus-mini.pages.dev.

**Метрики (последний полный срез 31.10; weekly top-pins 23.11)**
- Paid sales = 0
- Winners = free Starter / explicit Free + list-format + **product-mockup**
- Медиана показов ~9 на пин/месяц; исходящих кликов крайне мало.
- Срез post-BF запланирован на 05.12 (автоматизация).

---

## 4. SEO-правила пинов + lint (обязательно)

Полный файл: `FOCUS-pinterest-seo-rules.md`.  
Банк ключей v3: `FOCUS-pinterest-keywords-2026-11-27.md`.

**Кратко:**
- **pin_title:** основная поисковая фраза **в начале**.
- **description:** keyword-first + польза + мягкий CTA.
- **Hashtags: цель 0–2.** Lint сейчас 0–4; после trim 02.12 → 0–2.
- 60–70% пинов на free Starter / $5 Soft Structure.
- List-формат и **product-mockup** предпочтительны.
- Описание ≥ 320 знаков с запасом.

---

## 5. Диагноз Pinterest (Claude 27.11 + Grok 29.11)

**Главный найденный дефект:** заголовок обещает продукт, картинка его не показывает.

**Что делаем:** партия **701–722** (product-mockup) + PRIORITY → измерение 14.12 и 21.12.

---

## 6. Ключевые документы

| Файл | Где | Что |
|------|-----|-----|
| FOCUS-source-of-truth.md | репо root + artifacts | Единый снимок (этот файл) |
| FOCUS-pinterest-seo-rules.md | репо + artifacts | Полные SEO-правила |
| FOCUS-pinterest-keywords-2026-11-27.md | репо / artifacts | Банк ключей v3 |
| ops/status.md + ops/auto-status.md | **репо** | Живой STATUS / числа |
| publish.py | репо | MAX_PER_DAY=6, PRIORITY_IDS, LINKS, BF-filter |

---

## 7. Роли

- **Grok:** партии пинов, SEO, мониторинг, source-of-truth, Automations. Файлы >18 КБ — только через владельца.
- **Claude:** Metricool + Typefully, external_posts, стратегия/ревью.
- **Владелец:** только исключения (токены, большие файлы, скриншоты Analytics, тексты профилей).

---

## 8. Ближайшие действия (автоматизации)

- **02.12 03:00** social.csv dead BF → expired
- **02.12 03:30** trim_hashtags выполнен (70 обрезано + 71 с Free-CTA). HASHTAGS_MAX=2 отложен (см. статус). Владелец загружает pins.csv.trimmed + обновлённый source-of-truth.
- **02.12 04:00** next pin batch ≥40 SEO
- **02.12 07:30** post-BF banner check + Gumroad covers
- **05.12 07:00** metrics checkpoint + точные инструкции по скриншотам

---

## 9. Инструкция для Claude

```
Синхронизируй project docs с FOCUS-source-of-truth.md (01.12.2026 ~11:00 EET или новее).
- pins=636, stock ~36d, MAX_PER_DAY=6, next batch 02.12.
- PRIORITY_IDS=(701,722) live.
- HASHTAGS_MAX остаётся 4 до решения по lint на published; trim на new/ready сделан 02.12.
- BF30 закрыт. Favicon уже в Google SERP.
- Grok не пушит файлы >18 КБ.
```

---

*Grok обновляет этот файл после значимых изменений.*
