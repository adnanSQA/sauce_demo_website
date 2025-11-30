import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from base_test import BaseTest
from driver_setup import drivers
from Pages.dashboard_page import Dashboard_page
import unittest

class Test_Dashboard(BaseTest):
    def setUp(self):        
        super().setUp()
        self.login()
        self.dashboard = Dashboard_page(self.driver)  # Use the driver instance
    

    # def test_title(self):
    #     self.dashboard.verify_app_title(self.dashboard.app_page_title)
    
    # def test_app_logo_text(self):
    #     self.dashboard.verify_app_logo(self.dashboard.app_logo_text)

    # def test_inventory(self):
    #     self.dashboard.verify_total_inventory_items()
        
    def test_inventory(self):
        self.dashboard.get_inventory_data()

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()