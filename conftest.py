import pytest, re, json, datetime
import asyncio
from components.header import Header
from pages.home import HomePage
from pages.login import LoginPage
from pages.mypage import MyPage
from pages.plans import PlansPage
from pages.reserve import ReservePage
from pages.confirm import ConfirmPage
from pages.signup import SignUpPage
from pages.icon import IconPage
from pytest_bdd import given, when, then, parsers
from playwright.async_api import Page, async_playwright, expect
from distutils.util import strtobool

@pytest.fixture
def new_page():
    pytest.new_page = None

@pytest.fixture(scope="session")
async def browser():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        yield browser
        await browser.close()

@pytest.fixture(scope="session")
async def context(browser):
    context = await browser.new_context()
    yield context
    await context.close()

@pytest.fixture(scope="session")
async def page(context):
    page = await context.new_page()
    yield page
    await page.close()

@pytest.fixture
async def header(page: Page) -> Header:
    return Header(page)

@pytest.fixture
async def home_page(page: Page, header: Header) -> HomePage:
    return HomePage(page, header)

@pytest.fixture
async def login_page(page: Page) -> LoginPage:
    return LoginPage(page)

@pytest.fixture
async def my_page(page: Page, header: Header) -> MyPage:
    return MyPage(page, header)

@pytest.fixture
async def plans_page(page: Page, header:Header) -> PlansPage:
    return PlansPage(page,header)

@pytest.fixture
async def reserve_page(page: Page) -> ReservePage:
    return ReservePage(page)

@pytest.fixture
async def confirm_page(page: Page) -> ConfirmPage:
    return ConfirmPage(page)

@pytest.fixture
async def signup_page(page: Page) -> SignUpPage:
    return SignUpPage(page)

@pytest.fixture
async def icon_page(page: Page) -> IconPage:
    return IconPage(page)

# --<HomePage>------
@given('HOTELPLANISPHEREのホームページにアクセスする')
async def step_given(home_page):
    await home_page.load()

@then(parsers.parse('タイトルに「HOTEL PLANISPHERE」が含まれていることを確認'))
async def step_then(home_page):
    await expect(home_page.page).to_have_title(re.compile("HOTEL PLANISPHERE"))

@when('ログインボタンを押下する')
async def step_when_login(home_page):
    await home_page.click_login()

@when('会員登録リンクを押下する')
async def step_when(home_page):
    await home_page.click_signup()
# -------------------


# --<LoginPage>------
@when(parsers.parse('ログイン画面で「{login_input}」を入力しログインボタンを押下する'))
async def step_when_login(login_page, login_input):

    # JSONを辞書に格納
    login_input_dictionaly = json.loads(login_input)
    email = login_input_dictionaly['ログイン情報_入力']['email']
    pwd = login_input_dictionaly['ログイン情報_入力']['password']

    #　ログインボタンを押下する
    await login_page.submit_login(email,pwd)
# -------------------

# --<MyPage>------
@then(parsers.parse('ページの見出しが「{heading}」であることを確認する'))
async def step_then(my_page, heading):
    await expect(my_page.mypage_heading).to_have_text(heading)

@when('ページの見出しが「マイページ」であることを確認する')
async def step_when(my_page):
    await expect(my_page.mypage_heading).to_have_text("マイページ")

@when('宿泊予約リンクを押下する')
async def step_when(my_page):
    await my_page.click_reserve()

@when(parsers.parse('退会するボタンを押下'))
async def step_when(my_page):
    await my_page.withdraw_member()

@then('マイページ画面でログアウトボタンを押下する')
async def step_then(my_page):
    await my_page.click_logout()

@when('アイコン設定ボタンを押下する')
async def step_when(my_page):
    await my_page.click_set_icon()

@then(parsers.parse('アイコンのスクリーンショットを撮影し、「{screenshot_path}」に格納する'))
async def step_then(my_page, screenshot_path):
    now = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    await my_page.icon.screenshot(path=screenshot_path + now + "_icon_screenshot.png")

@then('アイコンが存在することを確認する')
async def step_then(my_page):
    await expect(my_page.icon).to_be_visible()

@then(parsers.parse('アイコンの枠の色が「{validate_RGB_value}」であることを確認する'))
async def step_then(my_page, validate_RGB_value):
    await expect(my_page.icon).to_have_css("background-color", validate_RGB_value)

