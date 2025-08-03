from playwright.async_api import Page
import datetime

class ReservePage:
    URL = "https://hotel.testplanisphere.dev/ja/reserve.html"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.reserve_heading = page.get_by_role("heading", name="宿泊予約")
        self.date_input = page.locator("id=date")
        self.term_input = page.locator("id=term")
        self.head_count_input = page.locator("id=head-count")
        self.morning_viking_checkbox = page.get_by_role("checkbox", name="朝食バイキング")
        self.noon_checkin_checkbox = page.get_by_role("checkbox", name="昼からチェックインプラン")
        self.reasonable_sightseeing_checkbox = page.get_by_role("checkbox", name="お得な観光プラン")
        self.contact_combobox = page.get_by_role("combobox", name="確認のご連絡 必須")
        self.total_bill = page.locator("id=total-bill")
        self.confirm_reserve_button = page.get_by_role("button", name="予約内容を確認する")

    async def load(self) -> None:
        await self.page.goto(self.URL)

    # URLにプランIDを付与
    def set_reserveurl(self, id:str) -> None:
        self.URL = self.URL + "?plan-id=" + id

    # 宿泊日に今日の日付を入力する
    async def click_tomorrow(self) -> None:
        await self.date_input.click()
        #カレンダーで翌日を選択
        await self.page.locator("td.ui-datepicker-current-day").click()


    # 宿泊数の入力
    async def fill_term(self, term) -> None:
        await self.term_input.fill(term)
    
    # 人数の入力
    async def fill_head_count(self, head_count) -> None:
        await self.head_count_input.fill(head_count)

    # 引数の値によって朝食バイキングチェックボックスの押下を制御する
    async def controll_mvc_checkbox(self, add_flag1: bool) -> None:
        if not await self.morning_viking_checkbox.is_checked() == add_flag1:
            await self.morning_viking_checkbox.check()

    # 引数の値によって昼からチェックインチェックボックスの押下を制御する
    async def controll_ncc_checkbox(self, add_flag2: bool) -> None:
        if not await self.noon_checkin_checkbox.is_checked() == add_flag2:
            await self.noon_checkin_checkbox.check()    

    # 引数の値によってお得な観光プランチェックボックスの押下を制御する
    async def controll_rsc_checkbox(self, add_flag3: bool) -> None:
        if not await self.reasonable_sightseeing_checkbox.is_checked() == add_flag3:
            await self.reasonable_sightseeing_checkbox.check()

    # 確認のご連絡欄を選択する
    async def select_contact(self, confirm_contact) -> None:
        await self.contact_combobox.select_option(confirm_contact)

    # 予約内容を確認するボタンを押下する
    async def click_confirm_reserve_button(self) -> None:
        await self.confirm_reserve_button.click()
