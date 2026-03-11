from selenium import webdriver
from selenium.webdriver.common.by import By
import time

try:
    browser = webdriver.Chrome()
    browser.get("http://suninjuly.github.io/huge_form.html")

    # Ищем все элементы с тегом input. Метод вернет список объектов.
    elements = browser.find_elements(By.TAG_NAME, "input")

    # В цикле проходим по каждому полю и вводим короткий текст
    for element in elements:
        element.send_keys("asd")

    # Находим кнопку Submit и нажимаем на неё
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

finally:
    # Оставляем браузер открытым на 30 секунд, чтобы успеть скопировать число из алерта
    time.sleep(30)
    # Закрываем сессию
    browser.quit()

# Оставляем пустую строку в конце, как того требует стандарт PEP 8