@then(parsers.parse('マイページ画面で各項目が「{mypage_validate}」であることを確認する'))
async def step_then(my_page, mypage_validate):

    # JSONを辞書に格納
    signup_validate_dictionaly = json.loads(mypage_validate)
    name = signup_validate_dictionaly['マイページ情報_検証']['name']
    email = signup_validate_dictionaly['マイページ情報_検証']['email']
    rank = signup_validate_dictionaly['マイページ情報_検証']['rank']
    address = signup_validate_dictionaly['マイページ情報_検証']['address']
    phone = signup_validate_dictionaly['マイページ情報_検証']['phone']
    gender = signup_validate_dictionaly['マイページ情報_検証']['gender']
    birthday = signup_validate_dictionaly['マイページ情報_検証']['birthday']
    check_flag = signup_validate_dictionaly['マイページ情報_検証']['check_flag']

    # 各表示項目の検証
    await expect(my_page.email_text).to_have_text(email)
    await expect(my_page.username_text).to_have_text(name)
    await expect(my_page.rank_text).to_have_text(rank)
    await expect(my_page.address_text).to_have_text(address)
    await expect(my_page.phone_text).to_have_text(phone)
    await expect(my_page.gender_text).to_have_text(gender)
    await expect(my_page.birthday_text).to_have_text(birthday)
    await expect(my_page.notification_text).to_have_text(check_flag) 
# -------------------

# --<PlansPage>------
@when('ページの見出しが「宿泊プラン一覧」であることを確認する')
async def step_when(plans_page):
    await expect(plans_page.plans_heading).to_contain_text("宿泊プラン一覧")

@when(parsers.parse("「{plan_name}」カードのこのプランで予約ボタンを押下する"))
async def step_when(plans_page, plan_name):
    
    # ページハンドリング
    async with plans_page.page.context.expect_page() as new_page_info:
        await plans_page.click_this_reserve(plan_name),
    pytest.new_page = new_page_info.value
    plans_page.page.on("new_page", handle_page)

@then('ページの見出しが「宿泊プラン一覧」であることを確認する')
async def step_then(plans_page):
    await expect(plans_page.plans_heading).to_have_text("宿泊プラン一覧")
# -------------------

# --<ReservePage>------
@when('ページの見出しが「宿泊予約」であることを確認する')
async def step_when(reserve_page):
    reserve_page = ReservePage(pytest.new_page)
    await expect(reserve_page.reserve_heading).to_contain_text("宿泊予約")

@when(parsers.parse('宿泊予約画面で「{reserve_input}」を入力する'))
async def step_when(reserve_page, reserve_input):
    # ページインスタンスの引き継ぎ
    reserve_page = ReservePage(pytest.new_page)

    # JSONを辞書に格納
    reserve_input_dictionaly = json.loads(reserve_input)
    stay_num = reserve_input_dictionaly['予約情報_入力']['stay_num']
    people_num = reserve_input_dictionaly['予約情報_入力']['people_num']
    flag_morning = strtobool(reserve_input_dictionaly['予約情報_入力']['flag_morning'])
    flag_noon_checkin = strtobool(reserve_input_dictionaly['予約情報_入力']['flag_noon_checkin'])
    flag_reasnable_sightseeing = strtobool(reserve_input_dictionaly['予約情報_入力']['flag_reasnable_sightseeing'])
    reserve_contact = reserve_input_dictionaly['予約情報_入力']['reserve_contact']

    # 各項目を入力する
    await reserve_page.click_tomorrow()
    await reserve_page.fill_term(stay_num)
    await reserve_page.fill_head_count(people_num)
    await reserve_page.controll_mvc_checkbox(flag_morning)
    await reserve_page.controll_ncc_checkbox(flag_noon_checkin)
    await reserve_page.controll_rsc_checkbox(flag_reasnable_sightseeing)
    await reserve_page.select_contact(reserve_contact)

@when(parsers.parse('各項目が「{reserve_validate}」であることを確認する'))
async def step_when(reserve_page, reserve_validate):
    # ページインスタンスの引き継ぎ  
    reserve_page = ReservePage(pytest.new_page)

    # JSONを辞書に格納
    reserve_validate_dictionaly = json.loads(reserve_validate)
    total_bill_weekday = reserve_validate_dictionaly['予約情報_検証']['total_bill_weekday']
    total_bill_holiday = reserve_validate_dictionaly['予約情報_検証']['total_bill_holiday']

    #　土日料金か判定し、金額検証
    reserve_total_bill = calc_holiday_price(total_bill_weekday,total_bill_holiday)
    await expect(reserve_page.total_bill).to_contain_text(reserve_total_bill)

@when(parsers.parse('予約内容を確認するボタンを押下する'))
async def step_when(reserve_page):
    # ページインスタンスの引き継ぎ
    reserve_page = ReservePage(pytest.new_page)

    await reserve_page.click_confirm_reserve_button()
# -------------------

# --<ConfirmPage>------
@then(parsers.parse('ページの見出しが「宿泊予約確認」であることを確認する'))
async def step_then(confirm_page):
    # ページインスタンスの引き継ぎ
    confirm_page = ConfirmPage(pytest.new_page)

    await expect(confirm_page.confirm_heading).to_contain_text("宿泊予約確認")

