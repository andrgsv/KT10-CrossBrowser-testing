import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Выбор браузера для запуска тестов: chrome, firefox, edge"
    )


@pytest.fixture
def driver(request):
    browser_name = request.config.getoption("--browser").lower()

    if browser_name == "firefox":
        driver = webdriver.Firefox()
    elif browser_name == "edge":
        driver = webdriver.Edge()
    elif browser_name == "chrome":
        driver = webdriver.Chrome()
    else:
        raise ValueError(
            "Неподдерживаемый браузер. Используйте: chrome, firefox или edge"
        )

    driver.maximize_window()
    yield driver
    driver.quit()
