"""Генератор статических страниц черновика сайта.

Запуск: python build.py  -> пишет *.html в корень репозитория.
Все тексты и цены — заглушки. Изображения — блоки .ph (заглушки).
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent

NAV = [
    ("index.html", "Главная"),
    ("courses.html", "Курсы"),
    ("topics.html", "Темы"),
    ("tests.html", "Тесты"),
    ("tips.html", "Советы"),
    ("mentor.html", "Наставник"),
]

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;600;700'
    '&family=IBM+Plex+Mono:wght@400;500&family=PT+Serif:ital,wght@0,400;0,700;1,400'
    '&display=swap" rel="stylesheet">'
)


def ph(label, cls="ph-card"):
    return f'<div class="ph {cls}">[фото: {escape(label)}]</div>'


def header(active="", mode="public"):
    if mode == "public":
        right = (
            '<a class="btn btn-ghost btn-sm" href="login.html">Войти</a>'
            '<a class="btn btn-primary btn-sm" href="register.html">Начать обучение →</a>'
        )
    else:
        right = (
            '<a class="btn btn-ghost btn-sm" href="notifications.html">Уведомления</a>'
            '<a class="btn btn-ghost btn-sm" href="profile.html">Профиль</a>'
        )
    links = "".join(
        f'<a href="{href}" class="{"active" if href == active else ""}">{label}</a>'
        for href, label in NAV
    )
    return (
        '<header class="topbar">'
        '<a class="brand" href="index.html"><span class="brand-mark">КК</span>'
        '<span><span class="brand-name">Кристина Коршунова</span><br>'
        '<span class="brand-sub">Историческое фехтование</span></span></a>'
        f'<nav class="nav">{links}</nav>'
        f'<div class="nav-right">{right}</div></header>'
    )


def footer():
    return '<footer class="footer wrap">Академия исторического фехтования · Кристина Коршунова</footer>'


def page(filename, title, body, active="", mode="public", extra_head=""):
    head = (
        '<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f"<title>{escape(title)} — Кристина Коршунова</title>"
        f"{FONTS}"
        '<link rel="stylesheet" href="assets/style.css">'
        f"{extra_head}</head><body>"
    )
    if mode == "auth":
        shell = (
            '<header class="topbar"><a class="brand" href="index.html"><span class="brand-mark">КК</span>'
            '<span class="brand-name">Кристина Коршунова</span></a>'
            '<a class="btn btn-ghost btn-sm" href="register.html">Регистрация →</a></header>'
            f"{body}{footer()}"
        )
    elif mode == "cabinet":
        shell = header(active, mode="cabinet") + body + footer()
    else:
        shell = header(active) + body + footer()
    (ROOT / filename).write_text(head + shell + "</body></html>", encoding="utf-8")


def cabinet_layout(active, main, aside=""):
    groups = [
        ("Обучение", [("dashboard.html", "Мой кабинет"), ("topics.html", "Темы обучения"), ("lessons.html", "Видеоуроки"), ("tests.html", "Задания и тесты")]),
        ("Аккаунт", [("notifications.html", "Уведомления"), ("profile.html", "Профиль и настройки"), ("purchases.html", "Покупки и чеки"), ("mentor.html", "Наставник")]),
        ("Материалы", [("tips.html", "Советы")]),
    ]
    side = ""
    for g, items in groups:
        side += f'<div class="group">{g}</div>'
        for href, label in items:
            cls = "active" if href == active else ""
            side += f'<a href="{href}" class="{cls}">{label}</a>'
    return (
        '<div class="cabinet"><aside class="sidebar">' + side + '</aside>'
        f'<main class="cab-main">{main}</main>'
        f'<aside class="aside">{aside}</aside></div>'
    )


def tree(done=0, total_modules=5, open_first=True):
    mods = [
        ("Модуль 1. Стойки Vom Tag и Pflug", [("Введение в федерверт", 12), ("Углы клинка", 9), ("Переходы между гвардиями", 14)]),
        ("Модуль 2. Контроль дистанции", [("Шаги и баланс", 11), ("Работа с дистанцией", 13)]),
        ("Модуль 3. Привязка клинка", [("Ключевая привязка", 10), ("Безопасные контр-действия", 12)]),
        ("Модуль 4. Тест и практика", [("Тест модуля", 8), ("Видеопрактика", 6)]),
        ("Модуль 5. Финал", [("Итоговый разбор", 7)]),
    ]
    out = '<div class="tree">'
    for i, (name, lessons) in enumerate(mods[:total_modules]):
        op = " open" if (i == 0 and open_first) else ""
        out += f'<details{op}><summary>{escape(name)}</summary><ul>'
        for j, (lname, mins) in enumerate(lessons):
            cls = "done" if i < done else ("" if i == done else "locked")
            out += f'<li class="{cls}"><span>{escape(lname)}</span><span class="mono">{mins} мин</span></li>'
        out += "</ul></details>"
    return out + "</div>"


# --------------------------------------------------------------------------- страницы

def p_index():
    body = f"""
