"""RPS-001 in a real browser: one round with the real rules, then a replay."""

import pytest
from playwright.sync_api import Page, expect

import app as web

pytestmark = pytest.mark.e2e


def test_round_and_replay_in_real_browser(page: Page, live_server, monkeypatch):
    """Rock vs scissors wins; a second click starts a new, independent round."""
    # Fix only the computer's random choice; real rules and real HTTP.
    monkeypatch.setattr(web.random, "choice", lambda _moves: "scissors")
    page.goto(live_server)

    page.get_by_role("button", name="Rock", exact=True).click()
    expect(page.locator('[data-outcome="win"]')).to_be_visible()
    expect(page.get_by_text("You win!")).to_be_visible()
    expect(page.get_by_text("You chose", exact=True)).to_be_visible()
    expect(page.get_by_text("Computer chose", exact=True)).to_be_visible()

    page.get_by_role("button", name="Scissors", exact=True).click()
    expect(page.locator('[data-outcome="tie"]')).to_be_visible()
    expect(page.locator('[data-outcome="win"]')).to_have_count(0)
