# FOCUS — заметка Claude для Грока: Pinterest, диагноз и план оживления канала (v2, 27 ноября 2026)

**Заменяет FOCUS-claude-note-2026-11-23-pinterest.md** (файл от 23.11 после загрузки этой версии удалить или перенести в архив). Дополняет FOCUS-claude-note-2026-11-13.md и 11-16.md, FOCUS-marketing-brief-10.md, FOCUS-pinterest-seo-rules.md. При расхождении приоритет у FOCUS-source-of-truth.md и живых ops-файлов. Метки: **[факт]** — из данных/файлов, **[вывод]** — моя интерпретация, **[не проверено]** — гипотеза.

## 0а. Что изменилось 26–27.11 (читать первым)

1. **Ограничений аккаунта нет** [факт, 26.11, скриншоты владелицы]: «Центр жалоб и сообщений о нарушениях» пуст («у вас нет нарушений»); уведомления пусты; профиль не частный и не скрыт от поисковых систем; тип — бизнес-аккаунт, почта подтверждена, сайт focus-mini.pages.dev подтверждён. Тихий фильтр качества исключить нельзя (Pinterest его не показывает), но в данных на него ничего не указывает [вывод].
2. **Проверка «полных названий в общем поиске» (п. 1.3 версии от 23.11) отменена как недиагностическая.** Владелица проверила на нескольких пинах: полное название, скопированное в поиск, не находится ни среди «Ваших пинов», ни в общей выдаче; по началу названия свой пин находится. Раз поиск по своим пинам не находит свой существующий пин по полной фразе, отсутствие в общей выдаче ничего не доказывает [вывод]. Не повторять.
3. **Расхождение цифр Pinterest Analytics** [факт, не объяснено]. Пин «Sensory Overwhelm Is Real» (создан 28.09): «Обзор аналитики» за 28.08–26.11 показывает 147 показов, страница пина — 11 за 30 дней, а при периоде «180 дней» — 12. Периодами это не объяснить. Версии: учёт копий пина на других досках в обзоре; «оценки в реальном времени» на странице пина; заход владелицы [не проверено]. Свежий пин (капибара) — 12 показов за 30 дней, 0 кликов, 0 сохранений. Сентябрьский пин на странице за 60 дней — 44 показа, 1 нажатие, 1 сохранение, 0 переходов; пик ≈10 показов сразу после публикации, затем 0–2 в день. **Все «топы пинов» в этой заметке взяты из «Обзора аналитики»**; при замере когорты 701–722 снимать оба отчёта на выборке из 5 пинов и фиксировать расхождение.
4. **Gumroad, источники 16.09–25.11** [факт, скриншот владелицы]: просмотров всего 262: «Прямая связь, почта, мессенджеры» 195; Facebook 31 (Фейсбук 23, m.facebook.com 6, l.facebook.com 2); vivatic.gumroad.com 24; focus-mini.pages.dev 6; Google 3; Reddit 1; Twitter 1; рекомендовано Gumroad 1. «Продаж» в таблице 7, но выручка в каждой строке 0 долларов, то есть это бесплатные получения (Starter/Mini), а не платные продажи [вывод]. Из 7: Facebook 4 (2 + 2 с m.facebook.com), прямые 1, vivatic.gumroad.com 1, рекомендовано Gumroad 1. **Pinterest в источниках не указан** [факт]; переходы из приложения Pinterest могут попадать в «Прямую связь» [не проверено]. Выборка мала; но Facebook — единственный источник, где просмотры заметно часто становятся получениями (4 из 31).
5. **Pinterest Trends получен** [факт, 26.11, США, год до 23.11.2026]: данные по словам без «adhd» есть; см. FOCUS-pinterest-keywords-2026-11-27.md (банк ключей v3). Коротко: категория планеров стабильна (годовые изменения ±20%), растут «2027 planner» (+200% за месяц) и «planner pages» (+90% за месяц), самый сильный кластер для нас — brain dump (template free printables +40% за год, trigger list +90% за месяц); «daily planner printables free» падает (−40% за неделю, −50% за год), а «daily planner template» растёт (+30% за год). По «undated planner» и «new year planner» отчётов нет (пусто). Поиск с «adhd» в Trends по-прежнему не проверялся отдельно после снятия темы «Здоровье» [не проверено].
6. **Порядок очереди (найдено 27.11, модель на коде publish.py от 26.11 + батч 701):** choose_pins берёт пины по возрастанию id, поэтому 701–722 стоят в хвосте. Модель (MAX_PER_DAY=6, подпитка склада из new, старт 28.11): к 14.12 выходит лишь 9 из 22 пинов, к 31.12 — 16, а шесть пинов на доске Free ADHD Printables (Starter!) не выходят до 28.12 и позже из-за лимита промо 1 из 4. Окно «14.12 — оценка партии» в таком виде не работает. **Предложен патч publish.py (PRIORITY_IDS, раздел 4.1 п. 1б).** С патчем (та же модель): 21 из 22 к 5.12, все 22 к 6.12, 5 новогодних/2027 пинов (708, 722) — 29.11 и 1.12.
7. **Инцидент репозитория 26.11** [факт, git]: коммит b4d0711 (26.11 10:41 Киев, «MAX_PER_DAY=6 from 27.11 …») заменил publish.py и FOCUS-source-of-truth.md заглушкой («PLACEHOLDER3»). publish.py восстановлен позднее тем же днём (cddb686; 41 991 байт, py_compile проходит, MAX_PER_DAY=6 на месте). **FOCUS-source-of-truth.md на 27.11 04:13 UTC всё ещё содержит только «PLACEHOLDER3» (12 байт)**, а ops/status.md Грока от 27.11 пишет «NEED: нет». Последняя полная версия — 21.11 (коммит 90efaa6, 11 600 байт): в комплекте приложена её точная копия для восстановления. Урок: перед заливкой сверять размер файла, не заливать «поверх» без проверки.
8. **Параметры** [факт, publish.py]: MAX_PER_DAY = 6 с 27.11; 26.11 автолимит 4.
9. **Партия 701, версия 2:** три заголовка уточнены по Trends (701 «…Planner Pages…», 711 «ADHD Planner Pages Printable: 48 Undated Pages…», 722 «ADHD 2027 Planner Printable…»); остальные 19 без изменений. На копии репозитория от 27.11 (614 + 22 = 636 строк): merge_batch принял 22, `publish.py --lint`: замечаний нет, картинки 701–722 на месте (1000×1500).

