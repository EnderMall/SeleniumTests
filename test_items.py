import time
from selenium.webdriver.common.by import By


def test_guest_should_see_add_to_basket_button(browser):
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    browser.get(link)

    # Необходимая пауза по условию задания для визуальной проверки рецензентом
    time.sleep(30)

    # Находим кнопку добавления в корзину по уникальному селектору кнопки формы
    # (для этой страницы класс .btn-add-to-basket уникален и принадлежит именно ей)
    buttons = browser.find_elements(By.CSS_SELECTOR, ".btn-add-to-basket")

    # Проверяем, что кнопка присутствует на странице (список не пустой)
    assert len(buttons) > 0, "Add to basket button not found on the page!"
