import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# 1. Вычисляем текст ссылки
link_text = str(math.ceil(math.pow(math.pi, math.e) * 10000))

url = "http://suninjuly.github.io/find_link_text"

try:
    browser = webdriver.Chrome()
    browser.get(url)

    # 2. Ищем ссылку по вычисленному тексту и кликаем
    link = browser.find_element(By.LINK_TEXT, link_text)
    link.click()

    # 3. Заполняем форму (используем стандартные селекторы для этого курса)
    input1 = browser.find_element(By.TAG_NAME, "input")
    input1.send_keys("Ivan")
    input2 = browser.find_element(By.NAME, "last_name")
    input2.send_keys("Petrov")
    input3 = browser.find_element(By.CLASS_NAME, "city")
    input3.send_keys("Smolensk")
    input4 = browser.find_element(By.ID, "country")
    input4.send_keys("Russia")

    # 4. Нажимаем кнопку Submit
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

    # Успеваем скопировать код перед закрытием
    time.sleep(15)

finally:
    # Закрываем браузер после всех манипуляций
    browser.quit()