from playwright.sync_api import expect

from tests.e2e.test_module14 import BASE_URL, login_for_test


def test_power_operation_in_browser(page, fastapi_server):
    login_for_test(page)
    page.goto(BASE_URL + "/calculations-page")

    page.fill("#a", "2")
    page.fill("#b", "5")
    page.select_option("#type", "Power")
    page.click("button:text('Save Calculation')")

    expect(page.locator("#message")).to_have_text("Calculation saved.")
    expect(page.locator("#calculation-list")).to_contain_text("Power: 2, 5 = 32")
    expect(page.locator("#summary")).to_contain_text("Power: 1")

    page.locator("#calculation-list button").first.click()
    expect(page.locator("#calculation-details")).to_contain_text("32")

    page.fill("#edit-a", "3")
    page.fill("#edit-b", "3")
    page.select_option("#edit-type", "Power")
    page.click("button:text('Update Calculation')")

    expect(page.locator("#message")).to_have_text("Calculation updated.")
    expect(page.locator("#calculation-details")).to_contain_text("27")
    expect(page.locator("#calculation-list")).to_contain_text("Power: 3, 3 = 27")

    page.click("#delete")
    expect(page.locator("#message")).to_have_text("Calculation deleted.")
    expect(page.locator("#summary")).to_contain_text("Power: 0")


def test_invalid_power_in_browser(page, fastapi_server):
    login_for_test(page)
    page.goto(BASE_URL + "/calculations-page")

    page.fill("#a", "0")
    page.fill("#b", "-1")
    page.select_option("#type", "Power")
    page.click("button:text('Save Calculation')")

    expect(page.locator("#message")).to_have_text("Cannot raise zero to a negative power.")
    expect(page.locator("#calculation-list")).to_contain_text("No saved calculations.")
