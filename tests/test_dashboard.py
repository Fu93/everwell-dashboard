"""Check rendered summaries, accessible charts and visit decisions on the bundled data."""
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def page():
    root = Path(__file__).resolve().parents[1]
    with sync_playwright() as runtime:
        browser = runtime.chromium.launch()
        tab = browser.new_page(offline=True)
        errors = []
        tab.on("pageerror", lambda error: errors.append(str(error)))
        for path in root.iterdir():
            if path.suffix in {".html", ".css", ".js"}:
                tab.route("https://demo.test/" + path.name,
                          lambda route, *, file=path: route.fulfill(path=file))
        tab.set_default_timeout(4000)
        tab.goto("https://demo.test/index.html")
        yield tab
        browser.close()
        assert not errors


@pytest.mark.parametrize(("client", "days"), [("carlo", 0), ("rosa", 1)])
def test_incomplete_measurements_do_not_become_averages(page, client, days):
    page.click('[data-filter="gap"]')
    page.click(f'[data-id="{client}"]')
    assert page.locator("#d-stats .stat__fig").all_inner_texts() == ["—"] * 5
    assert "%" not in page.inner_text("#d-stats")
    assert f"{days}/3 days" in page.inner_text("#d-stats")
    page.click('[data-range="7"]')
    assert page.locator('#d-charts canvas[aria-label*="insufficient data"]').count() == 4
    page.click("#outcome-form button")
    assert "Data gap" in page.inner_text("#outcome-confirm")
    page.click("#back")
    assert page.inner_text("#t-gap") == "2"


def test_complete_measurements_and_follow_up(page):
    page.click('[data-id="maria"]')
    assert "3/3 days" in page.inner_text("#d-stats")
    assert "%" in page.inner_text("#d-stats")
    page.click("#visit-form button")
    assert "Visit scheduled" in page.inner_text("#d-badges")
    page.check('input[value="followup"]')
    page.click("#outcome-form button")
    assert "Watch" in page.inner_text("#d-badges")
    assert "Visit scheduled" not in page.inner_text("#d-badges")
    page.click("#back")
    assert page.inner_text("#t-high") == "1"
    assert page.inner_text("#t-watch") == "4"
