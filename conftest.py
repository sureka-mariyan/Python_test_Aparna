import pytest
import requests
import urllib3
from playwright.sync_api import sync_playwright
from utils.excel_rewrite import read_excel
from utils.csv_reader import read_csv
from utils.json_reader import read_json
from pages.api_client import ApiClient

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ── Fixture for Excel-driven tests ───────────────────────────────────────────
@pytest.fixture
def test_data(request):
    return request.param

# ── Fixture for CSV-driven tests ─────────────────────────────────────────────
@pytest.fixture
def csv_data(request):
    return request.param

# ── Fixture for JSON-driven tests ────────────────────────────────────────────
@pytest.fixture
def json_data(request):
    return request.param

# ── Fixture for reqres API tests ─────────────────────────────────────────────
@pytest.fixture
def api_client():
    return ApiClient()

# ── Fixture for Employee API tests ───────────────────────────────────────────
# scope="session" means one Playwright instance is shared across ALL scenarios,
# avoiding the overhead of launching/disposing for each individual test.
@pytest.fixture(scope="session")
def api_context():
    with sync_playwright() as p:
        request = p.request.new_context(
            base_url="https://jsonplaceholder.typicode.com",
            ignore_https_errors=True,
            extra_http_headers={
                "Content-Type": "application/json",
                "Accept": "application/json"
            }
        )
        yield request
        request.dispose()


