import unittest
from driver_setup import drivers
from Pages.login_page import Login_page

class BaseTest(unittest.TestCase):
    """
    Simple base class that handles common setup
    """
    
    def setUp(self):
        """Runs before each test - opens browser and goes to website"""
        self.driver = drivers()
        self.driver.get('https://www.saucedemo.com/')
        print("Browser opened")
    
    def login(self):
        """Simple login method"""
        login_page = Login_page(self.driver)
        login_page.enter_username('standard_user')
        login_page.enter_password('secret_sauce')
        login_page.click_login()
        print("Logged in successfully")
    
    def tearDown(self):
        """Runs after each test - closes browser"""
        self.driver.quit()
        print("Browser closed")