10. **Сверка с последними изменениями проекта (28.11, по репозиторию).** *Учтено:* MAX_PER_DAY = 6 (проверено в publish.py и в ops/log.md 27.11) — в модели очереди и в сроках; правила SEO в партиях Грока id 529–621 (88 пинов, мой грубый подсчёт по тексту): хэштеги 0–2 у 86 из 88 (54 без хэштегов, 32 с двумя; исключения: id 529 — 4 хэштега (new), id 531 — 3 хэштега (ready); поправить при ближайшем патче), ключ заголовка в первом предложении описания у 93% (у опубликованных до правил — 21%), Free-CTA в описании у 55% (у старых — 2%), ссылки на Starter (60) и $5 (28) — 100%, то есть LINKS fallback от 20.11 работает. *Не выполнено:* решение 13.11 «40–50% product-mockup». В партиях 529–621 продуктовых пинов с реальными страницами (pinterest_product.py) **0 из 88**: сцены — генеративные «листы бумаги на столе» без читаемого содержимого; заголовок обещает продукт, картинка его не показывает (суть дефекта из п. 4 блока 0). Дефект теперь затрагивает **127 из 238 неопубликованных строк (≈ 53%)**, список — в п. 4.1.2. *Не менялось Claude:* партия 701 (22 реальных продуктовых пина) закрывает 22 из этого разрыва; остальное — задача Грока: (а) партия к 2.12 — не менее 40–50% продуктовых пинов через pinterest_product.py + ключи v3; (б) патчи pins_patch_N для строк new из списка 4.1.2 (заменяют только status=new; 102 строки) — сначала те, что на досках Free ADHD Printables и ADHD Digital Planner & GoodNotes; (в) для ready-строк — решение по процедуре «если пин не понравился».

## 0. Коротко (10 строк, редакция 23.11; правки 26–27.11 — в блоке 0а выше)