<div class="wrap hero">
  <div>
    <span class="chip">Академия исторического фехтования</span>
    <h1 style="margin-top:16px">Искусство клинка: от первых шагов до свободного спарринга</h1>
    <p class="muted">Онлайн-школа HEMA: видеоуроки по федерверту, монтанте и работе с телом, тесты по историческим трактатам и личные разборы с наставником.</p>
    <div class="btn-row">
      <a class="btn btn-primary" href="courses.html">Выбрать тему обучения →</a>
      <a class="btn" href="login.html">Войти в аккаунт</a>
    </div>
    <div class="stats"><div><strong>6 тем</strong><span>От базы до меча</span></div><div><strong>34 урока</strong><span>С разбором техники</span></div><div><strong>I–IV</strong><span>Ступени мастера</span></div></div>
  </div>
  {ph("главное фото: поединок в зале", "ph-hero")}
</div>
<section class="section-alt"><div class="wrap">
  <div class="section-head"><h2>Галерея курсов</h2><p>Листайте доступные программы и переходите к полному каталогу</p></div>
  <div class="grid grid-4">
    {''.join(f'<div class="card"><div class="ph" style="min-height:140px">[фото курса {i}]</div><div class="meta"><span class="chip">{t}</span><span>{m}</span></div><h3>{n}</h3><p class="muted">{d}</p><div class="meta"><span class="price">{p} ₽</span><a class="btn btn-sm" href="course.html">Открыть →</a></div></div>'
      for i, (t, m, n, d, p) in enumerate([
        ("Оружие · новичок", "5 модулей · 15 уроков", "Федерверт: от базы до спарринга", "Хваты, стойки Vom Tag и Pflug, удары оберхау.", "4 900"),
        ("Оружие · база", "4 модуля · 12 уроков", "Монтанте: двуручный меч", "Инерционные круги и правила Фигейредо.", "3 900"),
        ("Механика тела", "3 модуля · 9 уроков", "Биомеханика и работа ног", "Баланс, перенос центра тяжести.", "2 900"),
        ("Оружие", "3 модуля · 8 уроков", "Защита и контр-атака", "Чувство клинка и безопасные контр-действия.", "3 400"),
      ], 1))}
  </div>
</div></section>
<section><div class="wrap">
  <div class="section-head"><h2>Всё для последовательной подготовки</h2><p>Каждый раздел решает конкретную задачу между тренировками в зале</p></div>
  <div class="grid grid-4">
    <div class="card"><h3>Видеоуроки</h3><p class="muted">Удобный плеер с таймкодами, разбором ошибок и конспектом.</p></div>
    <div class="card"><h3>Тесты и XP</h3><p class="muted">Визуальные задания по позициям и накопление опыта по ступеням.</p></div>
    <div class="card"><h3>Наставник</h3><p class="muted">Прямые вопросы тренеру и комментарии к вашей технике.</p></div>
    <div class="card"><h3>Советы</h3><p class="muted">Иллюстрированные памятки по разминке и уходу за клинком.</p></div>
  </div>
