import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from driver_setup import drivers
from Pages.login_page import Login_page
import unittest


class TestLogin(unittest.TestCase):
    def setUp(self):        
        self.driver = drivers()  # Create driver instance
        self.driver.get('https://www.saucedemo.com/')
        self.login = Login_page(self.driver)  # Use the driver instance

    def test_valid_login(self):
        # Assuming these attributes exist in your LoginPage class
        self.login.enter_username(self.login.correct_username)
        self.login.enter_password(self.login.correct_password)
        self.login.click_login()

    def test_empty_username_test(self):
        self.login.enter_password(self.login.correct_password)
        self.login.click_login()
        self.login.validate_error(self.login.empty_username_message)

    def test_empty_password_test(self):
        self.login.enter_username(self.login.correct_username)
        self.login.click_login()
        self.login.validate_error(self.login.empty_password_message)

    def test_locked_user(self):
        self.login.enter_username(self.login.locked_username)
        self.login.enter_password(self.login.correct_password)
        self.login.click_login()
        self.login.validate_error(self.login.lockd_user_message)


    def tearDown(self):
        self.driver.quit()




if __name__ == "__main__":
    unittest.main()