import time
from pageClasses.Login import SwagLabLoginPage
from pageClasses.Home import SwagLabHomePage
from Utility.UtilityFile import CommonFunction

class Test_SwabLogin:
    def test_TC01_LoginWithValidData(self, Setup, request):
        driver = Setup
        login = SwagLabLoginPage(driver)
        login.enterUsername(CommonFunction.getAppData("UserName"))
        time.sleep(2)
        login.enterPwd(CommonFunction.getAppData("Password"))
        time.sleep(1)
        login.clickLoginbtn()

        logoObj = SwagLabHomePage(driver)
        actLogo = logoObj.getLogoText()
        expLogo = "Swag Labs"

        if actLogo==expLogo:
            print("TC01 is passed")
            assert True
        else:
            print("TC01 is failed")
            CommonFunction.captureSS(driver, request.node.name)
            assert False
        driver.quit()

    def test_TC02_LoginWithInValidData(self, Setup, request):

        driver = Setup
        login = SwagLabLoginPage(driver)
        login.enterUsername(CommonFunction.getAppData("InvalidUsername"))
        time.sleep(2)
        login.enterPwd(CommonFunction.getAppData("InvalidPassword"))
        time.sleep(1)
        login.clickLoginbtn()

        actError=login.getLoginFailedErrorMsg()
        expError = "Epic sadface: Username and password do not match any user in this service"

        if actError == expError:
            print("TC02 is passed")
            assert True
        else:
            print("TC02 is failed")
            CommonFunction.captureSS(driver, request.node.name)
            assert False
        driver.quit()

    def test_TC03_LoginWithValidData(self, Setup, request):
        driver = Setup
        login = SwagLabLoginPage(driver)
        login.enterUsername(CommonFunction.getAppData("UserName1"))
        time.sleep(2)
        login.enterPwd(CommonFunction.getAppData("Password1"))
        time.sleep(1)
        login.clickLoginbtn()

        logoObj = SwagLabHomePage(driver)
        actLogo = logoObj.getLogoText()
        expLogo = "Swag Labs"

        if actLogo==expLogo:
            print("TC03 is passed")
            assert True
        else:
            print("TC03 is failed")
            CommonFunction.captureSS(driver, request.node.name)
            assert False
        driver.quit()
