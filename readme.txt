Project main structure:

root
  |
  +--components - reusable components
  |
  +--config - config.yaml - configuration files
  |
  +--core - base_page and driver_factory
  |
  +--pages - page objects
  |
  +--tests - test_classes and fixtures file
  |
  +--utils - currently contains jusg the logger


Installation:
Assuming PyCharm is used and the project is pulled from GitHub URL.
Run these in Terminal:

1) .\venv\scripts\activate (make sure you are currently under the project's root directory)
2) pip install -r requirements.txt
3) pytest - will run every existing test

Tests can also run by the following markers:

@pytest.mark.smoke          # Smoke tests
@pytest.mark.regression     # Regression tests  
@pytest.mark.critical       # Critical path tests
@pytest.mark.checkout       # Checkout flow tests
@pytest.mark.authentication # Authentication tests
@pytest.mark.cart           # Cart tests

Run specific markers using the command:
pytest -m {marker's name}
e.g. pytest -m cart

Good Luck!