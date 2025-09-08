import time
from locators.login_locators import *

from selenium.webdriver.support.ui import Select
from locators.login_locators import *
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    def click_on_login_btn(self):
	  # Debugging
        print("DEBUG: Current URL ->", self.driver.current_url)   # ✅ Check where we are
        self.driver.save_screenshot("before_click.png")   

        wait=WebDriverWait(self.driver,15)
        wait.until(EC.visibility_of_element_located(LoginLocator.Login_button_lo))
        self.driver.find_element(*LoginLocator.Login_button_lo).click()
        wait.until(EC.visibility_of_element_located(LoginLocator.verify_btn_clicked_loc))

        element=self.driver.find_element(*LoginLocator.verify_btn_clicked_loc)
        text=element.text

        assert text == "Request OTP", f"Element text was '{text}', not 'Request OTP'"
