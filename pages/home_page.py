from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    password_input = (By.ID, "password")
    enter_button = (By.CSS_SELECTOR, "button[type='submit']")
    search_icon = (By.CSS_SELECTOR, "summary.header__icon--search")
    search_box = (By.ID, "Search-In-Modal")
    search_button = (By.CLASS_NAME, "search__button")
    product_card = (By.CSS_SELECTOR, "a[id^='CardLink--']")
    card_wrapper = (By.CSS_SELECTOR, ".card-wrapper")

    def open_store(self):
        self.driver.get("https://adnabu-store-assignment1.myshopify.com")

    def login_store(self, password):
        self.wait.until(EC.presence_of_element_located(self.password_input)).send_keys(password)
        self.driver.find_element(*self.enter_button).click()

    def search_product(self, product):
        self.wait.until(EC.element_to_be_clickable(self.search_icon)).click()
        self.wait.until(EC.visibility_of_element_located(self.search_box)).send_keys(product)
        self.driver.find_element(*self.search_button).click()

    def click_on_product(self):
        self.wait.until(EC.presence_of_element_located(self.card_wrapper))
        first_product = self.wait.until(EC.presence_of_element_located(self.product_card))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", first_product)
        first_product.click()

        