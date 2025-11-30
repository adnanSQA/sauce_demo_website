from selenium.webdriver.common.by import By

class loginlocators:
    username_field = (By.ID, 'user-name')
    password_field = (By.ID, 'password')
    login_btn = (By.ID, 'login-button')
    error_message_area = (By.XPATH, '//*[@id="login_button_container"]/div/form/div[3]/h3')