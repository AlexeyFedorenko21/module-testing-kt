# -*- coding: utf-8 -*-
"""
Генератор отчёта по итоговой работе в формате .docx.

Заполните блок TITLE ниже своими данными и запустите:
    py generate_report.py

Будет создан файл: Отчет_итоговая_работа.docx
В тело отчёта вставлены подписи к скриншотам — добавьте свои изображения
в отмеченные места (Вставка → Рисунки) либо замените маркеры [СКРИНШОТ ...].
"""
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.shared import Pt, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ============================ ДАННЫЕ ТИТУЛЬНОГО ЛИСТА ============================
TITLE = {
    "institution": "[Наименование учебного заведения]",
    "department": "[Отделение / кафедра]",
    "work_type": "ИТОГОВАЯ РАБОТА",
    "discipline": "Модульное тестирование веб-приложений",
    "topic": "Разработка автотестов для интернет-магазина OpenCart\n"
             "с использованием Selenium и pytest",
    "student": "[Фамилия Имя Отчество студента]",
    "group": "[Группа]",
    "teacher": "[Фамилия И.О. преподавателя]",
    "city": "[Город]",
    "year": "2026",
}
# ===============================================================================


def set_base_font(document, name="Times New Roman", size=14):
    style = document.styles["Normal"]
    style.font.name = name
    style.font.size = Pt(size)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), name)


def add_heading(document, text, level=1):
    h = document.add_heading(text, level=level)
    for run in h.runs:
        run.font.name = "Times New Roman"
        run.font.color.rgb = RGBColor(0, 0, 0)
    return h


def add_para(document, text, bold=False, align=None, size=14, italic=False):
    p = document.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.size = Pt(size)
    run.font.name = "Times New Roman"
    if align is not None:
        p.alignment = align
    p.paragraph_format.line_spacing = 1.5
    return p


def add_screenshot_placeholder(document, caption):
    """Рамка-подсказка, куда вставить скриншот, плюс подпись."""
    p = document.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f"[ ВСТАВЬТЕ СКРИНШОТ: {caption} ]")
    run.italic = True
    run.font.size = Pt(12)
    run.font.color.rgb = RGBColor(0x80, 0x80, 0x80)
    cap = document.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    crun = cap.add_run(caption)
    crun.italic = True
    crun.font.size = Pt(12)


def add_toc(document):
    """Вставляет авто-оглавление (обновляется в Word: F9 → «Обновить целиком»)."""
    paragraph = document.add_paragraph()
    run = paragraph.add_run()
    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = 'TOC \\o "1-3" \\h \\z \\u'
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "separate")
    fldText = OxmlElement("w:t")
    fldText.text = "Оглавление будет здесь. Обновите его в Word: ПКМ → «Обновить поле» (F9)."
    fldChar3 = OxmlElement("w:fldChar")
    fldChar3.set(qn("w:fldCharType"), "end")
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    fldText_run = OxmlElement("w:r")
    fldText_run.append(fldText)
    run._r.append(fldText_run)
    run._r.append(fldChar3)