@then(parsers.parse('宿泊予約画面の各項目が「{confirm_validate}」であることを確認する'))
async def step_then(confirm_page, confirm_validate):
    # ページインスタンスの引き継ぎ
    confirm_page = ConfirmPage(pytest.new_page)

    # JSONを辞書に格納
    confirm_validate_dictionaly = json.loads(confirm_validate)
    total_bill_weekday = confirm_validate_dictionaly['予約確認情報_検証']['total_bill_weekday']
    total_bill_holiday = confirm_validate_dictionaly['予約確認情報_検証']['total_bill_holiday']
    reserve_plan_name = confirm_validate_dictionaly['予約確認情報_検証']['reserve_plan_name']
    stay_num = confirm_validate_dictionaly['予約確認情報_検証']['stay_num']
    additional_plan = confirm_validate_dictionaly['予約確認情報_検証']['additional_plan']
    name = confirm_validate_dictionaly['予約確認情報_検証']['name']
    people_num = confirm_validate_dictionaly['予約確認情報_検証']['people_num']
    confirm_contact = confirm_validate_dictionaly['予約確認情報_検証']['confirm_contact']
    comment = confirm_validate_dictionaly['予約確認情報_検証']['comment']

    # 各項目の検証
    confirm_total_bill = calc_holiday_price(total_bill_weekday, total_bill_holiday)
    await expect(confirm_page.total_bill).to_contain_text(confirm_total_bill)
    await expect(confirm_page.plan_name).to_have_text(reserve_plan_name)

    stay_term = await confirm_page.calc_term(stay_num)
    await expect(confirm_page.term).to_have_text(stay_term)
    
    await expect(confirm_page.plans).to_have_text(additional_plan)

    validate_name = name + "様"
    await expect(confirm_page.username).to_have_text(validate_name)

    await expect(confirm_page.contact).to_have_text(confirm_contact)
    await expect(confirm_page.comment).to_have_text(comment)

@then('この内容で予約するボタンを押下する')
async def step_then(confirm_page):
    confirm_page = ConfirmPage(pytest.new_page)
    await confirm_page.click_confirm()
# -------------------

# --<SignUpPage>------
@when('ページの見出しが「会員登録」であることを確認する')
async def step_when(signup_page):
    await expect(signup_page.signup_heading).to_contain_text("会員登録")

@when(parsers.parse('会員登録画面で「{signup_input}」を入力する'))
async def step_when(signup_page, signup_input):

    # JSONを辞書に格納
    signup_input_dictionaly = json.loads(signup_input)
    name = signup_input_dictionaly['会員情報_入力']['name']
    email = signup_input_dictionaly['会員情報_入力']['email']
    password = signup_input_dictionaly['会員情報_入力']['password']
    password_confirm = signup_input_dictionaly['会員情報_入力']['password_confirm']
    rank = signup_input_dictionaly['会員情報_入力']['rank']
    address = signup_input_dictionaly['会員情報_入力']['address']
    phone = signup_input_dictionaly['会員情報_入力']['phone']
    gender = signup_input_dictionaly['会員情報_入力']['gender']
    birthday = signup_input_dictionaly['会員情報_入力']['birthday']
    check_flag = signup_input_dictionaly['会員情報_入力']['check_flag']
    
    # 各入力欄の入力
    await signup_page.fill_email(email)
    await signup_page.fill_password(password)
    await signup_page.fill_password_confirm(password_confirm)
    await signup_page.fill_name(name)
    await signup_page.select_rank(rank)
    await signup_page.fill_address(address)
    await signup_page.fill_phone(phone)
    await signup_page.select_gender(gender)
    await signup_page.fill_birthday(birthday)
    await signup_page.check_notification(check_flag)

@when('登録ボタンを押下する')
async def step_when(signup_page):
    await signup_page.click_signup()
# -------------------


# -----<icon_page>---------------
@when('ページの見出しが「アイコン設定」であることを確認する')
async def step_when(icon_page):
    await expect(icon_page.iconpage_heading).to_contain_text("アイコン設定")


@when(parsers.parse('アイコン画面で「{icon_input}」を入力する'))
async def step_when(icon_page, icon_input):
    #JSONを辞書に読み込み
    icon_page_dictionaly = json.loads(icon_input)
    img_path = icon_page_dictionaly['アイコン情報_入力']['img_path']
    slider_value = icon_page_dictionaly['アイコン情報_入力']['slider_value']
    RGB_value = icon_page_dictionaly['アイコン情報_入力']['RGB_value']

    # 各項目の表示待機
    await icon_page.upload_input.wait_for()
    await icon_page.scaling_input.wait_for()
    await icon_page.color_input.wait_for()

    #入力処理
    await icon_page.upload_img(img_path)
    await icon_page.set_scaling(slider_value)
    await icon_page.fill_color(RGB_value)

@when('確定ボタンを押下する')
async def step_when(icon_page):
    await icon_page.click_confirm()
# -------------------


# -----<共通で使える関数>---------------
async def handle_page(page):
    await page.wait_for_load_state()
    print(await page.title())

def calc_holiday_price(price_weekday,price_holiday) -> str:

    today = datetime.datetime.now()
    tomorrow = today  + datetime.timedelta(days= 1)
    # 翌日の曜日を取得し、土日かどうか判定
    if tomorrow.weekday() >= 5:
        # 休日料金を返却
        return price_holiday
    else:
        # 通常料金を返却
        return price_weekday




