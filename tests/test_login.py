import pytest
from selenium.webdriver.common.by import By

def test_valid_login(driver, base_url, config):
    driver.get(f"{base_url}{config['urls']['login']}")
    
    selectors = config['selectors']['login']
    user_data = config['test_data']['valid_user']
    
    driver.find_element(By.CSS_SELECTOR, selectors['username']).send_keys(user_data['username'])
    driver.find_element(By.CSS_SELECTOR, selectors['password']).send_keys(user_data['password'])
    driver.find_element(By.CSS_SELECTOR, selectors['submit']).click()
    
    # Assert redirect to dashboard
    assert config['urls']['dashboard'] in driver.current_url
    
    # Assert welcome message
    dashboard_selectors = config['selectors']['dashboard']
    heading = driver.find_element(By.CSS_SELECTOR, dashboard_selectors['heading'])
    assert f"Welcome, {user_data['username']}!" in heading.text

def test_invalid_login(driver, base_url, config):
    driver.get(f"{base_url}{config['urls']['login']}")
    
    selectors = config['selectors']['login']
    user_data = config['test_data']['invalid_user']
    
    driver.find_element(By.CSS_SELECTOR, selectors['username']).send_keys(user_data['username'])
    driver.find_element(By.CSS_SELECTOR, selectors['password']).send_keys(user_data['password'])
    driver.find_element(By.CSS_SELECTOR, selectors['submit']).click()
    
    # Assert still on login page (or at least not dashboard)
    assert config['urls']['dashboard'] not in driver.current_url
    
    # Assert error banner
    error_banner = driver.find_element(By.CSS_SELECTOR, selectors['error_banner'])
    assert "Invalid username or password" in error_banner.text

def test_empty_fields_login(driver, base_url, config):
    driver.get(f"{base_url}{config['urls']['login']}")
    
    selectors = config['selectors']['login']
    
    # Submit without filling anything
    driver.find_element(By.CSS_SELECTOR, selectors['submit']).click()
    
    # Assert error banner
    error_banner = driver.find_element(By.CSS_SELECTOR, selectors['error_banner'])
    # The error message for empty fields might be different depending on implementation
    # In app.py I set "All fields are required" if empty
    assert "All fields are required" in error_banner.text

