from playwright.async_api import Page

class LoginPage:
    URL = "https://hotel.testplanisphere.dev/ja/login.html"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.email_input = page.get_by_role("textbox", name="メールアドレス")
        self.password_input = page.get_by_role("textbox", name="パスワード")
        self.login_heading = page.get_by_role("heading", name="ログイン")
        self.login_submit = page.locator("id=login-button")

    async def load(self) -> None:
        await self.page.goto(self.URL)
    

    async def submit_login(self, email: str, password:str) -> None:
        await self.email_input.fill(email)
        await self.password_input.fill(password)
        await self.login_submit.click()