from Locators.dashboard_locators import dashboard_locators
import time

class Dashboard_page:
    def __init__(self, driver):
        self.driver = driver


    app_logo_text = "Swag Labs"
    app_page_url = 'https://www.saucedemo.com/inventory.html'
    app_page_title = "Swag Labs"
    total_products = 6

    # def verify_app_logo(self, app_page_logo_text):
    #     assert app_page_logo_text in self.driver.find_element(*dashboard_locators.app_logo_text_area).text
        
    # def verify_app_title(self, app_page_title):
    #     assert app_page_title in self.driver.title

    

    # def verify_total_inventory_items(self):
    #     time.sleep(5)
    #     inventory = self.driver.find_element(*dashboard_locators.inventory_listing_area)
    #     inventory_list = inventory.find_elements(*dashboard_locators.inventory_item)
    #     assert len(inventory_list) == self.total_products
    

    
    def get_inventory_data(self):
        time.sleep(5)
        inventory = self.driver.find_element(*dashboard_locators.inventory_listing_area)
        inventory_list = inventory.find_elements(*dashboard_locators.inventory_item)
        
        for item in inventory_list:
            label = self.driver.find_element(*dashboard_locators.inventory_item_title).text
            image_link = self.driver.find_element(*dashboard_locators.inventory_item_image_link).get_attribute("src")
            item_desc = self.driver.find_element(*dashboard_locators.inventory_item_sub_description).text
            item_price = self.driver.find_element(*dashboard_locators.inventory_item_price).text

            print(f"{[label, image_link, item_desc, item_price]}")

        
    
