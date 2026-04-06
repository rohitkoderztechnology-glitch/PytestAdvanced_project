# conftest.py

import pytest  # Import pytest to use fixtures and hooks

# Fixture to provide valid user data
@pytest.fixture
def valid_user():
    # Returning a dictionary with username & password
    return {"username": "admin", "password": "admin123"}

# Fixture that depends on another fixture (valid_user)
@pytest.fixture
def login(valid_user):
    # Check if username and password match expected values
    if valid_user["username"] == "admin" and valid_user["password"] == "admin123":
        return True  # Login successful
    return False  # Login failed

# Pytest hook - runs before each test
def pytest_runtest_setup(item):
    # item.name gives current test function name
    print(f"\n[HOOK] Setting up test: {item.name}")