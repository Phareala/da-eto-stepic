import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoAlertPresentException

class ProductPage:
    def __init__(self, browser, url):
        self.browser = browser
        self.url = url
        self.browser.implicitly_wait(5)

    def open(self):
        self.browser.get(self.url)

    def add_to_basket(self):
        self.browser.find_element(By.CSS_SELECTOR, ".btn-add-to-basket").click()

    def solve_quiz_and_get_code(self):
        alert = self.browser.switch_to.alert
        x = alert.text.split(" ")[2]
        answer = str(math.log(abs((12 * math.sin(float(x))))))
        alert.send_keys(answer)
        alert.accept()
        try:
            alert = self.browser.switch_to.alert
            print(f"ОТВЕТ ДЛЯ STEPIK: {alert.text}")
            alert.accept()
        except NoAlertPresentException:
            pass

    def should_be_success_messages(self):
        # 1. Сначала считываем название и цену прямо со страницы товара
        product_name = self.browser.find_element(By.CSS_SELECTOR, ".product_main h1").text
        product_price = self.browser.find_element(By.CSS_SELECTOR, ".product_main .price_color").text

        # 2. Считываем название и цену из появившихся уведомлений
        message_name = self.browser.find_element(By.CSS_SELECTOR, ".alert-success:nth-child(1) strong").text
        message_price = self.browser.find_element(By.CSS_SELECTOR, ".alert-info strong").text

        # 3. Сравниваем их между собой
        assert product_name == message_name, f"Имя товара '{product_name}' не совпало с '{message_name}'"
        assert product_price == message_price, f"Цена '{product_price}' не совпала с '{message_price}'"

if __name__ == "__main__":
    # Новая ссылка из задания
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=newYear2019"
    browser = webdriver.Chrome()
    try:
        page = ProductPage(browser, link)
        page.open()
        page.add_to_basket()
        page.solve_quiz_and_get_code()
        page.should_be_success_messages()
    finally:
        time.sleep(2)
        browser.quit()