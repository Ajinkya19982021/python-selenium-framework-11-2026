from selenium.webdriver.common.by import By

class SwagLabYourCart:
    __getProductName = "//div[@class='inventory_item_name']"
    __checkoutButton = "//button[@id='checkout']"


    def __init__(self,driver):
        self.driver = driver

    def verifyProductInCart(self):
        actProductName = self.driver.find_element(By.XPATH, self.__getProductName).text
        return actProductName
    def clickOnCheckOut(self):
        self.driver.find_element(By.XPATH, self.__checkoutButton).click()



