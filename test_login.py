import re
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_valid_login(page: Page):
    login = LoginPage(page)
    login.goto()
    login.login("standard_user", "secret_sauce")

    expect(page.get_by_text("Products")).to_be_visible()
    expect(page).to_have_url(re.compile(r".*inventory\.html"))


def test_empty_login(page: Page):
    login = LoginPage(page)
    login.goto()
    login.login("", "")

    expect(page.get_by_text("Username is required")).to_be_visible()


def test_invalid_password(page: Page):
    login = LoginPage(page)
    login.goto()
    login.login("standard_user", "wrongpass")

    expect(page.get_by_text("Username and password do not match")).to_be_visible()
    expect(page).to_have_url("https://www.saucedemo.com/")


def test_locked_out_user(page: Page):
    login = LoginPage(page)
    login.goto()
    login.login("locked_out_user", "secret_sauce")

    expect(page.get_by_text("Sorry, this user has been locked out")).to_be_visible()


def test_checkout_complete(page: Page):
    login = LoginPage(page)
    login.goto()
    login.login("standard_user", "secret_sauce")

    page.get_by_role("button", name="Add to cart").first.click()
    page.locator(".shopping_cart_link").click()
    page.get_by_role("button", name="Checkout").click()
    page.get_by_placeholder("First Name").fill("Jane")
    page.get_by_placeholder("Last Name").fill("Doe")
    page.get_by_placeholder("Zip/Postal Code").fill("12345")
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("button", name="Finish").click()
    expect(page.get_by_text("Thank you for your order!")).to_be_visible()