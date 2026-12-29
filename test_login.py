from random import randint

from playwright.sync_api import expect

from pages.login_page  import LoginPage

def test_invalid_login(page):
    url = "http://metalmekid.duckdns.org:5000/"

    login_page = LoginPage(page)
    login_page.open(url)

    expect(login_page.username).to_be_visible()
    expect(login_page.loader).to_be_hidden()
    expect(login_page.error).to_have_text("")


    username = f"user{randint(100000, 999999)}"
    password = f"Test{randint(100000, 999999)}!"

    login_page.login(username, password)

    expect(login_page.loader).to_be_visible()
    assert login_page.error.inner_text().strip() == ""
    expect(login_page.loader).to_have_count(0, timeout=10000)

    expect(login_page.submit_button).to_be_visible()
    expect(login_page.error).to_be_visible()
    expect(login_page.error).to_have_text("Invalid login or password.")