def build():
    doc = Document()
    set_base_font(doc)

    # поля страницы
    for section in doc.sections:
        section.top_margin = Pt(2 * 28.35)
        section.bottom_margin = Pt(2 * 28.35)
        section.left_margin = Pt(3 * 28.35)
        section.right_margin = Pt(1.5 * 28.35)

    # ----------------------------- ТИТУЛЬНЫЙ ЛИСТ -----------------------------
    add_para(doc, TITLE["institution"], bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_para(doc, TITLE["department"], align=WD_ALIGN_PARAGRAPH.CENTER)
    for _ in range(6):
        doc.add_paragraph()
    add_para(doc, TITLE["work_type"], bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=20)
    add_para(doc, f"по дисциплине «{TITLE['discipline']}»",
             align=WD_ALIGN_PARAGRAPH.CENTER, size=16)
    doc.add_paragraph()
    add_para(doc, f"на тему: «{TITLE['topic']}»", bold=True,
             align=WD_ALIGN_PARAGRAPH.CENTER, size=16)
    for _ in range(6):
        doc.add_paragraph()

    # блок «Выполнил / Проверил» справа
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.add_run(f"Выполнил(а): студент(ка) гр. {TITLE['group']}\n").font.size = Pt(14)
    p.add_run(f"{TITLE['student']}\n").font.size = Pt(14)
    p.add_run(f"Проверил(а): {TITLE['teacher']}").font.size = Pt(14)

    for _ in range(4):
        doc.add_paragraph()
    add_para(doc, f"{TITLE['city']}, {TITLE['year']}", align=WD_ALIGN_PARAGRAPH.CENTER)

    doc.add_page_break()

    # ------------------------------- ОГЛАВЛЕНИЕ -------------------------------
    add_heading(doc, "Оглавление", level=1)
    add_toc(doc)
    doc.add_page_break()

    # ------------------------------- ВВЕДЕНИЕ ---------------------------------
    add_heading(doc, "Введение", level=1)
    add_para(doc,
        "Целью итоговой работы является получение практических навыков "
        "автоматизированного тестирования веб-приложений. В рамках работы "
        "необходимо развернуть локально интернет-магазин на платформе OpenCart "
        "с помощью Docker Compose, изучить основы работы с библиотекой Selenium "
        "(первый запуск браузера, поиск элементов, ожидания) и разработать не "
        "менее 10 автоматизированных тестов для развёрнутого сайта.")
    add_para(doc, "Для достижения цели поставлены следующие задачи:")
    for t in [
        "развернуть docker-compose.yml на локальном компьютере;",
        "изучить материалы по Selenium (первый запуск, поиск элементов, ожидания);",
        "выбрать инструменты автоматизации (Python, Selenium, pytest);",
        "разработать и описать не менее 10 автотестов;",
        "запустить тесты и зафиксировать результаты.",
    ]:
        b = doc.add_paragraph(t, style="List Bullet")
        b.paragraph_format.line_spacing = 1.5

    add_para(doc,
        "Объект тестирования — интернет-магазин OpenCart 4.0.2, развёрнутый "
        "по адресу http://localhost:8080. Средство автоматизации — Selenium "
        "WebDriver с использованием языка Python и фреймворка pytest.")
    doc.add_page_break()

    # --------------------------- 1. РАЗВЁРТЫВАНИЕ -----------------------------
    add_heading(doc, "1. Развёртывание сайта в Docker", level=1)
    add_para(doc,
        "Для развёртывания тестируемого сайта используется файл "
        "docker-compose.yml, который поднимает три контейнера: интернет-магазин "
        "OpenCart, базу данных MariaDB и веб-интерфейс управления БД phpMyAdmin.")

    add_heading(doc, "1.1. Установка Docker Desktop", level=2)
    add_para(doc,
        "Перед началом работы установлен Docker Desktop. Проверка установки "
        "выполняется командой docker --version.")
    add_screenshot_placeholder(doc, "Рисунок 1 — Версия установленного Docker")

    add_heading(doc, "1.2. Запуск контейнеров", level=2)
    add_para(doc, "В каталоге с файлом docker-compose.yml выполнена команда:")
    code = doc.add_paragraph("docker compose up -d")
    code.runs[0].font.name = "Consolas"
    add_para(doc,
        "Команда скачивает образы и запускает контейнеры в фоновом режиме. "
        "Список запущенных контейнеров проверяется командой docker ps.")
    add_screenshot_placeholder(doc, "Рисунок 2 — Запущенные контейнеры (docker ps)")

    add_heading(doc, "1.3. Проверка работы магазина", level=2)
    add_para(doc,
        "После запуска магазин открывается в браузере по адресу "
        "http://localhost:8080. Витрина магазина с товарами подтверждает "
        "успешное развёртывание.")
    add_screenshot_placeholder(doc, "Рисунок 3 — Главная страница магазина OpenCart")
    doc.add_page_break()

    # --------------------------- 2. ИНСТРУМЕНТЫ -------------------------------
    add_heading(doc, "2. Используемые инструменты и подход", level=1)
    add_para(doc,
        "Для написания автотестов выбран язык Python и библиотека Selenium "
        "WebDriver — стандарт для автоматизации действий в браузере. Запуск "
        "тестов организован с помощью фреймворка pytest, который предоставляет "
        "удобные фикстуры, маркеры и наглядный отчёт о результатах.")
    add_para(doc,
        "Проект построен по паттерну Page Object: логика взаимодействия со "
        "страницами вынесена в отдельные классы (каталог pages), а сами тесты "
        "(каталог tests) содержат только проверки. Это повышает читаемость и "
        "упрощает поддержку тестов.")
    add_para(doc, "Ключевые приёмы, изученные по материалам Selenium:")
    for t in [
        "первый запуск — создание объекта webdriver.Chrome() и открытие страницы;",
        "поиск элементов — локаторы By.ID, By.CSS_SELECTOR, By.XPATH, By.LINK_TEXT;",
        "ожидания — явные ожидания WebDriverWait и expected_conditions вместо "
        "«хрупких» пауз time.sleep().",
    ]:
        b = doc.add_paragraph(t, style="List Bullet")
        b.paragraph_format.line_spacing = 1.5
    add_screenshot_placeholder(doc, "Рисунок 4 — Структура проекта в редакторе кода")
    doc.add_page_break()

    # --------------------------- 3. АВТОТЕСТЫ ---------------------------------
    add_heading(doc, "3. Разработанные автотесты", level=1)
    add_para(doc,
        "Разработано 13 автотестов, сгруппированных по функциональности. "
        "Перечень тестов приведён в таблице 1.")

    tests = [
        ("1", "test_home_page_loads", "Главная открывается, есть логотип", "smoke"),
        ("2", "test_search_box_is_present", "Есть поле и кнопка поиска", "smoke"),
        ("3", "test_contact_page_loads", "Открывается страница «Contact Us»", "smoke"),
        ("4", "test_search_existing_product", "Поиск «MacBook» возвращает товары", "search"),
        ("5", "test_search_nonexistent_product", "Мусорный запрос — «нет товаров»", "search"),
        ("6", "test_open_product_card", "Из выдачи открывается карточка товара", "search"),
        ("7", "test_register_page_opens", "Форма регистрации содержит поля", "account"),
        ("8", "test_register_new_user", "Регистрация нового пользователя успешна", "account"),
        ("9", "test_register_requires_agreement", "Пустая форма даёт ошибку", "account"),
        ("10", "test_login_with_invalid_credentials", "Неверный вход — ошибка", "account"),
        ("11", "test_featured_products_displayed", "На главной отображаются товары", "ui"),
        ("12", "test_account_menu_has_register_and_login", "В меню есть Register и Login", "ui"),
        ("13", "test_add_product_to_cart", "Товар добавляется в корзину", "cart"),
    ]
    add_para(doc, "Таблица 1 — Перечень автотестов", italic=True)
    table = doc.add_table(rows=1, cols=4)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = table.rows[0].cells
    for i, name in enumerate(["№", "Название теста", "Что проверяет", "Маркер"]):
        hdr[i].paragraphs[0].add_run(name).bold = True
    for row in tests:
        cells = table.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = val

    doc.add_paragraph()
    add_heading(doc, "3.1. Пример кода теста", level=2)
    add_para(doc,
        "Ниже приведён пример теста поиска товара. Тест открывает главную "
        "страницу, вводит запрос «MacBook» и проверяет, что результаты найдены.")
    example = (
        "@pytest.mark.search\n"
        "def test_search_existing_product(driver, base_url):\n"
        "    main = MainPage(driver, base_url)\n"
        "    main.open_home()\n"
        "    main.search(\"MacBook\")\n"
        "    results = SearchPage(driver, base_url)\n"
        "    assert results.products_count() > 0\n"
    )
    code_p = doc.add_paragraph(example)
    code_p.runs[0].font.name = "Consolas"
    code_p.runs[0].font.size = Pt(11)
    add_screenshot_placeholder(doc, "Рисунок 5 — Код автотестов в редакторе")
    doc.add_page_break()

    # --------------------------- 4. ЗАПУСК ------------------------------------
    add_heading(doc, "4. Запуск тестов и результаты", level=1)
    add_para(doc, "Тесты запускаются командой pytest из корневого каталога проекта:")
    code = doc.add_paragraph("pytest -v")
    code.runs[0].font.name = "Consolas"
    add_para(doc,
        "В процессе выполнения Selenium автоматически открывает браузер, "
        "выполняет описанные действия и проверки. По завершении pytest выводит "
        "сводку: количество пройденных (passed) и упавших (failed) тестов, а "
        "также формирует HTML-отчёт report.html.")
    add_screenshot_placeholder(doc, "Рисунок 6 — Результат запуска pytest в терминале")
    add_screenshot_placeholder(doc, "Рисунок 7 — HTML-отчёт о прохождении тестов")
    doc.add_page_break()

    # ------------------------------ ЗАКЛЮЧЕНИЕ --------------------------------
    add_heading(doc, "Заключение", level=1)
    add_para(doc,
        "В ходе выполнения итоговой работы был развёрнут локальный интернет-"
        "магазин OpenCart с помощью Docker Compose, изучены основы работы с "
        "библиотекой Selenium и разработаны 13 автоматизированных тестов, что "
        "превышает требуемый минимум в 10 тестов.")
    add_para(doc,
        "Тесты покрывают ключевую функциональность магазина: доступность "
        "основных страниц, поиск товаров, регистрацию и авторизацию "
        "пользователя, работу с корзиной и проверку элементов интерфейса. "
        "Проект организован по паттерну Page Object с применением явных "
        "ожиданий, что делает тесты устойчивыми и удобными в поддержке.")
    add_para(doc,
        "Таким образом, все поставленные задачи выполнены, цель работы "
        "достигнута. Полученные навыки автоматизации тестирования с помощью "
        "Selenium и pytest применимы для тестирования реальных веб-приложений.")
    doc.add_paragraph()
    add_para(doc,
        "Исходный код проекта размещён в репозитории GitHub "
        "(ссылка указывается на титульном листе/в README).", italic=True)

    out = "Отчет_итоговая_работа.docx"
    doc.save(out)
    print(f"Готово: {out}")


if __name__ == "__main__":
    build()
