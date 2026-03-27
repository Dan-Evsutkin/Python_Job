# Проект автоматического тестирования с Allure

Проект содержит набор автоматических тестов для веб-приложений:
- **Калькулятор с задержкой** - проверка вычисления 7 + 8 = 15
- **Интернет-магазин Saucedemo** - проверка оформления заказа и итоговой суммы

## Структура проекта
project/
├── pages/ # Папка с Page Object классами
│ ├── CalculatorPage.py # Страница калькулятора
│ └── ShopPage.py # Страницы магазина (логин, главная, корзина)
├── tests/ # Папка с тестами
│ ├── test_07_lesson_calc.py # Тест калькулятора
│ └── test_07_lesson_shop.py # Тест магазина
├── requirements.txt # Зависимости проекта
├── allure-results/ # Папка с результатами Allure (создается после запуска)
├── allure-report/ # Папка с сгенерированным отчетом (создается после генерации)
└── README.md # Документация

## Запуск с дополнительными параметрами
- **Подробный вывод**
pytest tests/ -v --alluredir=allure-results

- **Вывод print-сообщений**
pytest tests/ -s --alluredir=allure-results

- **Запуск определенного теста по имени**
pytest tests/ -k "test_calculator" --alluredir=allure-results

- **Запуск с маркерами (если добавлены)**
pytest tests/ -m smoke --alluredir=allure-results

## Быстрый просмотр (рекомендуется)
allure serve allure-results

 ## Запуск тестов
 pytest --alluredir allure-result