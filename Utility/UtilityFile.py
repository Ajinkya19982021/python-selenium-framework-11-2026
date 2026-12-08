import logging
from datetime import datetime
from configparser import RawConfigParser
import openpyxl

class CommonFunction:

    @staticmethod
    def captureSS(driver, test_name):
        currentTime = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        screenshot_path = f".\\ScreenShots\\{test_name}_{currentTime}.png"

        driver.save_screenshot(screenshot_path)

    @staticmethod
    def getAppData(key):
        config = RawConfigParser()
        config.read(".\\ConfigurationFile\\config.ini")
        value = config.get("App_Credentials", key)      #-->("Group Name", key)
        return value

    @staticmethod
    def loggen():
        # Generate filename with current date & time -> convert to string
        current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        log_filename = f".\\Logs\\SwagLabLogs{current_time}.log"

        logging.basicConfig(filename=log_filename,
                            format='%(asctime)s: %(levelname)s: %(message)s',
                            datefmt="%Y-%m-%d %H:%M:%S",
                            force=True)

        logger = logging.getLogger()
        logger.setLevel(logging.INFO)
        return logger

    @staticmethod
    def getDataFromExcel(rowIndex, colIndex):
        workbook = openpyxl.load_workbook(".\TestData\SwabLabTestData.xlsx")
        sheet = workbook['Sheet1']
        cellValue = sheet.cell_value(rowIndex, colIndex)
        return cellValue










