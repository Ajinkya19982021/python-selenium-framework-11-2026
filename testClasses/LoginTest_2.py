import time

from Utility.UtilityFile import CommonFunction
from pageClasses.Login import SwagLabLoginPage


class Test_SwabLogin:
    def test_TC01_LoginWithInvalidData(self, Setup):
        driver = Setup

        loginObj = SwagLabLoginPage(driver)
        loginObj.enterUsername("ABC")
        time.sleep(2)
        loginObj.enterPwd("XYZ")
        time.sleep(2)
        loginObj.clickLoginbtn()
        time.sleep(2)
        actError = loginObj.getLoginFailedErrorMsg()
        expError = "Epic sadface: Username and password do not match any user in this service"

        if actError==expError:
            print("TC01 is passed")
            assert True
        else:
            print("TC01 is failed")
            CommonFunction.captureSS(driver, "test_TC01_LoginWithInvalidData")
            assert False

        time.sleep(1)
        driver.quit()







