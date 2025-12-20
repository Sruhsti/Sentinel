import pytest
from selenium.webdriver.common.by import By

@pytest.fixture
def logged_in_driver(driver, base_url, config):
    # Perform login
    driver.get(f"{base_url}{config['urls']['login']}")
    selectors = config['selectors']['login']
    user_data = config['test_data']['valid_user']
    
    driver.find_element(By.CSS_SELECTOR, selectors['username']).send_keys(user_data['username'])
    driver.find_element(By.CSS_SELECTOR, selectors['password']).send_keys(user_data['password'])
    driver.find_element(By.CSS_SELECTOR, selectors['submit']).click()
    
    # Wait for dashboard
    assert config['urls']['dashboard'] in driver.current_url
    return driver

def test_dashboard_ui(logged_in_driver, config):
    selectors = config['selectors']['dashboard']
    
    # 1. Navbar elements
    logo = logged_in_driver.find_element(By.CSS_SELECTOR, selectors['navbar_logo'])
    assert "UI Sentinel" in logo.text
    
    links = logged_in_driver.find_elements(By.CSS_SELECTOR, selectors['navbar_links'])
    link_texts = [link.text for link in links]
    assert "Home" in link_texts
    assert "Dashboard" in link_texts
    assert "Logout" in link_texts
    
    # 2. Main content
    heading = logged_in_driver.find_element(By.CSS_SELECTOR, selectors['heading'])
    assert "Welcome, demo!" in heading.text # Assuming 'demo' is the username
    
    card = logged_in_driver.find_element(By.CSS_SELECTOR, selectors['activity_card'])
    assert "Your recent activity" in card.text
    
    # 3. Footer
    footer = logged_in_driver.find_element(By.CSS_SELECTOR, selectors['footer'])
    assert "© 2025 UI Sentinel" in footer.text
    
    # 4. Page metadata
    assert "UI Sentinel Dashboard" in logged_in_driver.title