1. За 30 дней (22.10–21.11) Pinterest дал 3 136 показов, 31 сохранение (большинство — сама владелица), 30 кликов по пинам и **2 исходящих клика**. Лучший пин за 30 дней — 39 показов, за 90 дней — 144. Это ~1–2 показа в сутки на пин: ни один пин не получил распределения.
2. Разница между 17 и 39 показами — шум. По таким объёмам нельзя выбрать «лучший стиль». Решения принимать по качеству пина и логике воронки, а не по рейтингу показов.
3. Блокеров на уровне аккаунта не найдено (23.11 и 26.11: профиль публичный, Центр жалоб пуст, уведомлений нет; см. блок 0а).
4. **Главный найденный дефект: пины обещают продукт заголовком, но не показывают его на картинке** (83 строки очереди new/ready, список в п. 4.1). Продуктовых пинов с реальными страницами всего 41 из 332 опубликованных, и **все они показывают Premium $29**. Для главных предложений (free Starter, $5-планер) реальных страниц на картинках не было вообще.
5. Среди 322 опубликованных пинов с известной ссылкой: 195 вели на главную триала, 58 на Mini (dwshkr), 35 на Premium $29, только 12 на Starter и 4 на $5-планер [факт, pins.csv]. Это исправляется с 20.11 (LINKS fallback), в очереди на 23.11 было Starter 83, $5 37; на 28.11 в партиях Грока 529–621 — 100% Starter (60) и $5 (28).
6. **Сделано Claude:** партия **pins_batch_701.csv — 22 продуктовых пина** на реальных страницах Starter (10) и $5-планера (12), статус ready, картинки готовы; версия 2 (27.11) проверена на копии репозитория: merge_batch принял 22, lint без замечаний. Файлы — в архиве pins-batch-701.zip.
7. **Отменено:** 9 посадочных страниц на focus-mini.pages.dev и pins_patch_21.csv (решение владельца: нет трафика, чтобы замерять; эффект на показы нулевой). Запрос индексации в GSC для них не нужен.
8. Ключи: реальный спрос (Google Autocomplete, не Pinterest) смещён к длинным запросам «для кого/для чего»: for work, for college students, for women, template/pdf/free. Слова checklist, test, assessment, questionnaire в заголовках **не использовать** (интент диагностики).
9. Pinterest Trends: 26.11 получены отчёты по словам без «adhd» (банк ключей v3, отдельный файл); ключ «adhd» в Trends данных не вернул.
10. Решающие даты: 26.11 (новая доска + ручные BF-пины — по плану Грока), 2.12 (убрать BF30), 14.12 (предварительная оценка партии 701 — при условии патча приоритета), 21.12 (развилка).

## 1. Данные

### 1.1 Pinterest Analytics 22.10–21.11 (выгрузки владельца)

| Метрика | Значение |
|---|---|
| Показы | 3 136 (4.11 — 818; связано с открытием новых досок и подтверждением сайта, это раньше разобрали с владельцем) |
| Сохранения (сумма по доскам) | 31 |
| Клики по пинам | 30 |
| Исходящие клики | 2 (оба с одного пина) |

Показы по неделям: 22–28.10 — 253; 29.10–4.11 — 1 243; 5–11.11 — 919; 12–18.11 — 583; 19–21.11 (3 дня) — 138. Без 4.11 ≈ 77 в сутки. Тренд вниз после пика 4–8.11. Ориентир брифа «≥ 1 500 показов/нед к 30.11» сейчас далёк.

Доски (показы за 30 дней): ADHD Tips & Focus Hacks 1 915 (189 пинов, ≈ 10 на пин), FOCUS – ADHD Planner 612 (52 пина, ≈ 12 на пин), остальные восемь досок по 52–92. Free ADHD Printables: 57 показов, 1 клик по пину, 0 исходящих.

### 1.2 Топы пинов (скриншоты владельца 23.11)

- 30 дней, сортировка по показам: 39, 33, 27 (Executive Function Planner Pages — продуктовый пин), 21, 21, 20, 18, 18, затем много по 17. Выше 39 нет.
- 90 дней (с 25.08): 144 Sensory Overwhelm Is Real, 106 ADHD Community, 105 A Timer That Doesn't Trigger ADHD, 80/78 Mini, 67, 59, 59… Это старые ручные сентябрьские пины владелицы (их нет в pins.csv): им просто больше времени. **[вывод]** Возраст и тема здесь смешаны, сравнивать стили нельзя.
- Топ по сохранениям: почти все сохранения сделала сама владелица при открытии новых досок (первые два пина — на 8 новых досок). Реальных сохранений от посторонних **почти нет**. **[вывод]** Пин с «17 сохранениями» (Mini Free 7-Day Trial) не показатель спроса.

### 1.3 Диагностика аккаунта

- «Видимость профиля»: частный профиль выключен, «Скрыть от поисковых систем» выключено [факт].
- Поиск «Ваши пины» по началу названия находит свои пины [факт]; по полному названию не находит (даже среди своих) [факт, 26.11]. **Проверку «полных фраз в общем поиске» из версии от 23.11 не использовать** (блок 0а, п. 2). В выдаче по «ADHD Commute» (скриншот 26.11) видны сотни чужих пинов, почти все — плотные инфографики, списки и схемы с готовой пользой на картинке; наш пин — машинка и три слова («Use the Commute Gap»), 14 показов, 0 сохранений, 0 кликов [факт].
- Pinterest Trends: общие отчёты (топ месяца, топ года, растущие) не про нишу; поиск «adhd» с фильтром «Включить» даёт «ничего не найдено» [факт]. Смежные слова без «adhd» получены 26.11 — результаты в блоке 0а и в FOCUS-pinterest-keywords-2026-11-27.md. Фильтр «Тема: Здоровье» нужно снимать, иначе в таблице остаются только запросы про здоровье.

