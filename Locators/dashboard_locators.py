from selenium.webdriver.common.by import By

class dashboard_locators:
    app_logo_text_area= (By.XPATH, '//*[@id="header_container"]/div[1]/div[2]/div')
    humberger_menu_tbn = (By.XPATH, '//*[@id="react-burger-menu-btn"]')
    inventory_listing_area = (By.XPATH, '//*[@id="inventory_container"]/div')
    inventory_item = (By.CLASS_NAME, 'inventory_item')
    inventory_item_description = (By.CLASS_NAME, 'inventory_item_description')
    inventory_item_title_link = (By.TAG_NAME, 'a')
    inventory_item_title = (By.CLASS_NAME, 'inventory-item-name')
    inventory_item_sub_description   = (By.CLASS_NAME, 'inventory_item_desc')
    inventory_item_price = (By.CLASS_NAME, 'inventory_item_price') 
    inventory_item_add_to_cart_btn = (By.CLASS_NAME, 'btn btn_primary btn_small btn_inventory')

