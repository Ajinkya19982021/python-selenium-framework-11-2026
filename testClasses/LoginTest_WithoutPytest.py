import time

from selenium import webdriver

from pageClasses.Home import SwagLabHomePage
from pageClasses.Login import SwagLabLoginPage

driver = webdriver.Edge()
driver.maximize_window()
driver.implicitly_wait(5)
driver.get("https://www.saucedemo.com/")
time.sleep(2)

loginObj= SwagLabLoginPage(driver)
loginObj.enterUsername("standard_user")
time.sleep(2)
loginObj.enterPwd("secret_sauce")
time.sleep(2)
loginObj.clickLoginbtn()
time.sleep(1)

homeObj= SwagLabHomePage(driver)
actLogoText = homeObj.getLogoText()
expLogoText = "Swag Labs"

if actLogoText==expLogoText:
    print("Login Test case is passed")

else:
    print("Login test case is failed")


