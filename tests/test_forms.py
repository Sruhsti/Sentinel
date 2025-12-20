import pytest
from selenium.webdriver.common.by import By

@pytest.mark.parametrize("name, email, message, expected_message, is_success", [
    ("Srushti", "srushti@example.com", "Hi!", "Thank you for contacting us!", True),
    ("", "srushti@example.com", "Hi!", "All fields are required", False),
    ("Srushti", "invalid-email", "Hi!", "Please enter a valid email address", False),
    ("Srushti", "srushti@example.com", "", "All fields are required", False),
])
def test_contact_form(driver, base_url, config, name, email, message, expected_message, is_success):
    driver.get(f"{base_url}{config['urls']['contact']}")
    
    selectors = config['selectors']['contact']
    
    if name:
        driver.find_element(By.CSS_SELECTOR, selectors['name']).send_keys(name)
    if email:
        driver.find_element(By.CSS_SELECTOR, selectors['email']).send_keys(email)
    if message:
        driver.find_element(By.CSS_SELECTOR, selectors['message']).send_keys(message)
        
    driver.find_element(By.CSS_SELECTOR, selectors['submit']).click()
    
    if is_success:
        msg_element = driver.find_element(By.CSS_SELECTOR, selectors['success_message'])
    else:
        msg_element = driver.find_element(By.CSS_SELECTOR, selectors['error_message'])
        
    assert expected_message in msg_element.text

