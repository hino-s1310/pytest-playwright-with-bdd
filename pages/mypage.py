from playwright.async_api import Page
from components.header import Header

class MyPage:
    URL = "https://hotel.testplanisphere.dev/ja/mypage.html"

    def __init__(self, page: Page, header:Header) -> None:
        self.page = page
        self.mypage_heading = page.get_by_role("heading", name="マイページ")
        self.email_text = page.locator("id=email")
        self.username_text = page.locator("id=username")
        self.rank_text = page.locator("id=rank")
        self.address_text = page.locator("id=address")
        self.phone_text = page.locator("id=tel")
        self.gender_text = page.locator("id=gender")
        self.birthday_text = page.locator("id=birthday")
        self.notification_text = page.locator("id=notification")
        self.set_icon_button = page.get_by_role("button", name="アイコン設定")
        self.withdraw_button = page.get_by_role("button", name="退会する")
        self.logout_button = header.logout_button
        self.reserve_link = header.reserve_link
        self.icon = page.get_by_role("img")

    async def load(self) -> None:
        await self.page.goto(self.URL)
    
    async def click_reserve(self) -> None:
        await self.reserve_link.click()

    async def click_logout(self) -> None:
        await self.logout_button.click()

    async def click_set_icon(self) -> None:
        await self.set_icon_button.click()

    async def withdraw_member(self) -> None:
        await self.withdraw_button.click()
        self.page.on("dialog", lambda dialog: dialog.accept())
        self.page.on("dialog", lambda dialog: dialog.accept())