</div></section>
<section class="section-alt"><div class="wrap card" style="display:grid;grid-template-columns:1.2fr 1fr;gap:32px;align-items:center">
  <div>
    <div style="display:flex;gap:12px;align-items:center">{ph("фото наставницы", "ph-avatar")}<div><strong>Кристина Коршунова</strong><br><span class="muted italic">Старший наставник · Немецкая школа длинного меча</span></div></div>
    <p class="italic" style="font-size:20px;margin-top:16px">«Мы строим обучение так, чтобы даже дома перед зеркалом вы понимали биомеханику стойки, логику привязки и безопасную работу с оружием.»</p>
    <div class="btn-row"><a class="btn btn-primary" href="register.html">Создать профиль ученика →</a><a class="btn" href="tips.html">Читать памятку по клинку</a></div>
  </div>
  {ph("натюрморт: клинок и трактат", "ph-hero")}
</div></section>
"""
    page("index.html", "Главная", body, active="index.html")


def p_courses():
    cards = "".join(
        f'<div class="card"><div class="ph" style="min-height:160px">[фото курса]</div><div class="meta"><span class="chip">{t}</span><span>{m}</span></div><h3>{n}</h3><p class="muted">{d}</p><div class="meta"><span class="price">{p} ₽</span><a class="btn btn-sm" href="course.html">Открыть →</a></div></div>'
        for t, m, n, d, p in [
            ("Оружие · новичок", "5 модулей · 15 уроков", "Федерверт: от базы до спарринга", "Хваты, стойки, удары оберхау.", "4 900"),
            ("Оружие · база", "4 модуля · 12 уроков", "Монтанте: двуручный меч", "Круги, правила Фигейредо, смена траекторий.", "3 900"),
            ("Механика тела", "3 модуля · 9 уроков", "Биомеханика и работа ног", "Баланс и перенос центра тяжести.", "2 900"),
            ("Оружие", "3 модуля · 8 уроков", "Защита и контр-атака", "Чувство клинка и контр-действия.", "3 400"),
            ("Механика тела", "2 модуля · 6 уроков", "Дистанция и шаг", "Приставные и скрестные шаги.", "2 400"),
            ("Оружие · продвинутый", "6 модулей · 18 уроков", "Свободный спарринг", "Тактика, темп и безопасность в паре.", "6 900"),
        ]
    )
    body = f"""<section><div class="wrap">
  <div class="section-head"><h1>Галерея курсов</h1><p>Программы по трактатам и механике тела. Цены — заглушки.</p></div>
  <div class="grid grid-3">{cards}</div>
</div></section>"""
    page("courses.html", "Галерея курсов", body, active="courses.html")


def p_course():
    body = f"""<section><div class="wrap grid grid-2" style="align-items:start">
  <div>
    <span class="chip">Оружие · новичок</span>
    <h1 style="margin-top:12px">Федерверт: от базы до спарринга</h1>
    {ph("обложка курса", "ph-hero")}
    <h3 style="margin-top:24px">Программа курса</h3>
    <div class="tree">{tree(done=0, open_first=True)}</div>
  </div>
  <aside class="card" style="position:sticky;top:90px">
    <div class="price" style="font-size:28px">4 900 ₽</div>
    <p class="muted">5 модулей · 15 уроков · тесты и видеопрактика</p>
    <ul style="padding-left:18px"><li>Видеоуроки с таймкодами</li><li>Тест после каждого модуля</li><li>Разбор видеопрактики наставником</li><li>Сертификат по итогам</li></ul>
    <div class="btn-row"><a class="btn btn-primary btn-block" href="options.html">Купить курс →</a></div>
    <div class="btn-row"><a class="btn btn-block" href="options.html">Выбрать отдельные уроки</a></div>
  </aside>
