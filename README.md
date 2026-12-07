# Финальный проект курса «Автоматизация тестирования с помощью Selenium и Python»

UI-тесты учебного интернет-магазина
[http://selenium1py.pythonanywhere.com](http://selenium1py.pythonanywhere.com),
написанные с использованием паттерна Page Object.

## Структура проекта

```
.
├── conftest.py           # фикстура браузера и параметр --language
├── pytest.ini            # регистрация маркировки need_review
├── requirements.txt      # зависимости проекта
├── pages/
│   ├── base_page.py      # общие методы работы с браузером
│   ├── basket_page.py    # страница корзины
│   ├── locators.py       # все локаторы
│   ├── login_page.py     # страница логина и регистрации
│   ├── main_page.py      # главная страница
│   └── product_page.py   # страница товара
├── test_main_page.py     # тесты главной страницы
└── test_product_page.py  # тесты страницы товара
```

## Установка

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Для запуска тестов нужен установленный Google Chrome.

## Запуск

Все тесты:

```bash
pytest -v --tb=line --language=en
```

Только тесты для взаимопроверки:

```bash
pytest -v --tb=line --language=en -m need_review
```

Дополнительно можно запустить тесты без открытия окон браузера:

```bash
pytest -v --tb=line --language=en -m need_review --headless
```

## Примечания

- Тест `test_guest_cant_see_success_message_after_adding_product_to_basket`
  помечен как `xfail`: сообщение об успехе появляется сразу после добавления товара.
- Тест `test_message_disappeared_after_adding_product_to_basket` помечен как
  `xfail`: сообщение об успехе не исчезает.
- Тест с промо `offer7` помечен как `xfail`: это известный баг магазина,
  в сообщении об успехе название товара отличается от названия на странице.
