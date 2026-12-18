# FOCUS — Source of Truth (единый актуальный снимок проекта)

**Обновлено:** 17 декабря 2026, ~23:00 EET (Grok — пакет Claude 13.12 + priority 771–818 + engage solid/grad)  
**Назначение:** единый источник правды для Grok и Claude.  
Claude: при получении этого файла или ссылки на него в репозитории — синхронизируй свои project docs / memory / handoff с ним. Не спрашивай владельца то, что уже здесь. При расхождении приоритет у этого файла + живой `ops/status.md` / `ops/auto-status.md` в репо.

**Репозиторий:** https://github.com/vivaticvv-cyber/focus-pins  
**Gumroad:** https://vivatic.gumroad.com  
**Сайт:** https://focus-mini.pages.dev  

---

## 1. Главная цель и ограничения

- **Единственная метрика успеха:** платные продажи на Gumroad.
- Максимум автоматизации, минимум участия владельца (только исключения: токены, цены, редкие решения, metrics screenshots, ручные репосты engage в ADHD-группы).
- Аудитория: люди с ADHD. Тон всегда спокойный, без стыда, без FOMO, один маленький шаг, без медицинских обещаний.

**Daily report rule (с 26.11, усилено 27.11):**  
Автоматизация «FOCUS daily ops check» (04:30 Kyiv) **не присылает** утренний отчёт владельцу, если всё в порядке (Actions зелёные, запас ≥21 день, 0 rejects, root чистый).  
В нормальные дни отвечает только «OK idle…» (notification = off).  
Полный отчёт владельцу — **только** при аварии, красном Action, низком запасе, leftover-файлах или когда нужно действие владельца.  
Внутренние файлы (ops/status.md, ops/log.md) обновляются всегда.

**Правило загрузки в репозиторий (с 29.11.2026):**  
Grok **никогда** не загружает в репозиторий файлы размером >18 КБ напрямую (это приводит к повреждению). Все файлы >18 КБ загружает только владелец вручную. Мелкие файлы (≤18 КБ) Grok может пушить сам, но предпочтительно тоже через владельца.

**Интерфейс GitHub (с 03.12.2026):**  
У владельца GitHub **только на русском**. Все инструкции Grok по GitHub (меню, кнопки, вкладки, Actions, загрузка файлов, Merge) — **только русскими названиями** интерфейса.  
Примеры: «Действия», «Все рабочие процессы», «Запустить рабочий процесс», «Код», «Загрузить файлы», «Закоммитить изменения», «Пакетное объединение пинов».  
Имена самих workflow (Ops report, Daily pins, Autopilot, Check code, Merge pins batch) оставлять как в репозитории.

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

**BF30 закрыт:** окно 08–30.11.2026. После 01.12 код BF30 выключен в Gumroad.  
Баннеры на сайте скрыты. Favicon сайта виден в Google SERP.

---

## 3. Текущий статус (17.12.2026)

**Pinterest / pins.csv**
- MAX_PER_DAY = **4** (с 06.12.2026)
- PRIORITY_IDS = **(771, 818)**, PRIORITY_MAX_PER_DAY = **3** — узкоболевые пины (pain → решение → страница Starter) идут вперёд очереди
- Партия 701–722 уже частично вышла; сейчас приоритет у 771–818
- CHANNEL_ID: `6aeb6ecfe29c69a17160459d`
- 10+ досок, altText включён
- HASHTAGS_MIN=0, HASHTAGS_MAX=4 (снижение до 2 отложено)
- Root должен быть чист после загрузки пакета

**X (Twitter)**
- Пауза 07–13.12.2026 (включительно) — завершена
- С 14.12 снова работает (спокойный режим: ссылка не чаще 1 из 7)
- Typefully-посты сдвинуты в конец очереди (февраль–март 2027)

**Facebook**
- Новые engage: style=solid / grad (S242–S265), не чаще 1 из 5 постов (ENGAGE_GAP=4)
- Старые S230–S241 (style=text, искажённый текст) **не публикуются** (фильтр в choose())
- Владелец вручную репостит engage-картинки в ADHD-группы (engage-ready.zip)

**Gumroad**
- Free Starter downloads: единичные
- Paid sales: 0
- Pinterest в источниках почти не виден — главный bottleneck

**Сайт**
- focus-mini.pages.dev: homepage + /products indexed, Product schema OK, favicon live
- BF-баннеры скрыты

---

## 4. SEO-правила пинов + lint (обязательно)

Полный файл: `FOCUS-pinterest-seo-rules.md`.  
Банк ключей v3: `FOCUS-pinterest-keywords-2026-11-27.md`.

**Кратко:**
- **pin_title:** основная поисковая фраза **в начале**.
- **description:** keyword-first + польза + мягкий CTA.
- **Hashtags: цель 0–2.** Lint сейчас 0–4.
- 60–70% пинов на free Starter / $5 Soft Structure.
- List-формат и **product-mockup** предпочтительны.
- Описание ≥ 320 знаков.
- Перед любой новой партией — pre-check против live lint (нет title-echo в description, нет banned scene words laptop/hand/face/phone, уникальные titles).

---

## 5. Стратегия (актуально 17.12)

1. **Pinterest:** 4 пина/день + приоритет узкоболевым (771–818). Измерять saves + outbound по этой когорте отдельно.
2. **Facebook:** изредка engage solid/grad + ручные репосты владельца в группы.
3. **X:** после паузы — спокойно, без частых ссылок.
4. Главная цель — платные продажи. Сейчас bottleneck = discovery + клики с Pinterest.

---

## 6. Ключевые документы

| Файл | Где | Что |
|------|-----|-----|
| FOCUS-source-of-truth.md | репо root + artifacts | Единый снимок (этот файл) |
| FOCUS-pinterest-seo-rules.md | репо + artifacts | Полные SEO-правила |
| FOCUS-pinterest-keywords-2026-11-27.md | репо / artifacts | Банк ключей v3 |
| ops/status.md + ops/auto-status.md | **репо** | Живой STATUS / числа |
| publish.py | репо | MAX_PER_DAY=4, PRIORITY_IDS=(771,818), LINKS, BF-filter |
| social.py / social_publish.py | репо | solid/grad engage + X_PAUSE + ENGAGE_GAP=4 |

---

## 7. Роли

- **Grok:** партии пинов, SEO, мониторинг, source-of-truth, Automations. Файлы >18 КБ — только через владельца.
- **Claude:** Metricool + Typefully, external_posts, стратегия/ревью.
- **Владелец:** только исключения (токены, большие файлы, скриншоты Analytics, ручные репосты engage в группы).

---

## 8. Инструкция для Claude

```
Синхронизируй project docs с FOCUS-source-of-truth.md (17.12.2026).
- MAX_PER_DAY=4, PRIORITY_IDS=(771, 818), PRIORITY_MAX_PER_DAY=3
- X-пауза 07–13.12 завершена; с 14.12 X работает
- Facebook engage: solid/grad (S242–S265), ENGAGE_GAP=4
- Старые S230–S241 не публикуются
- Главная цель — платные продажи через узкоболевые пины + engage
```

---

*Grok обновляет этот файл после значимых изменений.*
