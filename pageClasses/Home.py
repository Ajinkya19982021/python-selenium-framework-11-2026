
from selenium.webdriver.common.by import By

class SwagLabHomePage:
    __logoText = "//div[text()='Swag Labs']"
    __backPackProductName = "(//div[@class='inventory_item_name ')[1]"
    __allProducts = "//div[@class='inventory_item_name ']"
    __addToCart = "//button[@id='add-to-cart-sauce-labs-backpack']"
    __shoppingCart="//a[@data-test='shopping-cart-link']"
    __allProductPrice = "//div[@class='inventory_item_price']"


    def __init__(self, driver):
        self.driver = driver

    def getLogoText(self):
        actLogoText = self.driver.find_element(By.XPATH, self.__logoText).text
        return actLogoText
    def getbackPackProductName(self):
        actProductName = self.driver.find_element(By.XPATH, self.__backPackProductName)
        return actProductName
    def allProductSize(self):
        allProduct= self.driver.find_elements(By.XPATH,self.__allProducts)
        actSize = len(allProduct)
        return actSize
    def clickAddToCart(self):
        self.driver.find_element(By.XPATH, self.__addToCart).click()

    def clickShoppingCart(self):
        self.driver.find_element(By.XPATH, self.__shoppingCart).click()
    def allProductPrice(self):
        productPrices = self.driver.find_elements(By.XPATH, self.__allProductPrice)
        totalPrice = 0
        for eachProductPrice in productPrices:
            s = eachProductPrice.text
            s = s [1:]
            s = int(s)
            totalPrice=totalPrice+s
        return totalPrice