</div></section>"""
    page("course.html", "Программа курса", body, active="courses.html")


def p_topics():
    cards = "".join(
        f'<div class="card"><span class="chip">{tag}</span><h3 style="margin-top:12px">{n}</h3><p class="muted">{d}</p><div class="btn-row"><a class="btn btn-sm" href="lessons.html">{b} →</a></div></div>'
        for tag, n, d, b in [
            ("База · оружие", "Стойки Vom Tag, Pflug и Ochs", "Углы клинка, переходы между гвардиями, контроль дистанции.", "Изучить тему"),
            ("Механика тела", "Работа ног и перенос центра", "Приставные и скрестные шаги, баланс в выпаде.", "Изучить тему"),
            ("Выбор наставника", "Привязка и чувство клинка", "Инициатива, безопасные контр-действия в темпе.", "Начать тему"),
        ]
    )
    body = f"""<section><div class="wrap"><div class="section-head"><h1>Темы обучения</h1><p>Выберите направление, которое дополнит текущий прогресс</p></div>
<div class="grid grid-3">{cards}</div></div></section>"""
    page("topics.html", "Темы обучения", body, active="topics.html", mode="cabinet")


def p_lessons():
    main = f"""<h1>Каталог видеоуроков</h1><p class="muted">Курс «Федерверт: от базы до спарринга»</p>
<div class="progress"><span style="width:33%"></span></div><p class="mono" style="margin-top:8px">5 из 15 уроков · 33%</p>
<div class="card" style="margin-top:16px">{tree(done=1)}</div>"""
    page("lessons.html", "Каталог видеоуроков", cabinet_layout("lessons.html", main), mode="cabinet")


def p_dashboard():
    main = f"""<h1>Личный кабинет</h1>
<div class="card card-tone"><span class="chip">Вы остановились здесь</span><h3 style="margin-top:12px">Модуль 1. Стойки Vom Tag и Pflug</h3>
<p class="muted">Углы клинка · 9 мин</p><div class="progress"><span style="width:40%"></span></div><div class="btn-row"><a class="btn btn-primary" href="player.html">Продолжить урок →</a></div></div>
<h3 style="margin-top:28px">Прогресс по ступеням</h3>
<div class="grid grid-3">
  <div class="card"><span class="chip-gold chip">Ступень I</span><h4 style="margin-top:10px">База</h4><div class="progress"><span style="width:70%"></span></div></div>
  <div class="card"><span class="chip">Ступень II</span><h4 style="margin-top:10px">Механика</h4><div class="progress"><span style="width:20%"></span></div></div>
  <div class="card"><span class="chip-grey chip">Ступень III</span><h4 style="margin-top:10px">Спарринг</h4><p class="muted">Откроется после теста</p></div>
</div>
<h3 style="margin-top:28px">Рекомендации</h3>
<div class="grid grid-3">
  <div class="card"><h4>Стойки Vom Tag и Pflug</h4><p class="muted">Разбор углов клинка.</p><a class="btn btn-sm" href="topics.html">Изучить →</a></div>
  <div class="card"><h4>Работа ног</h4><p class="muted">Приставные и скрестные шаги.</p><a class="btn btn-sm" href="topics.html">Изучить →</a></div>
  <div class="card"><h4>Видеопрактика</h4><p class="muted">Загрузите запись и получите разбор.</p><a class="btn btn-sm" href="practice.html">Сдать →</a></div>
</div>"""
    aside = f"""<span class="chip-gold chip">Забавный факт</span><p class="italic" style="margin-top:10px">Заглушка: короткий факт о трактатах XV века.</p>
<h4 style="margin-top:24px">Сообщения наставника</h4><div class="card"><p class="muted">Заглушка: «Обратите внимание на угол клинка в переходе».</p></div>"""
    page("dashboard.html", "Мой кабинет", cabinet_layout("dashboard.html", main, aside), mode="cabinet")


def p_player():
    main = f"""<h1>Углы клинка</h1><p class="muted">Модуль 1 · урок 2 из 3</p>
<div class="player">[видеоплеер — заглушка]</div>
<div class="btn-row"><a class="btn" href="lessons.html">← К уроку 1</a><a class="btn btn-primary" href="test.html">Отметить просмотр и открыть тест →</a></div>
<h3 style="margin-top:24px">Задание</h3><div class="card"><p>Заглушка: повторите переход из Vom Tag в Pflug 20 раз перед зеркалом и запишите видео 30 с.</p></div>"""
    aside = f"""<h4>Конспект</h4><p class="muted">Заглушка: таймкоды и короткий конспект урока.</p>
