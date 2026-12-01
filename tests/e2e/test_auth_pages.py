import uuid

from playwright.sync_api import expect

BASE_URL = "http://127.0.0.1:8001"


def test_register_page(page, fastapi_server):
    name = "test_" + uuid.uuid4().hex[:10]
    page.goto(BASE_URL + "/register")
    page.fill("#username", name)
    page.fill("#email", name + "@example.com")
    page.fill("#password", "SecurePass123!")
    page.click("button[type=submit]")
    expect(page.locator("#message")).to_contain_text("Registration successful")


def test_login_page(page, fastapi_server):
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
    with page.expect_response(lambda response: response.url.endswith("/users/me")) as request:
        page.click("button[type=submit]")
    assert request.value.status == 200
    expect(page.locator("#message")).to_have_text("Login successful!")
    assert page.evaluate("sessionStorage.getItem('access_token')")


def test_wrong_password(page, fastapi_server):
    name = "test_" + uuid.uuid4().hex[:10]
    page.goto(BASE_URL + "/register")
    page.fill("#username", name)
    page.fill("#email", name + "@example.com")
    page.fill("#password", "SecurePass123!")
    page.click("button[type=submit]")
    expect(page.locator("#message")).to_contain_text("Registration successful")

    page.goto(BASE_URL + "/login")
    page.fill("#username", name)
    page.fill("#password", "WrongPass123!")
    with page.expect_response(lambda response: response.url.endswith("/users/login")) as request:
        page.click("button[type=submit]")
    assert request.value.status == 401
    expect(page.locator("#message")).to_contain_text("Invalid username or password")
    assert page.evaluate("sessionStorage.getItem('access_token')") is None


def test_short_password_rejected(page, fastapi_server):
    page.goto(BASE_URL + "/register")
    page.fill("#username", "student")
    page.fill("#email", "student@example.com")
    page.fill("#password", "short")
    page.click("button[type=submit]")
    assert page.locator("#password").evaluate("(input) => !input.validity.valid")


def test_invalid_email_rejected(page, fastapi_server):
    page.goto(BASE_URL + "/register")
    page.fill("#username", "student")
    page.fill("#email", "invalid-email")
    page.fill("#password", "SecurePass123!")
    page.click("button[type=submit]")
    assert page.locator("#email").evaluate("(input) => !input.validity.valid")
    expect(page.locator("#message")).to_be_empty()
