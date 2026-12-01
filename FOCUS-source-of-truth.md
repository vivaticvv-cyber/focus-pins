# FOCUS — Source of Truth (единый актуальный снимок проекта)

**Обновлено:** 01 декабря 2026, ~10:00 EET (Grok)  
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

**BF30 закрыт:** окно 08–30.11.2026. После 01.12 10:00 Kyiv код BF30 должен быть выключен в Gumroad, тексты акции убраны со страниц и баннера.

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
- HASHTAGS_MIN=0, HASHTAGS_MAX=4 (будет снижено до 2 после trim)
- **PRIORITY_IDS=(701, 722), PRIORITY_MAX_PER_DAY=3** — продуктовые пины Starter/$5 выходят в приоритете

**BF30**
- Active phase 26–30.11 завершена. Владелица создала доску + 6 пинов.
- Date-filter в publish.py работает (BF_WINDOW до 2026-11-30).
- 01.12: убрать BF30 из описаний профилей / страниц / баннера.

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
- Нужны свежие скриншоты владельца: Pinterest Analytics 30d, Gumroad Analytics, GSC (после BF).

---

## 4. SEO-правила пинов + lint (обязательно)

Полный файл: `FOCUS-pinterest-seo-rules.md`.  
Банк ключей v3: `FOCUS-pinterest-keywords-2026-11-27.md` (Trends + autocomplete, 27.11).

**Кратко:**
- **pin_title:** основная поисковая фраза **в начале**.
- **description:** keyword-first + польза + мягкий CTA.
- **Hashtags: цель 0–2.** Lint сейчас допускает 0–4; после trim + правки CONFIG будет 0–2.
- 60–70% пинов на free Starter / $5 Soft Structure.
- List-формат и **product-mockup** предпочтительны.
- **CSV-формат:** каждое текстовое поле в двойных кавычках.
- Описание ≥ 320 знаков с запасом (чтобы после обрезки хэштегов ≥ 300).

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
| FOCUS-pinterest-keywords-2026-11-27.md | репо / artifacts | Банк клюей v3 |
| FOCUS-claude-note-2026-11-27-pinterest.md | artifacts | Полный диагноз и план |
| FOCUS-sales-strategy-2026-10-31.md | artifacts | Стратегия продаж |
| ops/status.md + ops/auto-status.md | **репо** | Живой STATUS / числа |
| publish.py | репо | MAX_PER_DAY=6, PRIORITY_IDS, LINKS, BF-filter, HASHTAGS 0–4 |

---

## 7. Роли

- **Grok:** партии пинов (CSV), SEO, мониторинг, обновление source-of-truth, Automations. Предпроверка title vs pins.csv обязательна. Файлы >18 КБ — только через владельца.
- **Claude:** Metricool + Typefully, external_posts, стратегия/ревью, тесты скриптов, product-mockup генерация.
- **Владелец:** только исключения (токены, ручная загрузка больших файлов, редкие решения, скриншоты Analytics).

---

## 8. Ближайшие действия (01–02.12)

1. **01.12 утро (до/после 10:00 Kyiv):** убедиться, что код BF30 закрыт в Gumroad; убрать упоминания акции со страниц 4 платных товаров, профиля и баннера focus-mini.pages.dev/products.
2. **До конца недели:** применить `trim_hashtags.py --apply` → закрыть 71 короткую строку (добавить 1 предложение Free-CTA) → `HASHTAGS_MAX=2` в publish.py → lint.
3. **02.12:** партия пинов ≥ 40 (SEO-правила, 60–70% Starter/$5, 40–50% product-mockup, ≤2 хэштега, description ≥ 320).
4. Пометить мёртвый BF-контент в social.csv (15 ready-строк с BF30) как `expired` или исключить из подсчёта запаса.
5. Запросить у владельца скриншоты: Pinterest Analytics 30d (по неделям), Gumroad Analytics (views/sales/referrers), GSC Performance.
6. Проверить 41 пустой `link` (new/ready) — fallback LINKS работает, но предпочтительно явные ссылки по intent title.

---

## 9. Инструкция для Claude (копировать)

```
Синхронизируй все свои project documents / memory / handoff по FOCUS с файлом FOCUS-source-of-truth.md (актуальная версия от Grok, 01.12.2026 или новее).

Это единый source of truth. 
- Статус 01.12: pins=636, stock ~36d, MAX_PER_DAY=6, next batch 02.12.
- PRIORITY_IDS=(701,722) PRIORITY_MAX_PER_DAY=3 live.
- HASHTAGS_MAX будет снижен до 2 после trim_hashtags.
- BF30 окно закрыто. Убрать тексты акции.
- Free Starter downloads = 6; paid = 0; Pinterest в источниках Gumroad не виден.
- Правило: Grok не загружает в репо файлы >18 КБ (только через владельца).
- При расхождении приоритет у source-of-truth + живые ops/* в репозитории.
```

---

*Grok обновляет этот файл после значимых изменений. Копия в корне репозитория как `FOCUS-source-of-truth.md`.*
