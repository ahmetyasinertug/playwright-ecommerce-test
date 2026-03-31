from playwright.sync_api import Page, expect

def test_sepete_urun_ekleme(page: Page):
    page.goto("https://www.saucedemo.com/")

    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")

    page.click("login-button")

    page.click("#add-to-cart-sauce-labs-backpack")

    expect(page.locator(".shopping_cart_badge")).to_have_text("1")