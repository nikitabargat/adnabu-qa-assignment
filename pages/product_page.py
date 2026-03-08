from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProductPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    add_to_cart_button = (By.NAME, "add")
    cart_count = (By.CSS_SELECTOR, ".cart-count-bubble")

    def add_product_to_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.add_to_cart_button)).click()

    def verify_product_added(self):
        self.wait.until(EC.text_to_be_present_in_element(self.cart_count, "1"))