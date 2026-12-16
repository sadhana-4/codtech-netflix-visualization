"""Optional browser checks: pip install playwright; python -m playwright install chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch()
    context = browser.new_context(offline=True)
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(Path(__file__).with_name("dashboard.html").resolve().as_uri())
    def count(id):
        return int(page.locator("#" + id).inner_text().replace(",", ""))
    assert [count(x) for x in ("total","movies","tv")] == [7787,5377,2410]
    assert page.locator("#countries .bar").first.inner_text().splitlines() == ["United States","3,297"]
    assert page.locator("#rows tr").count() == 10
    page.locator("#next").click()
    assert page.locator("#pageLabel").inner_text().startswith("Page 2 ")
    page.locator("#country").select_option("India")
    assert count("total") == 990
    assert page.locator("#pageLabel").inner_text().startswith("Page 1 ")
    page.locator("#search").fill("no_matching_title_xyz")
    assert count("total") == 0 and page.locator("#next").is_disabled()
    page.locator("#reset").click()
    page.locator("#type").select_option("TV Show")
    assert count("total") == 2410 and count("movies") == 0
    page.locator("#year").select_option("2020")
    assert 0 < count("total") < 2410
    assert not errors, errors
    browser.close()
print("Offline browser checks passed: KPIs, country/year/type/search filters, charts, reset, pagination.")
