from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import math
import time


# Функция для расчета формулы
def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))


try:
    browser = webdriver.Chrome()
    browser.get("http://suninjuly.github.io/explicit_wait2.html")

    # 1. Ждем, пока цена (id="price") не станет равной $100
    # Проверяем в течение 12 секунд
    WebDriverWait(browser, 12).until(
        EC.text_to_be_present_in_element((By.ID, "price"), "$100")
    )

    # 2. Как только цена стала $100, жмем кнопку Book
    button = browser.find_element(By.ID, "book")
    button.click()

    # 3. Решаем математическую задачу
    # Скроллим вниз, если нужно, и находим значение x
    x_element = browser.find_element(By.ID, "input_value")
    x = x_element.text
    y = calc(x)

    # 4. Вводим ответ в поле
    input_field = browser.find_element(By.ID, "answer")
    input_field.send_keys(y)

    # 5. Нажимаем кнопку Solve (отправить)
    solve_button = browser.find_element(By.ID, "solve")
    solve_button.click()

finally:
    # Ждем, чтобы успеть увидеть и скопировать код
    time.sleep(10)
    browser.quit()