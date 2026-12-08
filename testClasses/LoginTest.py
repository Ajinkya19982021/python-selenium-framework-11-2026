import time

from selenium import webdriver
from pageClasses.Home import SwagLabHomePage
from pageClasses.Login import SwagLabLoginPage

class Test_SwabLogin:

    def test_TC01_LoginTestWithValidData(self):
        driver = webdriver.Edge()
        driver.maximize_window()
        driver.implicitly_wait(2)
        driver.get("https://www.saucedemo.com/")

        loginObj = SwagLabLoginPage(driver)
        loginObj.enterUsername("problem_user")
        time.sleep(1)
        loginObj.enterPwd("secret_sauce")
        time.sleep(1)
        loginObj.clickLoginbtn()
        time.sleep(1)

        homeObj = SwagLabHomePage(driver)
        actLogo = homeObj.getLogoText()
        expLogo = "Swag Labs1"

        if actLogo == expLogo:
            print("TC01 is passed")
            assert True
        else:
            print("TC01 is Failed")
            assert False              #--> assert is used in Python to verify that a condition is True. If the condition is True, the program continues normally. If the condition is False, Python raises an AssertionError and the test fails immediately.



