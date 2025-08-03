from playwright.async_api import Page

class IconPage:
    URL = "https://hotel.testplanisphere.dev/ja/icon.html"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.iconpage_heading = page.get_by_role("heading", name="アイコン設定")
        self.upload_input = page.locator("id=icon")
        self.scaling_input = page.get_by_role("slider", name="拡大・縮小")
        self.color_input = page.locator("id=color")
        self.confirm_button = page.get_by_role("button", name="確定")

    async def load(self) -> None:
        await self.page.goto(self.URL)
    
    async def upload_img(self, img_path) -> None:
        await self.upload_input.set_input_files(img_path)

    async def set_scaling(self, scale_value) -> None:
        await self.scaling_input.fill(scale_value)

    async def fill_color(self, color_value) -> None:
        await self.color_input.fill(color_value)

    async def click_confirm(self) -> None:
        await self.confirm_button.click()
    