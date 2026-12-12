import uuid

from playwright.sync_api import expect

BASE_URL = "http://127.0.0.1:8001"


def login_for_test(page):
    name = "test_" + uuid.uuid4().hex[:10]
    page.goto(BASE_URL + "/register")
    page.fill("#username", name)
    page.fill("#email", name + "@example.com")
    page.fill("#password", "SecurePass123!")
    page.click("button[type=submit]")
    expect(page.locator("#message")).to_contain_text("Registration successful")

    page.goto(BASE_URL + "/login")
    page.fill("#username", name)
    page.fill("#password", "SecurePass123!")
    page.click("button[type=submit]")
    expect(page.locator("#message")).to_have_text("Login successful!")


def test_calculation_bread_in_browser(page, fastapi_server):
    login_for_test(page)
    page.goto(BASE_URL + "/calculations-page")
    expect(page.locator("h1")).to_have_text("My Calculations")

    page.fill("#a", "20")
    page.fill("#b", "5")
    page.select_option("#type", "Multiply")
    page.click("button:text('Save Calculation')")
    expect(page.locator("#message")).to_have_text("Calculation saved.")
    expect(page.locator("#calculation-list")).to_contain_text("100")

    page.locator("#calculation-list button").first.click()
    expect(page.locator("#calculation-details")).to_contain_text("100")
    page.fill("#edit-a", "30")
    page.fill("#edit-b", "6")
    page.select_option("#edit-type", "Divide")
    page.click("button:text('Update Calculation')")
    expect(page.locator("#message")).to_have_text("Calculation updated.")
    expect(page.locator("#calculation-details")).to_contain_text("5")
    expect(page.locator("#summary")).to_contain_text("Total: 1")

    page.click("#delete")
    expect(page.locator("#message")).to_have_text("Calculation deleted.")
    expect(page.locator("#calculation-list")).to_contain_text("No saved calculations.")
    expect(page.locator("#summary")).to_contain_text("Total: 0")


def test_calculation_validation_in_browser(page, fastapi_server):
    login_for_test(page)
    page.goto(BASE_URL + "/calculations-page")
    page.fill("#a", "10")
    page.fill("#b", "0")
    page.select_option("#type", "Divide")
    page.click("button:text('Save Calculation')")
    expect(page.locator("#message")).to_have_text("Cannot divide by zero.")
    expect(page.locator("#calculation-list")).to_contain_text("No saved calculations.")


def test_calculation_page_requires_login(page, fastapi_server):
    page.goto(BASE_URL + "/calculations-page")
    expect(page).to_have_url(BASE_URL + "/login")
