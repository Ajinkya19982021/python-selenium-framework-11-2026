from selenium.webdriver.common.by import By


class SwagLabLoginPage:
    __UN = "//input[@id='user-name']"
    __PWD = "//input[@id='password']"
    __LoginBtn = "//input[@value='Login']"
    __errorMsg = "//h3[@data-test='error']"
    __withoutPWDErrorMsg = "//h3[@data-test='error']"

    def __init__(self, driver):
        self.driver = driver

    def enterUsername(self, UNValue):
        self.driver.find_element(By.XPATH, self.__UN).send_keys(UNValue)

    def enterPwd(self, PWDValue):
        self.driver.find_element(By.XPATH, self.__PWD).send_keys(PWDValue)

    def clickLoginbtn(self):
        self.driver.find_element(By.XPATH, self.__LoginBtn).click()

    def getLoginFailedErrorMsg(self):
        actErrorMsg = self.driver.find_element(By.XPATH, self.__errorMsg).text
        return actErrorMsg

    def getLoginFailedWithoutPWD(self):
        actErrorMsg = self.driver.find_element(By.XPATH, self.__withoutPWDErrorMsg).text
        return actErrorMsg