<h4 style="margin-top:20px">Ваш вопрос наставнику</h4><div class="field"><textarea placeholder="Заглушка: задайте вопрос"></textarea></div><button class="btn btn-block">Отправить</button>"""
    page("player.html", "Проигрыватель", cabinet_layout("lessons.html", main, aside), mode="cabinet")


def p_practice():
    main = f"""<h1>Сдача видеопрактики</h1><p class="muted">Загрузите видео и получите разбор наставника</p>
<div class="card"><div class="ph" style="min-height:200px">[зона загрузки видео — заглушка]</div><div class="btn-row"><button class="btn btn-primary">Загрузить видео</button></div></div>
<h3 style="margin-top:24px">Статус</h3><span class="chip-warn chip">На проверке</span><p class="muted" style="margin-top:8px">Заглушка: ответ наставника в течение 3 дней.</p>"""
    page("practice.html", "Видеопрактика", cabinet_layout("lessons.html", main), mode="cabinet")


def p_tests():
    cards = "".join(
        f'<div class="card"><span class="chip">{t}</span><h3 style="margin-top:10px">{n}</h3><p class="muted">{d}</p><a class="btn btn-sm" href="test.html">Открыть →</a></div>'
        for t, n, d in [("Тест", "Тест модуля 1", "8 вопросов, порог 80%"), ("Визуальный", "Позиции фехтовальщика", "Выберите стойку по изображению"), ("Упражнение", "Упражнения к теме", "Практика дома и в зале")]
    )
    main = f"""<h1>Задания, тесты и достижения</h1><p class="muted">XP за выполненные задания по ступеням</p>
<div class="grid grid-3">{cards}</div>
<h3 style="margin-top:28px">Процесс прохождения теста</h3>
<ol><li>Просмотр урока</li><li>Тест модуля (порог 80%)</li><li>Видеопрактика</li><li>Разбор наставника</li></ol>"""
    page("tests.html", "Задания и тесты", cabinet_layout("tests.html", main), mode="cabinet")


def p_test():
    main = f"""<h1>Тест модуля 1</h1><p class="muted">Вопрос 3 из 8 · заглушка</p>
<div class="progress"><span style="width:37%"></span></div>
<div class="card" style="margin-top:16px"><h3>Какой угол клинка в Vom Tag?</h3>
<div class="check"><input type="radio" name="q"> Вариант А (заглушка)</div>
<div class="check"><input type="radio" name="q"> Вариант Б (заглушка)</div>
<div class="check"><input type="radio" name="q"> Вариант В (заглушка)</div>
<div class="btn-row"><button class="btn btn-primary">Ответить →</button></div></div>"""
    page("test.html", "Тест модуля", cabinet_layout("tests.html", main), mode="cabinet")


def p_visual_test():
    main = f"""<h1>Визуальный тест: позиции фехтовальщика</h1>
<div class="grid grid-2"><div class="ph" style="min-height:260px">[изображение стойки — заглушка]</div>
<div class="card"><h3>Определите стойку</h3><div class="check"><input type="radio" name="v"> Vom Tag</div><div class="check"><input type="radio" name="v"> Pflug</div><div class="check"><input type="radio" name="v"> Ochs</div><div class="btn-row"><button class="btn btn-primary">Проверить</button></div></div></div>"""
    page("visual-test.html", "Визуальный тест", cabinet_layout("tests.html", main), mode="cabinet")


def p_test_result(filename, title, status, chip, text, cta):
    main = f"""<h1>{title}</h1><span class="{chip}">{status}</span>
<div class="card" style="margin-top:16px"><p>{text}</p><div class="btn-row">{cta}</div></div>"""
    page(filename, title, cabinet_layout("tests.html", main), mode="cabinet")


def p_options():
    body = f"""<section><div class="wrap"><div class="section-head"><h1>Выбор уроков и пакетов</h1><p>Уроки ещё не открыты — выберите модули или весь курс</p></div>
