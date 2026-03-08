from selenium import webdriver


def get_driver():
    driver = webdriver.Chrome() # type: ignore
    driver.maximize_window()
    return driver