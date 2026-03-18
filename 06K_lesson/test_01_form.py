import pytest
from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.common.by import By


@pytest.fixture
def driver():
    driver = webdriver.Edge(service=EdgeService())
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


def test_form_submission():
    driver = webdriver.Edge(service=EdgeService())
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/data-types.html"
        )

    fields_name = {
        'first-name': 'Иван',
        'last-name': 'Петров',
        'address': 'Ленина, 55-3',
        'e-mail': 'test@skypro.com',
        'phone': '+7985899998787',
        'city': 'Москва',
        'country': 'Россия',
        'job-position': 'QA',
        'company': 'SkyPro',
        'zip-code': ''
    }

    for name_attr, value in fields_name.items():
        elem = driver.find_element(By.NAME, name_attr)
        elem.clear()
        elem.send_keys(value)
    button = driver.find_element(By.CSS_SELECTOR, '[type=submit]')
    button.click()
    expected_green_rgba = 'rgb(186, 219, 204)'
    expected_red_rgba = 'rgb(245, 194, 199)'

    for field_id in fields_name.keys():
        elem = driver.find_element(By.ID, field_id)
        border_color = elem.value_of_css_property('border-color')
        print(f"Поле с id='{field_id}': цвет рамки {border_color}")

        if field_id == 'zip-code':
            assert border_color == expected_red_rgba, (
                f"Ожидался красный цвет для {field_id}, "
                f"нашли {border_color}"
            )
        else:
            assert border_color == expected_green_rgba, (
                f"Ожидался зелёный цвет для {field_id}, "
                f"нашли {border_color}"
            )
