# UI Sentinel – Selenium-Powered UI Test Suite

A tiny demo web app and a Selenium test suite to demonstrate automated UI testing.

## 🧱 Project Structure

- **app/**: Flask web application (SUT - System Under Test)
  - `app.py`: Main application logic
  - `templates/`: HTML templates
- **tests/**: Selenium test suite
  - `conftest.py`: Fixtures (Driver setup, Server thread)
  - `test_login.py`: Login flows
  - `test_forms.py`: Data-driven form tests
  - `test_ui_verify.py`: UI regression checks
- **config/**: Configuration
  - `selectors.yaml`: Centralized locators and test data

## 🚀 Setup

1. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🏃 Running the Tests

The test suite automatically starts the Flask app in a background thread. You don't need to run the app separately.

Run all tests:
```bash
python run_tests.py
```

Or using pytest directly:
```bash
pytest tests/
```

## 🌐 Running the App Manually

If you want to explore the demo app manually:

```bash
python app/app.py
```
Then open [http://localhost:5000](http://localhost:5000) in your browser.

Credentials:
- Username: `demo`
- Password: `password123`

## 🧪 Test Coverage

1. **AutoLoginChecker** (`test_login.py`):
   - Valid login flow
   - Invalid password handling
   - Empty field validation

2. **AutoFormTester** (`test_forms.py`):
   - Data-driven tests for Contact form
   - Validation for required fields and email format

3. **UIVerify** (`test_ui_verify.py`):
   - Dashboard element verification (Navbar, Footer, etc.)

