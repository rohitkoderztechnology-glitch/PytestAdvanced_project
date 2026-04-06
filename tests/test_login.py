# tests/test_login.py

import pytest  # Import pytest

# Parametrized test - runs multiple times with different data
@pytest.mark.parametrize(
    "username,password,expected",  # Input parameters
    [
        ("admin", "admin123", True),   # Valid login case
        ("user", "wrong", False),      # Invalid login
        ("", "", False)                # Empty input
    ]
)
@pytest.mark.regression  # Mark this test as regression
def test_login(username, password, expected):
    # Simulating login logic
    result = (username == "admin" and password == "admin123")

    # Compare actual result with expected result
    assert result == expected


# Example of skipped test
@pytest.mark.skip(reason="Feature not ready yet")
def test_skip_example():
    # This test will NOT run
    assert False


# Example of expected failure
@pytest.mark.xfail(reason="Known bug in system")
def test_expected_failure():
    # This test will run but failure is expected
    assert False