import pytest
from pages.login_page import LoginPage
from utils.excel_utils import get_test_data, write_result

@pytest.mark.parametrize("row,test_id,username,password", get_test_data())
def test_login(setup, row, test_id, username, password):
    driver = setup
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    login_page = LoginPage(driver)
    login_page.login(username, password)

    if login_page.is_login_successful():
        write_result(row, "PASS")
        assert True
    else:
        write_result(row, "FAIL")
        assert False
