from playwright.async_api import Page
from components.header import Header

class PlansPage:
    URL = "https://hotel.testplanisphere.dev/ja/plans.html"

    def __init__(self, page: Page, header:Header) -> None:
        self.page = page
        self.plans_heading = page.get_by_role("heading", name="宿泊プラン一覧")
        self.logout_button = header.logout_button
#        self.reserve_this_plan = page.get_by_role("link", name="このプランで予約")

    async def load(self) -> None:
        await self.page.goto(self.URL)

    async def click_logout(self) -> None:
        await self.logout_button.click()

    async def click_this_reserve(self, plan_name) -> None:
        await self.page.get_by_role("link", name="このプランで予約").first.click()