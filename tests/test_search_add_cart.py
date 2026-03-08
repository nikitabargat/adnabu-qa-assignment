from utils.driver_factory import get_driver
from pages.home_page import HomePage
from pages.product_page import ProductPage

#click on search icon
#search product
#click on product
#add product to the cart
#validate if product is added to the cart successfully

def test_search_add_to_cart():
    driver = get_driver()

    home = HomePage(driver)
    product = ProductPage(driver)

    home.open_store()
    home.login_store("AdNabuQA")


    #search & click product
    home.search_product("Snowboard")
    home.click_on_product()

    #add product to the cart & validate if it is added successfully
    product.add_product_to_cart()
    product.verify_product_added()

    driver.quit()