### 1.4 Репозиторий focus-pins (клон 23.11 02:44 UTC)

pins.csv 560 строк: published 332, new 151, ready 67, scheduled 10. Продуктовых пинов (`product pin (pinterest_product.py)`) опубликовано 41 из 332 (12%). Все продуктовые пины, нарисованные до сегодня, показывают страницы Premium/HTML (подпись «Fillable · undated · GoodNotes + print») и ведут на $29.

Изучение картинок топ-пинов (id 168, 164, 226, 319, 169, 244):
- 168 и 164 (продуктовые): реальные страницы, читаемый заголовок и строка «Fillable · undated · GoodNotes + print» — ясно, что получает человек.
- 226 («Undated ADHD Planner for GoodNotes…») и 244 («GoodNotes Stickers for ADHD: 120+…»): на картинке талисман, у 244 монеты, надпись «Start on Any Day» и «Words That Understand You»; ни планера, ни стикеров. **Рассогласование заголовка и картинки.** По SEO-правилам и по логике клика такой пин не узнаётся в поиске.

### 1.5 Спрос (Google Autocomplete 22.11, это не данные Pinterest)

Запросы с коммерческим интентом и подходящие нашему товару: adhd brain dump template free / planner / pad; adhd daily planner for work / college students / women / neurodivergent adults; adhd planner for adults / women / students / teens / work; adhd planner printable free / pdf / template; undated planner. Есть запросы без нашего товара: adhd cleaning planner / cleaning checklist printable (free). Рядом с «adhd printable» Google предлагает test, assessment, questionnaire — **интент диагностики, не планера**.

Конкуренты в выдаче по «adhd planner printable free» (веб-поиск, не Pinterest): заголовки вида «Free Printable ADHD Planner for Adults», «The Ultimate FREE Printable ADHD Daily Planner Template»; у некоторых авторов многолетний накопленный охват. **[вывод]** Новому аккаунту без истории реалистичнее бороться за длинные «узкие» запросы, чем за главные.

### 1.6 Соседние каналы (для масштаба)

Facebook-страница за 28 дней: 905 просмотров (+109%), 88,5% — неподписчики; лучший пост 134 просмотра; лучшие посты вышли в 16:12–21:16 по времени аккаунта. На единицу контента (≈ 1 пост в день → ≈ 30 просмотров/день против ≈ 100 показов при 10 пинах) Facebook сейчас эффективнее, хотя метрики не вполне сопоставимы. Источники трафика Gumroad получены 26.11 (блок 0а, п. 4): 4 из 7 бесплатных получений пришли с Facebook.

## 2. Что отменено / что не делать

| Что | Почему |
|---|---|
| 9 посадочных страниц на focus-mini.pages.dev, pins_patch_21.csv | не увеличивают показы; при 2 исходящих кликах в месяц замер невозможен; решение владельца 23.11 |
| Запрос индексации страниц в GSC | не нужен: Pinterest не зависит от Google-индекса |
| Слова checklist / test / assessment / questionnaire в pin_title и картинках | интент диагностики, мимо покупателя; риск медицинской фильтрации |
| Перенос pins между досками (info ↔ promo) в патчах | ломает баланс склада info (урок аварии 16.10) |
| Считать сохранения владелицы сигналом спроса | это её собственные действия |
| Стикеры на картинках Starter/$5 | стикеры есть только в Premium; Starter и $5 их не содержат |
| Слово «fillable» для Starter и $5 | они только для печати/рукописи |
| Slogan «abandon planners by day 4» как факт | рекламный образ, не факт о людях |
| Проверка «найдётся ли пин в общем поиске по полному названию» | недиагностична (26.11): не находит даже среди своих пинов |
| Выбор «лучшего заголовка» по показам на пин | объёмы 10–50 показов — шум; выбираем по логике и по Trends, оцениваем партию целиком |

## 3. Что сделано Claude (для истории)

- X: Website = ссылка на Starter (лимит 100 знаков, без UTM), био обновлено. Facebook-страница: био (255 знаков), 3 ссылки (Starter, focus-mini, /products), кнопка действия на Starter, ссылка на Pinterest исправлена (без «/» на конце). Facebook дописывает utm_id к ссылкам Gumroad — убрать нельзя.
- Pinterest: название, описание и сайт профиля обновила владелица; даны описания 11 досок (приложение Г).
- Подготовлена партия 701 (раздел 4.1).

## 4. Итоговые рекомендации (приоритеты)

### 4.1 P0 — эта неделя

