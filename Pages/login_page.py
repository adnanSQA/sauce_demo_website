from Locators.login_locators import loginlocators


class Login_page:
    def __init__(self, driver):
        self.driver = driver

    lockd_user_message = 'Epic sadface: Sorry, this user has been locked out.'
    empty_username_message = 'Epic sadface: Username is required.'
    empty_password_message = 'Epic sadface: Password is require'
    correct_username = 'standard_user'
    correct_password = 'secret_sauce'
    locked_username = "locked_out_user"


    def enter_username(self, username):
        self.driver.find_element(*loginlocators.username_field).send_keys(username)


    def enter_password(self, password):
        self.driver.find_element(*loginlocators.password_field).send_keys(password)


    def click_login(self):
        self.driver.find_element(*loginlocators.login_btn).click()
    

    def validate_error(self, text_string):
        text_area = self.driver.find_element(*loginlocators.error_message_area)
        assert text_string in text_area.text

