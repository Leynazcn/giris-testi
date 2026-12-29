from playwright.sync_api import expect
def test_sayfada_dogruyu_giris(page):
    page.goto("http://127.0.0.1:5000")
    page.get_by_placeholder("kullanıcı adı").fill("aleyna")
    page.get_by_placeholder("Şifre").fill("1234")
    page.get_by_role("button").click()
    expect(page.locator("p")).to_have_text("başarılı")
    page.wait_for_timeout(5000)

def test_sayfada_yanlis_giris(page):
    page.goto("http://127.0.0.1:5000")
    page.get_by_placeholder("kullanıcı adı").fill("aleyna")
    page.get_by_placeholder("Şifre").fill("5678")
    page.get_by_role("button").click()
    expect(page.locator("p")).to_have_text("hatalı")
    page.wait_for_timeout(5000)