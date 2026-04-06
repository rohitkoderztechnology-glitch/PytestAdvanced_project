# tests/test_dashboard.py

import pytest  # Import pytest

# Smoke test for dashboard access
@pytest.mark.smoke  # Mark as smoke test
def test_dashboard_access(login):
    # 'login' fixture is automatically injected here

    # Check if login was successful
    assert login is True


# Another sanity test example
@pytest.mark.sanity
def test_dashboard_title():
    # Dummy dashboard title check
    title = "Dashboard"

    # Verify title is correct
    assert title == "Dashboard"