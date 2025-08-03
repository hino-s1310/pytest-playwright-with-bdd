from playwright.async_api import Page
from components.header import Header


class HomePage:
    URL = "https://hotel.testplanisphere.dev/ja/index.html"

    def __init__(self, page: Page, header:Header) -> None:
        self.page = page
        self.login_button = header.login_button
        self.signup_link = header.signup_link

    async def load(self) -> None:
        await self.page.goto(self.URL)
    
    async def click_login(self) -> None:
        await self.login_button.click()

    async def click_signup(self) -> None:
        await self.signup_link.click()