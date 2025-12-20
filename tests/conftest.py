import pytest
import threading
import time
import yaml
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from app.app import app

@pytest.fixture(scope="session")
def config():
    config_path = os.path.join(os.path.dirname(__file__), "../config/selectors.yaml")
    with open(config_path, "r") as f:
        return yaml.safe_load(f)

@pytest.fixture(scope="session")
def base_url(config):
    return config["urls"]["base"]

@pytest.fixture(scope="session")
def flask_server():
    # Start Flask in a thread so tests can run against it
    # use_reloader=False is important in threads
    thread = threading.Thread(target=lambda: app.run(port=5000, debug=False, use_reloader=False))
    thread.daemon = True
    thread.start()
    time.sleep(2) # Give server time to start
    yield
    # Thread dies when session ends

@pytest.fixture
def driver(flask_server):
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