**1. Влить партию pins_batch_701.csv (22 продуктовых пина).**
- Состав: 10 Starter (focus-starter) + 12 $5-планер (soft-structure-printable). Заголовки по банку ключей v2 (раздел 4.4), описание начинается с ключа, CTA «Download the free Starter» / «Get it for $5», без FOCUS20, без BF30, без «fillable».
- Картинки на реальных страницах из присланных владелицей PDF: Starter (Daily Focus, Brain Dump, Dopamine Menu, Overwhelm Reset, Wins Log, Start Here) и Soft Structure Letter (Daily Focus, Weekly, Priority Matrix, Energy & Mood, Focus Blocks, Morning/Evening, Money & ADHD Tax, Restart Protocol, Decision Menu, Hyperfocus Exit Ramp, Time Estimate). Подпись на картинках: «Free · printable · undated / FOCUS Starter · free download» или «Undated · printable · Letter, A4, A5 / FOCUS Soft Structure · 48 pages».
- Статус ready, id 701–722, images/701.jpg–722.jpg приложены. Проверено 23.11 (commit 02:44 UTC) и повторно 27.11 на копии репозитория (614 + 22 = 636 строк, версия партии 2): merge_batch принял 22, `publish.py --lint`: замечаний нет. Без патча очереди (п. 1б) партия выйдет за месяц и дольше (блок 0а, п. 6).
- Как вносить: pins_batch_701.csv в корень репо, images/*.jpg в images/ (Autopilot переместит партию в batches/). Дополнительно для воспроизводимости: product_specs_701.csv и 18 файлов из assets_showcase_pages/ (st_*.png, ss_*.png) в assets/showcase/pages/. Не присылать старые generate.py и daily.yml.
- Распределение по доскам: Free ADHD Printables 6, FOCUS – ADHD Planner 4, Work & Study 3, Tips 3, Overwhelm 2, New Year 2, Morning & Evening 1, Holidays/Budget 1. Из них 10 на promo-досках, 12 на info-досках.
- В батче два пина про Новый год (708, 722) — они должны выйти до 10.12; без патча приоритета модель ставит 708 на 7.12 и 722 на 8.12 (в границе), с патчем — 29.11 и 1.12.

**1б. Патч приоритета очереди (publish.py), новый P0.**
- Суть: в CONFIG добавлено `PRIORITY_IDS=(701, 722), PRIORITY_MAX_PER_DAY=3`; функция `is_priority(r)`; в `choose_pins` после блока BF — блок: пока в этот проход выбрано меньше 3 приоритетных пинов, на чётных слотах дня и на каждом открытом промо-слоте берётся приоритетный пин с наименьшим id. Правило PROMO_MIN_GAP не нарушается, пины BF не затрагиваются, диапазон (0, 0) выключает механизм. Всего +20 строк, остальной код не менялся (diff — в комплекте).
- Проверка Claude на копии репозитория: файл от 26.11 (sha256 f8ad573f…dbaedbf13, 41 991 байт) → патч; py_compile и lint проходят; модель очереди: без патча 9 из 22 вышли к 14.12; с патчем 21 из 22 к 5.12, все 22 к 6.12. Модель упрощена (не учитывает сбои запусков и ручные правки) — фактическую картину смотреть в `--plan` и ops/auto-status.md.
- Как вносить: **брать текущий publish.py из репозитория**, сверить размер и sha256 с базой патча; если файл не менялся — заменить полным файлом из комплекта; если менялся — применить diff вручную. Старые версии publish.py не присылать. После выхода партии (≈ 6.12) выключить механизм: `PRIORITY_IDS=(0, 0)` или поставить новый диапазон под следующую партию.

**2. Правило «заголовок = картинка» для очереди.**
- Пин, в pin_title которого продуктовое слово (planner, printable, GoodNotes, stickers, brain dump, template, worksheet, dopamine menu), обязан показывать реальные страницы продукта. Талисман и сцены оставить для общих советов без обещания продукта.
- Кандидаты — **пересчитано 28.11 по pins.csv из репозитория (614 строк): 127 из 238 неопубликованных строк new/ready** (признак: в pin_title продуктовое слово, в scene_prompt нет «product pin»; возможны ложные срабатывания, нужна ручная проверка). Первые 74 из прежнего списка от 23.11 остались в очереди (9 уже вышли), **плюс 53 новых: ids 568–620 (партии 21 и 22 Грока)**. По статусам: new — 102, ready — 25.
  - **new (102):** 267, 289, 299, 355, 364–366, 372, 373, 420, 471, 472, 474–478, 480, 492, 493, 500, 504, 505, 508, 510–512, 514, 515, 522, 525, 527–529, 532–536, 539, 541, 545, 546, 549, 552, 555, 559, 560, 562, 563, 565, 566, 568–605, 607, 608, 610–619.
  - **ready (25):** 360, 391, 417, 426, 429, 457–466, 468, 473, 479, 481, 518, 531, 557, 606, 609, 620.
  - Списки получены выборкой по pins.csv от 28.11; к моменту применения часть строк может сменить статус (проверять выборкой заново).
- Для new: заменить сцену на product pin (patch pins_patch_N заменяет только status=new). Для ready: вернуть status=new и удалить картинку по процедуре «если пин не понравился» либо оставить, если картинка всё-таки показывает продукт.

**3. Параметр планировщика.** Сейчас PROMO_MIN_GAP=3 → не более 1 промо из 4 пинов (по логике board_kind три продуктовые доски — promo). Предлагаю PROMO_MIN_GAP=2 (до 1 из 3), чтобы бесплатный Starter и $5 получали больше показов. Склад info контролировать (порог 21 день).

**4. Банк ключей v3 (Trends + Google Autocomplete).** Полный банк и правила применения — в отдельном файле FOCUS-pinterest-keywords-2026-11-27.md; он заменяет банк v2 в п. 4.4 брифа-10 и в FOCUS-pinterest-seo-rules.md (перенести при ближайшей правке). Главное: одна фраза на пин; общие поисковые фразы с большим объёмом (brain dump template, printable planner pages, daily planner template, 2027 planner) ставить в начало заголовка, «ADHD» оставлять в первых 60 символах; не использовать checklist/test/assessment/questionnaire (для ADHD), hobonichi (чужой бренд), «daily planner printables free» как основную фразу (падает). Решение, менять ли правило «заголовок начинается с ADHD» глобально, принимает Грок вместе с владельцем [вывод: Trends по «adhd» данных не даёт].

**5. Сезон.** Trends (26.11): «2027 planner» +200% за месяц и +10 000% за год, «planner pages» +90% за месяц — сезонный рост идёт уже сейчас. Пики запросов на планеры — конец декабря и январь. Новогодние строки в очереди (8 штук: 373, 400 new; 445–449, 516 ready) вывести вперёд, добавить ещё 10–15 пинов на New Year / 2027 / fresh start (с узкими ключами и реальными страницами Starter и $5), опубликовать до 20.12.

### 4.2 P1 — ближайшие две недели

**6. Больше продуктовых пинов под другие кластеры.** После оценки партии 701 (14.12) повторить для Premium (GoodNotes, 120+ стикеров, 10 обложек) с актуальными картинками и для HTML-планера. Использовать существующий рендер pinterest_product.py (fmt и strip принимают свободный текст; layouts duo_pages и fan3 не требуют стикеров).

**7. Тест текстовых «list-пинов» без нейросети.** Идея: новый layout `list` в pinterest_product.py (заголовок с ключом + 3–5 коротких пунктов + бейдж FOCUS, палитры cream/mint/blush/night) для tips-пинов вместо сцен с талисманом. Основание слабое: сентябрьские ручные пины владелицы (текстовые инфографики) лидируют за 90 дней, но возраст смешан с форматом [не проверено]. Делать как тест на 15–20 пинов, не как смену всей стратегии.

**8. Доски.** 26.11 — новая доска и ручные BF-пины по плану; дальше по одной узкой ключевой доске в неделю в декабре, например «ADHD Brain Dump Templates», «Undated ADHD Planner Printables». Основание: рост 4.11 совпал с открытием досок [вывод, но смешан с сохранениями владелицы]. Новой доске присвоить тип в board_kind/board_map.csv.

**9. Описания досок и профиля** — вставить из приложения Г (проверить, что владелица внесла).

### 4.3 P2 — по решению владельца

- Бесплатный одностраничный «ADHD cleaning planner» (спрос есть, товара нет): откроет новый кластер запросов. Решение владельца ожидается; PDF Claude может сделать сам.
- Редирект `/starter` на focus-mini.pages.dev (для чистой ссылки в Facebook; Facebook дописывает utm_id к gumroad-ссылкам). Низкий приоритет.

### 4.4 Что остаётся владельцу (минимум)

Сделано 26.11: проверка нарушений и видимости, Trends по девяти словам, источники Gumroad. Осталось:
1. Загрузить комплект в репозиторий (инструкция — в ответе Claude и в FOCUS-handoff-11.md): publish.py, pins-batch-701.zip (распакованный), восстановленный FOCUS-source-of-truth.md.
2. Подсказки поиска Pinterest (строка поиска, не Trends): вводить по одному «adhd planner», «adhd brain dump», «adhd daily planner», «adhd planner printable» и присылать скриншот выпадающего списка — это реальные запросы с «adhd», которых нет в Trends.
3. По желанию (1 минута): в «Обзоре аналитики» навести курсор на значок рядом с числом у пинов 431/147/64 и прислать текст подсказки — возможно, это объяснит расхождение (блок 0а, п. 3).
4. 2.12 — убрать BF30 из описания профиля Pinterest и профилей X/Facebook.

## 5. Измерение и развилки

Принцип: не обещаем рост, но проверяем предположение «пины, показывающие реальный продукт, получают больше показов и кликов, чем сцены».

- Когорта: пины 701–722 против остальных пинов, опубликованных в те же дни. Метрики: показы на пин, клики по пину, исходящие клики (14 и 28 дней после публикации). В Analytics включать галочку «Пины, созданные за последние 30 дней». Из-за расхождения отчётов (блок 0а, п. 3) для 5 пинов сверять «Обзор аналитики» и страницу пина.
- Время: при патче приоритета партия выходит 28.11–6.12; на 14.12 у последних пинов 8 дней — оценка предварительная; полная — 21.12. Без патча оценка на 14.12 невозможна (выйдет 9 из 22).
- Исходная линия (медиана): ~9 показов на пин в месяц, исходящих кликов 2 на 3 136 показов.
- Контрольные точки: **14.12** — первая оценка (достаточно ли данных: хотя бы 100 показов на когорту); **21.12** — решение: если продуктовые пины не лучше «сцен» по показам и кликам, пересматривать не стиль, а аккаунт: проверять ограничения, объём (10 пинов/день), темы, рассматривать меньший объём с большим качеством и платную проверку воронки на одном лучшем пине (бюджет и доступность Pinterest Ads для аккаунта в Украине не проверены).
- Решение по конверсии откладывается, пока исходящих кликов нет: воронка после клика (Starter → кнопки в PDF → $5) без трафика не измеряется.

## 6. Реестр допустимых утверждений (по присланным PDF, 23.11)

**FOCUS Starter (Letter, 16 стр., undated):** 1 Cover; 2 Contents; 3 Start Here; 4–10 Daily Focus Days 1–7; 11 Brain Dump; 12 Dopamine Menu (Tiny 0–2 мин, Small 5–15, Medium 15–40, Big/Special); 13 Overwhelm Reset Card (4 шага); 14 Wins Log; 15 Inside Soft Structure; 16 Thank you. Для печати и рукописи, «not form-fillable». Лицензия: личное использование, печатать сколько нужно, не перепродавать. Дисклеймер: не медицинская рекомендация. Для A4 в Starter сказано: печатать с «Fit to page».
**Soft Structure ($5, Letter/A4/A5, 48 стр.):** Start Here, Quick Start, Welcome, How to Use, Daily Focus ×(7–12, 42–47), Weekly Overview (13), Brain Dump (14), Priority Matrix (15), Energy & Mood Rhythm (16), Micro-Habit Tracker (17), Deep Work Focus Blocks (18), Task Breakdown (19), Dopamine Menu (20), Morning Startup (21), Evening Shutdown (22), Project Tracker (23), Money & ADHD Tax (24), Impulse Pause & Subscriptions (25), Self-Care Check (26), Weekly Soft Review (27), Monthly Overview (28), Restart Protocol (29), Decision Menu (30), Hyperfocus Exit Ramp (31), Notes (32), Brain Dump overflow (33), Free Write (34), Overwhelm Reset (35), Wins Log (36), Time Estimate vs Actual (37), Body Doubling Sprint Log (38), Deadlines (39), Energy Defaults (40), Transitions Checklist (41). Только печать/рукопись.
Нельзя: цены на картинках; «fillable» для Starter/$5; стикеры/обложки GoodNotes для Starter/$5 (они в Premium); медицинские обещания.

## Приложение А. Партия 701 (22 пина)

| id | Ключ (pin_title) | Доска | Ссылка |
|---|---|---|---|
| 701 | Free ADHD Printable Planner Pages | Free ADHD Printables (Undated) | Starter |
| 702 | ADHD Brain Dump Template Free | Free ADHD Printables | Starter |
| 703 | ADHD Dopamine Menu Printable | Free ADHD Printables | Starter |
| 704 | ADHD Daily Planner for Work | Work & Study Focus | Starter |
| 705 | ADHD Daily Planner for College Students | Work & Study Focus | Starter |
| 706 | ADHD Overwhelm Reset Card | Overwhelm & Reset Tools | Starter |
| 707 | ADHD Wins Log Printable | Free ADHD Printables | Starter |
| 708 | ADHD New Year Reset (free 7-day) | New Year Reset (gentle) | Starter |
| 709 | Undated ADHD Planner: Start Any Day | Free ADHD Printables | Starter |
| 710 | Free ADHD Planner Template | Free ADHD Printables | Starter |
| 711 | ADHD Planner Pages Printable, 48 Undated Pages | FOCUS – ADHD Planner | $5 |
| 712 | ADHD Restart After a Missed Day | FOCUS – ADHD Planner | $5 |
| 713 | ADHD Priority Matrix Printable | FOCUS – ADHD Planner | $5 |
| 714 | ADHD Energy and Mood Tracker | Tips & Focus Hacks | $5 |
| 715 | ADHD Weekly Planner Printable | FOCUS – ADHD Planner | $5 |
| 716 | ADHD Morning and Evening Routine | Morning & Evening Routines | $5 |
| 717 | ADHD Budget Page (ADHD Tax) | Holidays, Gifts & Budget | $5 |
| 718 | ADHD Decision Menu Printable | Overwhelm & Reset Tools | $5 |
| 719 | ADHD Focus Blocks for Work | Work & Study Focus | $5 |
| 720 | ADHD Time Blindness Worksheet | Tips & Focus Hacks | $5 |
| 721 | ADHD Hyperfocus Exit Ramp | Tips & Focus Hacks | $5 |
| 722 | ADHD 2027 Planner Printable: Undated Pages | New Year Reset (gentle) | $5 |

Примечание: правило merge_batch «описание не повторяет надпись на картинке» — первое предложение переформулировано, чтобы не содержать текст картинки дословно (ключ при этом присутствует).

## Приложение Б. Порядок отображения досок профиля (для справки)

Рекомендованный порядок: Free ADHD Printables (Undated) → ADHD Digital Planner & GoodNotes → FOCUS – ADHD Planner → ADHD Tips & Focus Hacks → Overwhelm & Reset Tools → Morning & Evening Routines → Work & Study Focus → Holidays, Gifts & Budget → Home & Low-Energy Chores → New Year Reset → ADHD Planning… (чужие пины владелицы).

## Приложение В. Что осталось неизвестным (на 27.11)

- Какая цифра верна: «Обзор аналитики» (147) или страница пина (12); откуда расхождение.
- Объёмы поиска Pinterest по фразам с «adhd» (Trends их не показывает; нужны подсказки поиска, п. 4.4).
- Попадает ли трафик из приложения Pinterest в «Прямую связь» Gumroad.
- Применяется ли у Pinterest ограничение по теме здоровья к ADHD-контенту.
- Скрытый фильтр качества аккаунта (не виден ни в одном отчёте).
- Появится ли у партии 701 заметно больше показов, чем у остальных пинов (проверка 14.12 / 21.12).

## Приложение Г. Описания досок (на английском, для вставки владелицей)

- **ADHD Tips & Focus Hacks:** ADHD tips and focus hacks for everyday life: how to start a task, handle a messy day, take a break without guilt and restart after a missed day. Small, kind ideas you can try in five minutes. Save the ones that fit your brain.
- **ADHD Overwhelm & Reset Tools:** ADHD overwhelm reset ideas for when everything feels like too much. Brain dump pages, tiny first steps, calm-down checklists and gentle ways to choose just one thing. Simple tools to slow the day down and start again.
- **ADHD Morning & Evening Routines:** ADHD morning routine and evening routine ideas that stay flexible. Easy startup steps, low-pressure checklists and a soft way to end the day. Built for brains that forget steps, run late or need a very small plan.
- **ADHD Work & Study Focus:** ADHD focus tips for work, study and working from home. Short focus blocks, body doubling, task breakdowns and ways to get unstuck when the to-do list feels huge. One task at a time, no perfect schedule needed.
- **ADHD Holidays, Gifts & Budget:** ADHD holiday survival ideas: simple gift planning, budget-friendly gift ideas, gentle holiday schedules and ways to avoid decision overload. Plan a little, skip the pressure and keep the season calmer.
- **ADHD Home & Low-Energy Chores:** ADHD home and low-energy chore ideas for days when cleaning feels impossible. Five-minute resets, tiny chore steps, "good enough" routines and cozy ways to make a messy space easier to live in. No guilt, just one small step.
- **ADHD New Year Reset (Gentle):** A gentle ADHD new year reset: realistic goals, tiny habits and kind planning ideas for starting fresh without pressure. Choose one small change, plan flexibly and keep going even after a missed day.
- **ADHD Planning… (чужие пины):** ADHD planning ideas and inspiration: planner layouts, daily focus pages, brain dump sheets, routines and organization tips for adults with ADHD. A collection of helpful pins to save and try.
- **Free ADHD Printables (Undated):** Free ADHD printable planner pages and undated daily focus, brain dump and dopamine menu printables. Print at home, fill in by hand, start any day. Download the free 7-day Starter.
- **ADHD Digital Planner & GoodNotes:** ADHD digital planner ideas for GoodNotes, iPad and tablets: undated planner pages, stickers, covers and a one-task HTML planner. One task at a time, zero guilt.
- **FOCUS – ADHD Planner:** FOCUS planners for ADHD brains: printable, GoodNotes and HTML versions. Free 7-day trial, calm tools, one task at a time.
