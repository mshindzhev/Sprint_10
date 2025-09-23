from selenium.webdriver.common.by import By


class OrderTaxiPageLocators:

    TAB_ACTIVE = (By.XPATH,
                       ".//*[@class='mode active']")
    TAB_NO_ACTIVE_FAST = (By.XPATH,
                  ".//*[@class='mode'][text()='Быстрый']")
    TAB_NO_ACTIVE_OPTIMAL = (By.XPATH,
                          ".//*[@class='mode'][text()='Оптимальный']")
    TAB_NO_ACTIVE_MINE = (By.XPATH,
                             ".//*[@class='mode'][text()='Свой']")
    BUTTON_ORDER_TAXI = (By.XPATH,
                             ".//*[text()='Вызвать такси']")
    TEXT_PRICE_OF_TRIP = (By.XPATH,
                             ".//*[@class='results-text']//*[@class='text']")
    TEXT_DURATION_OF_TRIP = (By.XPATH,
                          ".//*[@class='results-text']//*[@class='duration']")
    TAB_MOVEMENT_TYPE_DRIVE = (By.XPATH,
                          ".//*[@src='/static/media/drive.fa5137d7.svg']")
    BUTTON_ORDER_DRIVE = (By.XPATH,
                         ".//*[text()='Забронировать']")