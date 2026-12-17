import pytest

from utils.data_loader import load_json

data = load_json("credentials.json")


@pytest.mark.parametrize("user", data.get("valid_users"))
def test_valid_login(login_page, user):
    user_feed_page = login_page.login(user.get("username"), user.get("password"))
    assert user_feed_page.is_logged_in()


@pytest.mark.parametrize("user", data.get("invalid_users"))
def test_invalid_login(login_page, user):
    login_page.login(user.get("username"), user.get("password"))
    assert login_page.is_error_displayed()
