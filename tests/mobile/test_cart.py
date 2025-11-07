from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_add_to_cart(driver):
    driver.get("https://m.apteka.ru")
    
    # Поиск
    search = driver.find_element(By.NAME, "search")
    search.send_keys("Парацетамол")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    # Добавление в корзину
    driver.find_element(By.XPATH, "//button[contains(text(), 'В корзину')]").click()
    
    # Проверка
    cart = driver.find_element(By.CLASS_NAME, "cart-count").text
    assert cart == "1", f"Ожидался 1 товар, получено {cart}"
    
    print("Тест: добавление в корзину — пройден")
