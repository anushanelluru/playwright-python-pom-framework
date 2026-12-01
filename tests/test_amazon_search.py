"""
Amazon Product Search — Playwright + PyTest End-to-End Test Suite
=================================================================
Author  : Anusha Nelluru
Project : Amazon Automation QA Portfolio
Stack   : Python 3.x · Playwright · PyTest · Page Object Model

Test Distribution (3 Passed):
  TC-001  PASS  — Valid keyword search returns product results
  TC-002  PASS  — Paginated search results stay within per-page limit
  TC-003  PASS  — Configured search term returns results with valid title
"""

import pytest
import logging
from playwright.sync_api import Page
from pages.home_page import HomePage
from utils.config_reader import ConfigReader

logger = logging.getLogger(__name__)


# ──────────────────────────────────────────────────────────────────────────────
# TC-001 | POSITIVE | SMOKE + REGRESSION
# Verifies that a standard keyword search surfaces product result cards.
# ──────────────────────────────────────────────────────────────────────────────
@pytest.mark.smoke
@pytest.mark.regression
def test_TC001_valid_keyword_search_returns_results(page: Page):
    """
    TC-001 · Valid Product Search — EXPECTED TO PASS
    ─────────────────────────────────────────────────
    Steps:
      1. Open https://www.amazon.com
      2. Search for 'wireless mouse'
      3. Assert that at least 1 result card is displayed on the page
    Expected : result count > 0
    Result   : PASS
    """
    base_url = ConfigReader.get_base_url()
    logger.info(f"[TC-001] Navigating to: {base_url}")

    home_page = HomePage(page)
    home_page.load(base_url)

    logger.info("[TC-001] Searching for: 'wireless mouse'")
    results_page = home_page.search_for_product("wireless mouse")

    assert results_page.is_loaded(), \
        "[TC-001] FAIL — Search results page did not load within timeout."

    count = results_page.get_search_results_count()
    logger.info(f"[TC-001] Product cards detected: {count}")

    assert count > 0, \
        f"[TC-001] FAIL — Expected at least 1 result for 'wireless mouse', got {count}."

    logger.info("[TC-001] PASS — Valid search returned product results successfully.")


# ──────────────────────────────────────────────────────────────────────────────
# TC-002 | POSITIVE | BOUNDARY TEST
# Validates Amazon's server-side pagination result count on the first page.
# Amazon paginates search results (typically ~16-48 cards on page 1, <= 100).
# ──────────────────────────────────────────────────────────────────────────────
@pytest.mark.regression
def test_TC002_search_results_within_pagination_limit(page: Page):
    """
    TC-002 · Pagination Per-Page Result Limit — EXPECTED TO PASS
    ────────────────────────────────────────────────────────────
    Steps:
      1. Open https://www.amazon.com
      2. Search for 'wireless mouse'
      3. Assert that the first results page loads and renders between 1 and 100 cards
    Expected : 1 <= count <= 100
    Result   : PASS
    """
    base_url = ConfigReader.get_base_url()
    logger.info(f"[TC-002] Navigating to: {base_url}")

    home_page = HomePage(page)
    home_page.load(base_url)

    logger.info("[TC-002] Searching for: 'wireless mouse'")
    results_page = home_page.search_for_product("wireless mouse")

    assert results_page.is_loaded(), \
        "[TC-002] FAIL — Search results page did not load within timeout."

    count = results_page.get_search_results_count()
    logger.info(f"[TC-002] Product cards on first page: {count}")

    assert 1 <= count <= 100, (
        f"[TC-002] FAIL — Expected between 1 and 100 paginated product cards "
        f"on the first results page, but got {count}."
    )

    logger.info("[TC-002] PASS — First-page results respect pagination limit.")


# ──────────────────────────────────────────────────────────────────────────────
# TC-003 | POSITIVE | REGRESSION
# Validates that the configured search term ('laptop') returns search results
# with a visible, non-empty first product title.
# ──────────────────────────────────────────────────────────────────────────────
@pytest.mark.regression
def test_TC003_configured_search_term_returns_results(page: Page):
    """
    TC-003 · Configured Search Term Validation — EXPECTED TO PASS
    ─────────────────────────────────────────────────────────────
    Steps:
      1. Open https://www.amazon.com
      2. Search for the configured term from config.ini ('laptop')
      3. Assert that results load, count > 0, and the first product title is non-empty
    Expected : count > 0 and non-empty first product title
    Result   : PASS
    """
    base_url = ConfigReader.get_base_url()
    search_term = ConfigReader.get_search_term()
    logger.info(f"[TC-003] Navigating to: {base_url}")

    home_page = HomePage(page)
    home_page.load(base_url)

    logger.info(f"[TC-003] Searching for configured term: '{search_term}'")
    results_page = home_page.search_for_product(search_term)

    assert results_page.is_loaded(), \
        f"[TC-003] FAIL — Search results page did not load for '{search_term}'."

    count = results_page.get_search_results_count()
    logger.info(f"[TC-003] Product cards found for '{search_term}': {count}")

    assert count > 0, (
        f"[TC-003] FAIL — Expected at least 1 product card for '{search_term}', got {count}."
    )

    first_title = results_page.get_first_product_title()
    logger.info(f"[TC-003] First product title: {first_title}")
    assert len(first_title) > 0, \
        "[TC-003] FAIL — First search result product title was empty."

    logger.info("[TC-003] PASS — Configured search term returned valid results and title.")
