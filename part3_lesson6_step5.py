from selenium import webdriver
from selenium.webdriver.common.by import By
import time 
import math
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def answer():
    return str(math.log(int(time.time())))

def authorize(browser, link):
    browser.get(link)
    
    # Авторизация
    login_button = WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[normalize-space()='Войти']")
        )
    )
    login_button.click()

    main_login = browser.find_element(By.ID, "id_login_email")
    main_login.send_keys("МОЙ_ЛОГИН_НИКОМУ_НЕ_ДАМ")

    password = browser.find_element(By.ID, "id_login_password")
    password.send_keys("СОВЕРШЕННО_СЕКРЕТНО")
    
    enter_button = browser.find_element(By.CSS_SELECTOR, "#login_form > button")
    enter_button.click()

    # Ждем пока поп-ап уйдет
    WebDriverWait(browser, 10).until(EC.invisibility_of_element_located((By.ID, "login_form")))

links = ["https://stepik.org/lesson/236895/step/1",
"https://stepik.org/lesson/236896/step/1",
"https://stepik.org/lesson/236897/step/1",
"https://stepik.org/lesson/236898/step/1",
"https://stepik.org/lesson/236899/step/1",
"https://stepik.org/lesson/236903/step/1",
"https://stepik.org/lesson/236904/step/1",
"https://stepik.org/lesson/236905/step/1"]

@pytest.fixture(scope="session")
def browser():
    browser = webdriver.Chrome()
    browser.maximize_window()
    authorize(browser, links[0])
    yield browser
    browser.quit()

@pytest.mark.parametrize('link', links)
def test_aliens(browser, link):
    browser.get(link)
    # Задание может быть уже пройдено - поэтому ищем кнопку "Решить снова", на случай, если это так
    try:
        again = WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Решить снова')]"))
            )
        again.click()
    except:
        pass

    # теперь ждём активное поле (НЕ disabled)
    answer_field = WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "textarea.string-quiz__textarea:not([disabled])"))
    )
    answer_field.clear()
    answer_field.send_keys(answer())
    
    submit = WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "button.submit-submission")
        )
    )
    submit.click()

    message = WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".smart-hints__hint"))
    )
    assert message.text == "Correct!", f"Сообщение '{message.text}' отлично от 'Correct!'"
