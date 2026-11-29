# FOCUS — Source of Truth (единый актуальный снимок проекта)

**Обновлено:** 29 ноября 2026, ~10:00 EET (Grok)  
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

---

## 3. Текущий статус (29.11.2026)

**Pinterest / pins.csv**
- Строк: **614**
- Статусы (ops/auto-status 29.11): new 177, published 371, ready 61, scheduled 5
- Неопубликованных info (new+ready): ~149 → запас **~35 дней** (>21, норма)
- Next batch due: **2026-12-02**
- Root чист, 0 rejects
- **MAX_PER_DAY = 6** (постоянно с 27.11.2026)
- CHANNEL_ID: `6aeb6ecfe29c69a17160459d`
- 10+ досок (включая «ADHD Calm Window — BF30»), altText включён
- HASHTAGS_MIN=0, HASHTAGS_MAX=4
- **PRIORITY_IDS=(701, 722), PRIORITY_MAX_PER_DAY=3** (патч 29.11) — продуктовые пины Starter/$5 выходят в приоритете

**BF30**
- Active phase 26–30.11: владелица создала доску «ADHD Calm Window — BF30» + разместила 6 пинов (подтверждено 27.11).
- Date-filter в publish.py работает.
- После 01.12: убрать BF30 из описаний профилей.

**Gumroad (на 27.11)**
- Free Starter downloads: **6** (из них 4 с Facebook mid-Nov).
- Paid sales: **0**.
- Источники (16.09–25.11): прямые/почта 195, Facebook 31, Gumroad 24, pages.dev 6. **Pinterest в источниках не виден**.

**Сайт**
- focus-mini.pages.dev: homepage + /products indexed, Product schema OK, favicon live.
- Sitemap на shared Cloudflare-домене «Не получено» — нормально.

**Метрики (последний полный срез 31.10; weekly top-pins 23.11)**
- Paid sales = 0
- Winners = free Starter / explicit Free + list-format + **product-mockup**
- Медиана показов ~9 на пин/месяц; исходящих кликов крайне мало.

---

## 4. SEO-правила пинов + lint (обязательно)

Полный файл: `FOCUS-pinterest-seo-rules.md`.  
Банк ключей v3: `FOCUS-pinterest-keywords-2026-11-27.md` (Trends + autocomplete, 27.11).

**Кратко:**
- **pin_title:** основная поисковая фраза **в начале**.
- **description:** keyword-first + польза + мягкий CTA.
- **Hashtags: цель для новых партий 0–2.** Lint допускает 0–4.
- 60–70% пинов на free Starter / $5 Soft Structure.
- List-формат и **product-mockup** предпочтительны.
- **CSV-формат:** каждое текстовое поле в двойных кавычках.

**Предпроверка перед отправкой партии (критично):**
1. Сверить **все** title и pin_title новой партии со всем pins.csv.
2. Локально: `python publish.py --lint` + тестовый merge.
3. После Merge смотреть **batches/_report.md**.
4. Для правок publish.py: брать **текущий** файл из репо.

---

## 5. Диагноз Pinterest (Claude 27.11 + Grok 29.11)

**Главный найденный дефект:** заголовок обещает продукт, картинка его не показывает. Реальных страниц free Starter и $5 Soft Structure на картинках почти не было (только Premium $29).

**Что делаем:**
1. Партия **701–722** (22 продуктовых пина с реальными страницами Starter/$5) + патч PRIORITY в publish.py → выходят в ближайшие ~8 дней.
2. Измерение когорты 14.12 и 21.12 (показы, клики, outbound).
3. Дальше — больше product-mockup + узкие ключевые доски + обновлённый банк ключей.

**Что НЕ подтверждено:** тихий фильтр качества аккаунта, ограничения (Центр жалоб пуст).

---

## 6. Ключевые документы

| Файл | Где | Что |
|------|-----|-----|
| FOCUS-source-of-truth.md | репо root + artifacts | Единый снимок (этот файл) |
| FOCUS-pinterest-seo-rules.md | репо + artifacts | Полные SEO-правила |
| FOCUS-pinterest-keywords-2026-11-27.md | репо / artifacts | Банк ключей v3 |
| FOCUS-claude-note-2026-11-27-pinterest.md | artifacts | Полный диагноз и план |
| FOCUS-sales-strategy-2026-10-31.md | artifacts | Стратегия продаж |
| ops/status.md + ops/auto-status.md | **репо** | Живой STATUS / числа |
| publish.py | репо | MAX_PER_DAY=6, PRIORITY_IDS, LINKS, BF-filter, HASHTAGS 0–4 |

---

## 7. Роли

- **Grok:** партии пинов (CSV), SEO, мониторинг, обновление source-of-truth, Automations. Предпроверка title vs pins.csv обязательна. Файлы >18 КБ — только через владельца.
- **Claude:** Metricool + Typefully, external_posts, стратегия/ревью, тесты скриптов, product-mockup генерация.
- **Владелец:** только исключения (токены, ручная загрузка больших файлов, редкие решения).

---

## 8. Ближайшие действия

1. **Сейчас (29–30.11):** загрузить в репо восстановленный FOCUS-source-of-truth.md + README.md + исправленный publish.py + партию 701 (CSV + images + product_specs).
2. После merge партии 701: Daily/Autopilot подхватят PRIORITY — пины 701–722 выйдут первыми (≤3/день).
3. **14.12** — первая оценка когорты product-пинов.
4. **21.12** — решение: продолжать product-mockup или пересматривать объём/темы.
5. После 01.12: убрать BF30 из описаний профилей.
6. Поддерживать запас info >21 дня. Следующая обычная партия — к 02.12.

---

## 9. Инструкция для Claude (копировать)

```
Синхронизируй все свои project documents / memory / handoff по FOCUS с файлом FOCUS-source-of-truth.md (актуальная версия от Grok, 29.11.2026 или новее).

Это единый source of truth. 
- Статус 29.11: pins=614, stock ~35d, MAX_PER_DAY=6, next batch 02.12.
- PRIORITY_IDS=(701,722) PRIORITY_MAX_PER_DAY=3 live после загрузки publish.py.
- Главный дефект Pinterest: нет product-mockup для free Starter / $5 → исправляем партией 701–722.
- Free Starter downloads = 6; paid = 0; Pinterest в источниках Gumroad не виден.
- Правило: Grok не загружает в репо файлы >18 КБ (только через владельца).
- При расхождении приоритет у source-of-truth + живые ops/* в репозитории.
```

---

*Grok обновляет этот файл после значимых изменений. Копия в корне репозитория как `FOCUS-source-of-truth.md`.*
