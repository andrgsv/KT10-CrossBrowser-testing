from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_homepage_opened(driver):
    """
    Проверка открытия главной страницы Wikipedia.
    Тест должен проходить одинаково в Chrome, Firefox и Edge.
    """
    driver.get("https://www.wikipedia.org/")

    assert "Wikipedia" in driver.title


def test_main_search_input_visible(driver):
    """
    Проверка отображения основного поля поиска.
    Это ключевой элемент интерфейса главной страницы.
    """
    driver.get("https://www.wikipedia.org/")

    search_input = driver.find_element(By.ID, "searchInput")

    assert search_input.is_displayed()
    assert search_input.is_enabled()


def test_search_functionality(driver):
    """
    Проверка основного функционала поиска.
    Пользователь вводит запрос, отправляет форму и попадает на страницу результата.
    """
    driver.get("https://www.wikipedia.org/")

    search_input = driver.find_element(By.ID, "searchInput")
    search_input.send_keys("Selenium WebDriver")
    search_input.submit()

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "firstHeading"))
    )

    assert "Selenium" in driver.page_source


def test_language_blocks_visible(driver):
    """
    Проверка отображения языковых блоков на главной странице.
    На разных браузерах они не должны пропадать или ломать верстку.
    """
    driver.get("https://www.wikipedia.org/")

    language_blocks = driver.find_elements(By.CSS_SELECTOR, ".central-featured-lang")

    assert len(language_blocks) >= 6


def test_responsive_mobile_view(driver):
    """
    Проверка адаптивности интерфейса в мобильном разрешении.
    Тест имитирует экран смартфона через изменение размера окна браузера.
    """
    driver.get("https://www.wikipedia.org/")

    driver.set_window_size(375, 812)

    search_input = driver.find_element(By.ID, "searchInput")

    assert search_input.is_displayed()
    assert search_input.is_enabled()