<div class="grid grid-3">
  <div class="card"><h3>Базовый старт</h3><p class="muted">Модуль 1 · 3 урока</p><div class="price">1 200 ₽</div><div class="btn-row"><a class="btn btn-primary btn-sm" href="checkout.html">Выбрать</a></div></div>
  <div class="card"><h3>Модули 1–3</h3><p class="muted">9 уроков · тесты</p><div class="price">3 200 ₽</div><div class="btn-row"><a class="btn btn-primary btn-sm" href="checkout.html">Выбрать</a></div></div>
  <div class="card"><h3>Полный курс</h3><p class="muted">15 уроков · сертификат</p><div class="price">4 900 ₽</div><div class="btn-row"><a class="btn btn-primary btn-sm" href="checkout.html">Выбрать</a></div></div>
</div>
<h3 style="margin-top:28px">Докупка модулей к «Базовому старту»</h3><p class="muted">Заглушка: оставшиеся модули со скидкой.</p><a class="btn" href="checkout.html">Докупить →</a>
</div></section>"""
    page("options.html", "Выбор уроков", body, active="courses.html")


def p_checkout():
    main = f"""<h1>Оплата выбранных уроков</h1>
<div class="card"><table><tr><th>Позиция</th><th>Цена</th></tr><tr><td>Базовый старт (заглушка)</td><td class="price">1 200 ₽</td></tr><tr><td>Итого</td><td class="price">1 200 ₽</td></tr></table>
<div class="btn-row"><a class="btn btn-primary" href="access-granted.html">Оплатить →</a></div><p class="muted" style="margin-top:12px">Платёжный провайдер подключается на следующем этапе. Данные карты здесь не вводятся.</p></div>"""
    page("checkout.html", "Оплата", cabinet_layout("purchases.html", main), mode="cabinet")


def p_login():
    body = """<div class="card form-card"><h2>Вход в кабинет</h2><p class="italic muted">Войдите, чтобы продолжить уроки и тесты</p>
<div class="field"><label>Электронная почта</label><input type="email" placeholder="you@example.com"></div>
<div class="field"><label>Пароль <a href="reset.html" style="float:right;font-size:12px">Забыли пароль?</a></label><input type="password" placeholder="••••••••"></div>
<label class="check"><input type="checkbox" checked> Запомнить меня на этом устройстве</label>
<button class="btn btn-primary btn-block">Войти в кабинет →</button>
<div style="height:10px"></div><a class="btn btn-block" href="register.html">Создать профиль</a></div>"""
    page("login.html", "Авторизация", body, mode="auth")


def p_reset():
    body = """<div class="card form-card"><h2>Восстановление пароля</h2><p class="muted">Укажите почту — отправим ссылку для нового пароля.</p>
<div class="field"><label>Электронная почта</label><input type="email"></div><button class="btn btn-primary btn-block">Отправить ссылку</button>
<div class="btn-row"><a href="login.html">← Назад ко входу</a></div></div>"""
    page("reset.html", "Восстановление пароля", body, mode="auth")


def p_register():
    body = """<div class="card form-card"><div class="steps"><span class="on"></span><span></span><span></span></div>
<h2>Регистрация</h2><p class="muted">Шаг 1 из 3 — создайте профиль</p>
<div class="field"><label>Имя</label><input></div><div class="field"><label>Электронная почта</label><input type="email"></div>
<div class="field"><label>Пароль</label><input type="password"></div>
<label class="check"><input type="checkbox"> Согласен с условиями и политикой</label>
<button class="btn btn-primary btn-block">Продолжить →</button></div>"""
    page("register.html", "Регистрация и онбординг", body, mode="auth")


def p_confirm():
    body = """<div class="card form-card"><div class="steps"><span class="on"></span><span class="on"></span><span></span></div>
