# Автотесты для интернет-магазина OpenCart (Selenium + pytest)

Итоговая работа по дисциплине **«Модульное тестирование веб-приложений»**.

Проект поднимает локально интернет-магазин **OpenCart 4.0.2** в Docker и
содержит **13 автотестов** на **Python + Selenium + pytest**, написанных по
паттерну **Page Object**.

---

## Состав проекта

```
.
├── docker-compose.yml      # поднимает OpenCart + MariaDB + phpMyAdmin
├── .env.example            # пример настройки портов
├── requirements.txt        # зависимости Python
├── pytest.ini              # конфигурация pytest и маркеры
├── conftest.py             # фикстуры: запуск/закрытие браузера, опции
├── pages/                  # Page Object — классы страниц
│   ├── base_page.py        #   базовый класс с явными ожиданиями
│   ├── main_page.py        #   главная страница
│   ├── search_page.py      #   результаты поиска
│   ├── product_page.py     #   карточка товара
│   ├── register_page.py    #   регистрация
│   └── login_page.py       #   авторизация
└── tests/                  # автотесты
    ├── test_smoke.py       #   доступность страниц (3)
    ├── test_search.py      #   поиск товаров (3)
    ├── test_account.py     #   регистрация и вход (4)
    └── test_ui_and_cart.py #   интерфейс и корзина (3)
```

---

## Шаг 1. Поднять сайт в Docker

> Требуется установленный **Docker Desktop** (Windows/macOS) или Docker Engine (Linux).

```bash
# скопировать настройки портов (по желанию)
cp .env.example .env

# поднять контейнеры в фоне
# флаг -p задаёт имя проекта (нужен, т.к. имя папки содержит кириллицу)
docker compose -p opencart up -d

# проверить, что контейнеры запущены
docker compose -p opencart ps
```

После старта (первый запуск занимает 1–2 минуты) магазин доступен по адресам:

| Сервис      | Адрес                          | Логин / пароль       |
|-------------|--------------------------------|----------------------|
| Магазин     | http://localhost:8080          | —                    |
| Админка     | http://localhost:8080/administration | user / bitnami |
| phpMyAdmin  | http://localhost:8081          | bn_opencart / bitnami |

Остановить и удалить контейнеры:

```bash
docker compose -p opencart down
```

### Если образ OpenCart не скачивается (`... not found`)

Кастомный образ курса периодически меняет теги. Узнать актуальные теги:

```powershell
$t = (Invoke-RestMethod "https://auth.docker.io/token?service=registry.docker.io&scope=repository:agridyaev/opencart:pull").token
(Invoke-RestMethod "https://registry-1.docker.io/v2/agridyaev/opencart/tags/list" -Headers @{Authorization="Bearer $t"}).tags
```

Затем впишите рабочий тег в `.env`:

```
OPENCART_IMAGE=agridyaev/opencart:НУЖНЫЙ_ТЕГ
```

и снова выполните `docker compose -p opencart up -d`.

---

## Шаг 2. Установить зависимости и запустить тесты

> Требуется **Python 3.10+** и установленный браузер **Google Chrome**.
> Драйвер скачивать вручную не нужно — Selenium 4 сам управляет им через Selenium Manager.

```bash
# создать и активировать виртуальное окружение (рекомендуется)
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate    # macOS / Linux

# установить зависимости
pip install -r requirements.txt

# запустить все тесты
pytest
```

### Полезные варианты запуска

```bash
# запуск без открытия окна браузера (headless)
pytest --headless

# запустить только определённую группу (маркер)
pytest -m smoke
pytest -m search
pytest -m account
pytest -m cart

# задать другой адрес магазина
pytest --base-url=http://localhost:8080

# HTML-отчёт (создаётся автоматически в report.html)
pytest --html=report.html --self-contained-html
```

### Отчёт Allure (опционально)

```bash
pip install allure-pytest
pytest --alluredir=allure-results
allure serve allure-results
```

---

## Список автотестов (13 шт.)

| #  | Тест | Что проверяет | Маркер |
|----|------|----------------|--------|
| 1  | `test_home_page_loads` | главная открывается, есть логотип | smoke |
| 2  | `test_search_box_is_present` | есть поле и кнопка поиска | smoke |
| 3  | `test_contact_page_loads` | открывается страница «Contact Us» | smoke |
| 4  | `test_search_existing_product` | поиск «MacBook» возвращает товары | search |
| 5  | `test_search_nonexistent_product` | по мусорному запросу — «нет товаров» | search |
| 6  | `test_open_product_card` | из выдачи открывается карточка товара | search |
| 7  | `test_register_page_opens` | форма регистрации содержит нужные поля | account |
| 8  | `test_register_new_user` | регистрация нового пользователя успешна | account |
| 9  | `test_register_requires_agreement` | пустая форма даёт ошибку валидации | account |
| 10 | `test_login_with_invalid_credentials` | неверный вход показывает ошибку | account |
| 11 | `test_featured_products_displayed` | на главной отображаются товары | ui |
| 12 | `test_account_menu_has_register_and_login` | в меню есть Register и Login | ui |
| 13 | `test_add_product_to_cart` | товар добавляется в корзину | cart |

---

## Использованные технологии

- **OpenCart 4.0.2** — тестируемое веб-приложение (Docker-образ `agridyaev/opencart:4.0.2-3-debian-12-r33`)
- **Docker Compose** — поднятие магазина, БД (MariaDB) и phpMyAdmin
- **Python 3.13** + **Selenium 4** — управление браузером
- **pytest** — фреймворк запуска тестов, маркеры, фикстуры
- **Page Object Pattern** — разделение логики страниц и тестов
- **Явные ожидания** (`WebDriverWait` / `expected_conditions`) — устойчивость к задержкам загрузки

---

## Примечания

- Тесты используют **явные ожидания**, поэтому стабильны при медленной загрузке страниц.
- Тест регистрации генерирует **уникальный e-mail** по времени, чтобы не падать на повторном запуске.
- Локаторы написаны под стандартную тему OpenCart 4. При другой версии темы
  возможна незначительная правка селекторов в каталоге `pages/`.
