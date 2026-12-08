import pytest
from selenium import webdriver
from Utility.UtilityFile import CommonFunction

# @pytest.fixture
# def Setup():
#     driver = webdriver.Edge()
#     driver.maximize_window()
#     #driver.get("https://www.saucedemo.com/")
#     driver.get(CommonFunction.getAppData("URL"))
#     return driver

@pytest.fixture
def Setup(browser):
    if browser == "edge":
        driver = webdriver.Edge()
        driver.maximize_window()
        #driver.get("https://www.saucedemo.com/")
        driver.get(CommonFunction.getAppData("URL"))
        return driver
    elif browser == "chrome":
        driver = webdriver.Chrome()
        driver.maximize_window()
        driver.get(CommonFunction.getAppData("URL"))
        return driver
    elif browser=="firefox":
        driver = webdriver.Firefox()
        driver.maximize_window()
        driver.get(CommonFunction.getAppData("URL"))
        return driver
    else:
        raise ValueError (f"Unsupported Browser:{browser}")


#set default browser
def pytest_addoption(parser):
   parser.addoption("--browser", action="store", default="edge")


#get browser name from cmd line
@pytest.fixture()
def browser(request):
  return request.config.getoption("--browser")

@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    metadata['Project Name'] = 'SwagLab'
    metadata['Module Name'] = 'Login'
    metadata['Tester Name'] = 'Ajinkya'
    