<h2>Подтверждение аккаунта</h2><p class="muted">Введите код из письма (шаг 2 из 3).</p>
<div class="field"><label>Код из письма</label><input maxlength="6" placeholder="______"></div>
<button class="btn btn-primary btn-block">Подтвердить</button><div class="btn-row"><a href="#">Отправить код ещё раз</a></div></div>"""
    page("confirm.html", "Подтверждение аккаунта", body, mode="auth")


def p_onboarding():
    body = """<div class="card form-card"><div class="steps"><span class="on"></span><span class="on"></span><span class="on"></span></div>
<h2>Онбординг</h2><p class="muted">Шаг 3 из 3 — расскажите о своём опыте</p>
<div class="field"><label>Опыт</label><select><option>Новичок</option><option>Есть база</option></select></div>
<div class="field"><label>Цель</label><select><option>Для себя</option><option>Для турниров</option></select></div>
<button class="btn btn-primary btn-block">Начать обучение →</button></div>"""
    page("onboarding.html", "Онбординг", body, mode="auth")


def p_guest_stub(filename, title, body_html):
    page(filename, title, f'<section><div class="wrap">{body_html}</div></section>', active="")


def p_notifications():
    main = """<h1>Уведомления и поиск</h1><div class="field"><input placeholder="Поиск по урокам, темам и наставнику (заглушка)"></div>
<div class="card"><p><span class="chip">Наставник</span> Заглушка: ответ на ваш вопрос готов.</p></div>
<div class="card" style="margin-top:12px"><p><span class="chip-gold chip">Система</span> Заглушка: тест модуля 1 доступен.</p></div>"""
    page("notifications.html", "Уведомления", cabinet_layout("notifications.html", main), mode="cabinet")


def p_profile():
    main = """<h1>Профиль и настройки</h1>
<div class="card" style="max-width:520px"><div class="field"><label>Имя</label><input value="Заглушка"></div><div class="field"><label>Почта</label><input value="student@example.com"></div><button class="btn btn-primary">Сохранить</button></div>"""
    page("profile.html", "Профиль", cabinet_layout("profile.html", main), mode="cabinet")


def p_purchases():
    main = """<h1>История покупок и чеки</h1>
<table><tr><th>Дата</th><th>Позиция</th><th>Сумма</th><th>Чек</th></tr>
<tr><td>— (заглушка)</td><td>Базовый старт</td><td class="price">1 200 ₽</td><td><a href="#">PDF</a></td></tr></table>"""
    page("purchases.html", "Покупки и чеки", cabinet_layout("purchases.html", main), mode="cabinet")


def p_access(filename, title, chip, text):
    main = f"""<h1>{title}</h1><span class="{chip}">Статус</span><div class="card" style="margin-top:16px"><p>{text}</p><div class="btn-row"><a class="btn btn-primary" href="dashboard.html">В кабинет →</a><a class="btn" href="checkout.html">Попробовать снова</a></div></div>"""
    page(filename, title, cabinet_layout("purchases.html", main), mode="cabinet")


def p_certificate():
    body = """<section><div class="wrap"><div class="cert"><p class="label">Сертификат</p><h2>Об окончании курса</h2>
<p class="italic">Заглушка: настоящим подтверждается, что ученик (имя) завершил курс «Федерверт: от базы до спарринга».</p>
<p class="mono">Дата: 01.01.2027 · Номер: 000000</p><div class="btn-row" style="justify-content:center"><a class="btn btn-primary" href="#">Скачать PDF</a></div></div></div></section>"""
    page("certificate.html", "Сертификат", body, mode="cabinet", active="")


def p_end():
    body = """<section><div class="wrap"><h1>Курс завершён (100%)</h1><p class="muted">Заглушка: поздравление и рекомендации</p>
<div class="grid grid-3"><div class="card"><h4>Следующий курс</h4><p class="muted">Монтанте: двуручный меч</p></div><div class="card"><h4>Сертификат</h4><a href="certificate.html">Открыть сертификат →</a></div><div class="card"><h4>Наставник</h4><a href="mentor.html">Задать вопрос →</a></div></div></div></section>"""
    page("course-done.html", "Курс завершён", body, mode="cabinet")


def p_mentor():
    main = """<h1>Наставник и вопросы</h1>
