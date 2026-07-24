from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def fill_form(self, first_name, last_name, zip_code):
        self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "checkout_button"))).click()
        first_name_input = self.driver.find_element(By.ID, "first-name")
        last_name_input = self.driver.find_element(By.ID, "last-name")
        zip_code_input = self.driver.find_element(By.ID, "postal-code")

        first_name_input.clear()
        last_name_input.clear()
        zip_code_input.clear()

        first_name_input.send_keys(first_name)
        last_name_input.send_keys(last_name)
        zip_code_input.send_keys(zip_code)

        continue_btn = self.driver.find_element(By.ID, "continue")
        continue_btn.click()

    def get_total_price(self):
        total_elem = self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".summary_total_label"))
        )
        return total_elem.text.strip()