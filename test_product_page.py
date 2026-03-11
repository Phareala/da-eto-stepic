import pytest
import math
from selenium import webdriver
from selenium.webdriver.common.by import By


def solve_quiz_and_get_code(browser):
    alert = browser.switch_to.alert
    x = alert.text.split(" ")[2]
    answer = str(math.log(abs((12 * math.sin(float(x))))))
    alert.send_keys(answer)
    alert.accept()
    try:
        alert = browser.switch_to.alert
        alert.accept()
    except:
        pass


@pytest.mark.parametrize('promo_offer', [f"offer{i}" for i in range(10)])
def test_guest_can_add_product_to_basket(promo_offer):  # Убрали browser из аргументов
    link = f"http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo={promo_offer}"

    # Создаем браузер прямо здесь
    browser = webdriver.Chrome()
    browser.implicitly_wait(5)

    try:
        browser.get(link)
        browser.find_element(By.CSS_SELECTOR, ".btn-add-to-basket").click()

        solve_quiz_and_get_code(browser)

        product_name = browser.find_element(By.CSS_SELECTOR, ".product_main h1").text
        message_name = browser.find_element(By.CSS_SELECTOR, ".alert-success:nth-child(1) strong").text

        assert product_name == message_name, f"БОГ НАЙДЕН НА: {link}"
    finally:
        browser.quit()