<div class="grid grid-3"><div class="card"><span class="chip">Активный</span><h4 style="margin-top:8px">Угол клинка в Vom Tag</h4><p class="muted">Заглушка: ответ ожидается</p></div>
<div class="card"><span class="chip-grey chip">Архив</span><h4 style="margin-top:8px">Вопрос по разминке</h4></div>
<div class="card"><span class="chip-grey chip">К уроку</span><h4 style="margin-top:8px">Урок 2 · Углы клинка</h4></div></div>
<div class="field" style="margin-top:20px"><textarea placeholder="Новый вопрос тренеру (заглушка)"></textarea></div><button class="btn btn-primary">Отправить</button>"""
    page("mentor.html", "Наставник", cabinet_layout("mentor.html", main), mode="cabinet")


def p_tips():
    body = """<section><div class="wrap"><div class="section-head"><h1>Советы</h1><p>Памятки по разминке и уходу за клинком</p></div>
<div class="grid grid-2"><div class="card"><h3>Разминка перед тренировкой</h3><p class="muted">Заглушка: краткий текст памятки.</p><a href="tips-blade.html">Читать →</a></div>
<div class="card"><h3>Как ухаживать за клинком</h3><p class="muted">Заглушка: краткий текст статьи.</p><a href="tips-blade.html">Читать →</a></div></div></div></section>"""
    page("tips.html", "Советы", body, active="tips.html")


def p_tips_blade():
    body = """<section><div class="wrap" style="max-width:760px"><span class="chip">Статья</span><h1 style="margin-top:12px">Как ухаживать за клинком</h1>
<p class="muted">Заглушка: текст статьи, иллюстрации и шаги ухода.</p>
<div class="ph" style="min-height:260px;margin:20px 0">[иллюстрация — заглушка]</div><p>Заглушка: основной текст статьи.</p></div></section>"""
    page("tips-blade.html", "Статья: уход за клинком", body, active="tips.html")


def p_auth_placeholder_profile():
    pass


PAGES = [
    p_index, p_courses, p_course, p_options, p_topics, p_lessons, p_dashboard, p_player, p_practice,
    p_tests, p_test, p_visual_test,
    lambda: p_test_result("test-passed.html", "Тест сдан, задание на проверке", "Ждёт проверки", "chip-warn chip", "Заглушка: тест сдан на 92%. Видеопрактика отправлена наставнику.", '<a class="btn" href="practice.html">К практике</a>'),
    lambda: p_test_result("test-retake.html", "Нужна пересдача теста (<80%)", "Пересдача", "chip chip", "Заглушка: результат 64%. Повторите материал модуля и пройдите тест снова.", '<a class="btn btn-primary" href="test.html">Пересдать →</a>'),
    lambda: p_test_result("course-start.html", "Старт курса: модуль 1 открыт", "Вариант 1", "chip chip", "Заглушка: первый модуль открыт, начните с первого урока.", '<a class="btn btn-primary" href="lessons.html">Начать урок →</a>'),
    lambda: p_test_result("video-watched.html", "Видео просмотрено, открыт тест", "Вариант 2", "chip-green chip", "Заглушка: урок просмотрен, тест модуля доступен.", '<a class="btn btn-primary" href="test.html">Пройти тест →</a>'),
    p_end, p_certificate, p_checkout,
    lambda: p_access("access-granted.html", "Доступ открыт после оплаты", "chip-green chip", "Заглушка: оплата прошла, уроки выбранного пакета открыты."),
    lambda: p_access("payment-failed.html", "Оплата не прошла — доступ закрыт", "chip-warn chip", "Заглушка: проверьте карту или выберите другой способ оплаты."),
    p_login, p_reset, p_register, p_confirm, p_onboarding,
    p_notifications, p_profile, p_purchases, p_mentor, p_tips, p_tips_blade,
]


def main():
    for fn in PAGES:
        fn()
    print(f"Pages built: {len(PAGES)} builders")


if __name__ == "__main__":
    main()
