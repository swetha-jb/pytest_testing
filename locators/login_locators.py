# locators/login_locators.py
from selenium.webdriver.common.by import By

class LoginLocator:
    # Example locators - update them to match your app
    Login_button_lo = (By.ID, "loginBtn")  
    verify_btn_clicked_loc = (By.XPATH, "//button[text()='Request OTP']")
