# FOCUS — Source of Truth (единый актуальный снимок проекта)

**Обновлено:** 27 декабря 2026 (Grok — X off, Instagram channel added, reels/carousels TZ started)  
**Назначение:** единый источник правды для Grok и Claude.  
Claude: при получении этого файла или ссылки на него в репозитории — синхронизируй свои project docs / memory / handoff с ним. Не спрашивай владельца то, что уже здесь. При расхождении приоритет у этого файла + живой `ops/status.md` / `ops/auto-status.md` в репо.

**Репозиторий:** https://github.com/vivaticvv-cyber/focus-pins  
**Gumroad:** https://vivatic.gumroad.com  
**Сайт:** https://focus-mini.pages.dev  

---

## 1. Главная цель и ограничения

- **Единственная метрика успеха:** платные продажи на Gumroad.
- Максимум автоматизации, минимум участия владельца (только исключения: токены, цены, редкие решения, metrics screenshots, **ручные репосты engage в ADHD-группы**).
- Аудитория: люди с ADHD. Тон всегда спокойный, без стыда, без FOMO, один маленький шаг, без медицинских обещаний.

**Daily report rule (с 26.11, усилено 27.11):**  
Автоматизация «FOCUS daily ops check» (04:30 Kyiv) **не присылает** утренний отчёт владельцу, если всё в порядке.  
В нормальные дни отвечает только «OK idle…» (notification = off).  
Полный отчёт — только при аварии / NEED. Внутренние ops/status.md + ops/log.md обновляются всегда.

**Правило загрузки в репозиторий (с 29.11.2026):**  
Файлы >18 КБ загружает только владелец вручную.

**Интерфейс GitHub (с 03.12.2026):**  
У владельца GitHub **только на русском**. Инструкции Grok — русскими названиями меню/кнопок.  
Имена workflow (Ops report, Daily pins, Autopilot, Check code, Merge pins batch) оставлять как в репо.

---

## 2. Продукты (live)

| Продукт | URL | Цена | Статус |
|---------|-----|------|--------|
| FOCUS Starter (7 Gentle Days) | https://vivatic.gumroad.com/l/focus-starter | Free | Live, lead-magnet |
| Soft Structure Printable | https://vivatic.gumroad.com/l/soft-structure-printable | $5 | Live, entry paid |
| FOCUS HTML (one-task) | https://vivatic.gumroad.com/l/seqen | $9 | Live |
| Soft Structure PRO / Premium | storefront | $29+ | Live |

**Приоритет ссылок в пинах:** 60–70 % → free Starter или $5 Soft Structure Printable.

**BF30 закрыт** (01.12). Баннеры скрыты. Favicon в Google SERP.

---

## 3. Текущий статус (27.12.2026)

**Pinterest / pins.csv**
- Строк: **732** (последнее известное)
- MAX_PER_DAY = **4**
- PRIORITY_IDS = **(771, 818)**, PRIORITY_MAX_PER_DAY = **3**
- CHANNEL_ID: `6aeb6ecfe29c69a17160459d`
- HASHTAGS_MIN=0, HASHTAGS_MAX=4

**X (Twitter) — ОТКЛЮЧЁН 27.12.2026**
- Канал в Buffer отключён владельцем, освобождён под Instagram.
- `social_publish.py`: X убран из CHANNELS, X_PAUSE_UNTIL=2099-12-31.
- Строки SX в social.csv **сохранены** (не удаляем).
- Typefully на X не трогаем.

**Instagram**
- Аккаунт: https://www.instagram.com/vivatic.studio (Business)
- Channel ID в Buffer: **`6b2fd9eb01be4a856c0972da`**
- Добавлен в `social_publish.py` CHANNELS.
- Автопубликация **ВЫКЛЮЧЕНА** (PATTERN почти 0, START в будущем). Ждём 3 образца (карусель + 2 рилса) по ТЗ.

**Facebook**
- Обычные посты: Buffer + Metricool как раньше
- **Engage (solid/grad): только вручную владельцем в ADHD-группы**
  - Автопубликация через Buffer ОТКЛЮЧЕНА

**Gumroad:** paid sales = 0. Bottleneck = discovery.

---

## 4. SEO-правила пинов + lint

Полный файл: `FOCUS-pinterest-seo-rules.md`. Ключи v3: `FOCUS-pinterest-keywords-2026-11-27.md`.

- pin_title: поисковая фраза в начале
- description: keyword-first + польза + мягкий CTA, ≥320 знаков
- Hashtags: цель 0–2 (lint 0–4)
- 60–70% на free Starter / $5
- List-формат + product-mockup
- Pre-check перед партией: нет title-echo, нет banned scene words (laptop/hand/face/phone), уникальные titles

---

## 5. Стратегия (актуально 18.12)

1. **Pinterest:** 4/день + приоритет узкоболевым 771–818. Смотреть saves + outbound по этой когорте.
2. **Facebook engage:** только ручные посты в группы (картинки ready в `images/social/facebook/S24x.jpg`). Не на страницу через Buffer.
3. **X:** спокойно после паузы.
4. Цель — платные продажи. Главный рычаг сейчас — pain-пины + ручной engage в группах.

---

## 6. Ключевые документы

| Файл | Где | Что |
|------|-----|-----|
| FOCUS-source-of-truth.md | репо root | Этот снимок |
| FOCUS-pinterest-seo-rules.md | репо | SEO-правила |
| publish.py | репо | MAX_PER_DAY=4, PRIORITY_IDS=(771,818) |
| social.py / social_publish.py | репо | solid/grad engage; **engage не в Buffer** |
| ops/status.md + ops/auto-status.md | репо | Живой STATUS |

---

## 7. Роли

- **Grok:** партии пинов, SEO, мониторинг, source-of-truth, Automations.
- **Claude:** Metricool + Typefully, external_posts, стратегия/ревью.
- **Владелец:** токены, большие файлы, скриншоты Analytics, **ручные engage в группы**.

---

## 8. Инструкция для Claude

```
Синхронизируй с FOCUS-source-of-truth.md (27.12.2026).
- MAX_PER_DAY=4, PRIORITY_IDS=(771, 818)
- Engage solid/grad: только ручные посты владельца в группы (Buffer OFF)
- X (Twitter) ОТКЛЮЧЁН в Buffer и в social_publish.py (канал под Instagram)
- Instagram Channel ID 6b2fd9eb01be4a856c0972da добавлен, автопубликация OFF
- Следующий шаг: 3 образца (карусель + 2 рилса) по ТЗ Claude
```

---

*Grok обновляет этот файл после значимых изменений.*
