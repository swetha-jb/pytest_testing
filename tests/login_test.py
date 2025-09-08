import time
import pytest
from pages.login_page import LoginPage   # ✅ fixed import

@pytest.mark.usefixtures("setup")
class TestLogin:
    def test_verify_the_allow_block(self):
        self.driver.get("https://www.flipkart.com/")   # ✅ 4 spaces indentation
        loginPage = LoginPage(self.driver)
        loginPage.click_on_login_btn()
        time.sleep(5)

