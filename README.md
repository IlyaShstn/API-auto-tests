# HH API Auto Tests

![API Tests](https://github.com/IlyaShstn/API-auto-tests/actions/workflows/ci.yml/badge.svg)
[![Allure Report](https://img.shields.io/badge/Allure-Report-yellow)](https://ilyashstn.github.io/API-auto-tests/)
![Python](https://img.shields.io/badge/Python-3.12%2B-blue)
![pytest](https://img.shields.io/badge/pytest-8.3%2B-green) 

Автоматизированные API-тесты для публичного API [`api.hh.ru`](https://api.hh.ru) на базе **Python**, **pytest**, **httpx** и **Pydantic**.

Проект покрывает 25 тест-кейсов из Postman-коллекции и интегрирован с **GitHub Actions** — прогон тестов выполняется автоматически при каждом `push`/`pull_request` в `main`, вручную (`workflow_dispatch`) и по расписанию (каждый понедельник в 09:00 UTC). Живой отчёт с историей прогонов публикуется на **GitHub Pages**.

---

## Польза для бизнеса

Автоматизация проверок публичного API `api.hh.ru` решает практические задачи на уровне продукта и разработки:

* **Раннее обнаружение поломок контрактов (Contract Testing):** благодаря строгой валидации схем через `Pydantic` любые незапланированные изменения полей, типов данных или форматов ответа отловятся автоматически до того, как это сломает клиентские приложения (веб/мобилку) или интеграции партнёров.
* **Снижение стоимости регресса:** все 25 ключевых проверок (справочники, подсказки, локализация, негативные сценарии, защита методов и базовый security) выполняются за секунды вместо ручного прокликивания в Postman.
* **Прозрачность качества для всей команды:** живой Allure-отчёт на GitHub Pages с историей прогонов позволяет продакт-менеджеру, тимлиду и разработчикам в любой момент открыть ссылку и увидеть реальное состояние API, статистику падений и тренды без необходимости разворачивать проект локально.
* **Мониторинг стабильности по расписанию:** еженедельный автоматический прогон (каждый понедельник в 09:00 UTC) работает как лёгкий health-check внешнего API и помогает вовремя замечать деградации или изменения правил доступа (например, `403`/`404`).

---

## Стек технологий

* **Python 3.12+**
* **pytest** — запуск тестов, фикстуры и маркировка
* **httpx** — HTTP-клиент (`follow_redirects=False`)
* **Pydantic v2** — строгая валидация JSON-схем ответов
* **Allure** — генерация отчётов и история прогонов
* **python-dotenv** — конфигурация через переменные окружения
* **GitHub Actions & GitHub Pages** — CI/CD и публикация отчётов

---

## Покрытие тестами (25 тест-кейсов)

| Модуль | Маркер | Описание |
| :--- | :--- | :--- |
| `tests/test_dictionaries.py` | `dictionaries` | Получение справочников: словари, регионы, отрасли, профроли, языки, метро Москвы |
| `tests/test_localization.py` | `localization` | Проверка локализации ответов (`locale=EN`, `locale=RU`, невалидная локаль) |
| `tests/test_methods.py` | `methods` | Проверка HTTP-методов и защиты эндпоинтов (`POST`, `DELETE`, `HEAD`) |
| `tests/test_negative.py` | `negative` | Негативные кейсы: пустые/отсутствующие параметры, `404` для метро, `403` для закрытых эндпоинтов (`vacancies`, `employers`) |
| `tests/test_security.py` | `security` | Граничные и security-проверки: XSS, SQLi, длинные строки с emoji |
| `tests/test_suggests.py` | `suggests` | Подсказки по навыкам (латиница, короткий префикс), должностям (кириллица), регионам и компаниям |

---

## Структура проекта

```text
HH-auto-tests/
├── .github/workflows/ci.yml   # GitHub Actions CI/CD + деплой Allure на Pages
├── clients/
│   └── hh_client.py           # Обёртка над httpx.Client для api.hh.ru
├── data/                      # Тестовые данные и ожидаемые значения
├── models/                    # Pydantic-модели для валидации ответов
├── tests/                     # 25 автотестов, разбитых по 6 группам
├── config.py                  # Настройки (BASE_URL, TIMEOUT, USER_AGENT)
├── pytest.ini                 # Конфигурация pytest и список маркеров
└── requirements.txt           # Зависимости проекта
```

---

## Как пользоваться проектом

### 1. Просмотр актуального отчёта (без установки)
Просто откройте [Allure Report на GitHub Pages](https://ilyashstn.github.io/HH-auto-tests/).  
Отчёт обновляется автоматически после каждого `push`/`pull_request` в `main`, по расписанию (раз в неделю) или после ручного запуска:
* Вкладка **Actions** на GitHub → workflow **API Tests & Allure Report** → кнопка **Run workflow**.

### 2. Локальный запуск тестов
1. Клонируйте репозиторий и перейдите в папку проекта:
   ```bash
   git clone https://github.com/IlyaShstn/HH-auto-tests.git
   cd HH-auto-tests
   ```
2. Создайте и активируйте виртуальное окружение:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # macOS / Linux
   # .venv\Scripts\activate   # Windows
   ```
3. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```
4. Запустите все тесты:
   ```bash
   pytest -v
   ```
5. Запуск конкретной группы по маркеру (например, только негативные тесты или подсказки):
   ```bash
   pytest -m negative -v
   pytest -m suggests -v
   ```
6. Генерация и просмотр Allure-отчёта локально:
   ```bash
   pytest --alluredir=allure-results
   allure serve allure-results
   ```

---

## Использование Postman-коллекции для ручной проверки упавших тестов

Проект построен как единая связка **автотесты ↔ Postman-коллекция** (одни и те же 25 тест-кейсов, разбитых на 6 логических групп: `dictionaries`, `localization`, `methods`, `negative`, `security`, `suggests`).

**Сценарий разбора падения:**
1. В **Allure Report** (или в логах GitHub Actions) откройте упавший тест — например, `test_tc_neg_03_metro_not_found`.
2. Посмотрите детали ошибки: ожидаемый/фактический статус-код, URL, тело ответа или конкретное поле, не прошедшее валидацию `Pydantic`.
3. Импортируйте Postman-коллекцию проекта (если она лежит в репозитории — файл `*.postman_collection.json`) в Postman.
4. Найдите одноимённый запрос по ID тест-кейса (например, `TC-NEG-03`) и выполните его вручную (**Send**).
5. Удобно отредактировать заголовки (`User-Agent`, `Accept-Language`), query-параметры или сравнить «сырой» JSON-ответ, чтобы быстро определить, является ли падение:
   * временным сбоем / rate-limit со стороны `api.hh.ru`,
   * реальным багом / изменением контракта API,
   * устаревшей тестовой моделью или ожиданием в самих тестах.

---

## Технические особенности проекта

* **Разделение слоёв (API Client Pattern):** HTTP-запросы инкапсулированы в `clients/hh_client.py` (обёртка над `httpx.Client`), тестовые данные вынесены в `data/`, схемы валидации — в `models/`, а сами проверки — в `tests/`.
* **Контроль редиректов (`follow_redirects=False`):** HTTP-клиент явно не следует за редиректами, чтобы тесты ловили точные коды ответа сервера (например, `3xx` или `403`/`405`) вместо скрытых переходов.
* **Строгая валидация контрактов через Pydantic v2:** каждый позитивный ответ проверяется не только по HTTP-коду, но и по структуре, обязательности и типам полей.
* **Безопасная конфигурация:** базовый URL, таймаут и `User-Agent` вынесены в `config.py` с поддержкой переменных окружения через `python-dotenv` и безопасными значениями по умолчанию для CI.
* **Неблокирующий CI для отчётности:** шаг `pytest` в `.github/workflows/ci.yml` настроен с `continue-on-error: true`, чтобы даже при падении отдельных тестов Allure-отчёт всегда собирался и публиковался на GitHub Pages с сохранением истории прошлых прогонов.
* **Лёгкий CI без лишних Docker-сборок:** генерация Allure-отчёта выполняется напрямую через `allure-commandline` (npm) и `actions/setup-java@v4`, что исключает нестабильные сборки сторонних Docker-экшенов.

---

## CI/CD и отчётность

* **Актуальный Allure Report:** [https://ilyashstn.github.io/API-auto-tests/](https://ilyashstn.github.io/API-auto-tests/)
* **Workflow:** [`.github/workflows/ci.yml`](.github/workflows/ci.yml)
