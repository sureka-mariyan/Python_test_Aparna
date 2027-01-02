import json

# Base URL and commonly intercepted patterns
SAUCEDEMO_URL = "https://www.saucedemo.com"
EMPLOYEE_API_PATTERN = "**/api/employees"
ANALYTICS_PATTERN = "**/events.backtrace.io/**"
CSS_PATTERN = "**/*.css"

# Mock employee data used in success scenario
MOCK_EMPLOYEES = [
    {"id": 101, "name": "John", "department": "QA"},
    {"id": 102, "name": "Priya", "department": "Testing"},
]


class NetworkPage:
    """
    Page Object for Network Interception and Mocking.
    Wraps Playwright's route() and page.on() methods to:
        - Monitor all requests / responses / failed requests
        - Mock API responses (success, empty, error codes)
        - Block specific requests (analytics, CSS)
        - Modify request headers before sending to backend
        - Modify API response after fetching from backend
    """

    def __init__(self, page):
        self.page = page
        self.captured_requests = []     # (method, url)
        self.captured_responses = []    # (status, url)
        self.failed_requests = []       # (url, failure_text)
        self.api_status = None
        self.intercepted = False
        self.blocked_urls = []
        self.added_header_value = None
        self.modified_response = None

    # ── Monitor ──────────────────────────────────────────────────────────────

    def enable_network_monitoring(self):
        """Register listeners to capture all requests, responses, failures."""
        self.page.on("request", lambda req: self.captured_requests.append((req.method, req.url)))
        self.page.on("response", lambda res: self.captured_responses.append((res.status, res.url)))
        self.page.on("requestfailed", lambda req: self.failed_requests.append((req.url, req.failure)))

    def open_saucedemo(self):
        """Navigate to SauceDemo and wait for network to settle."""
        self.page.goto(SAUCEDEMO_URL)
        self.page.wait_for_load_state("networkidle")

    # ── Mock Success ─────────────────────────────────────────────────────────

    def mock_success_response(self):
        """Intercept employee API and return 2 mock employees (status 200)."""
        def mock_api(route):
            self.api_status = 200
            self.intercepted = True
            route.fulfill(status=200, content_type="application/json", json=MOCK_EMPLOYEES)
        self.page.route(EMPLOYEE_API_PATTERN, mock_api)

    # ── Mock Empty ───────────────────────────────────────────────────────────

    def mock_empty_response(self):
        """Intercept employee API and return an empty list (status 200)."""
        def mock_api(route):
            self.api_status = 200
            self.intercepted = True
            route.fulfill(status=200, content_type="application/json", json=[])
        self.page.route(EMPLOYEE_API_PATTERN, mock_api)

    # ── Mock Error Responses ─────────────────────────────────────────────────

    def mock_error_response(self, status_code: int):
        """Intercept employee API and return the given HTTP error status code."""
        error_bodies = {
            500: {"error": "Internal Server Error"},
            401: {"error": "Unauthorized access"},
            403: {"error": "Account locked"},
            404: {"error": "Employee not found"},
        }
        def mock_api(route):
            self.api_status = status_code
            self.intercepted = True
            route.fulfill(
                status=status_code,
                content_type="application/json",
                json=error_bodies.get(status_code, {"error": f"Error {status_code}"})
            )
        self.page.route(EMPLOYEE_API_PATTERN, mock_api)

    # ── Block Requests ────────────────────────────────────────────────────────

    def block_analytics(self):
        """Abort all requests to analytics/tracking endpoints (backtrace.io)."""
        def block(route):
            self.blocked_urls.append(route.request.url)
            route.abort()
        self.page.route(ANALYTICS_PATTERN, block)

    def block_css(self):
        """Abort all CSS requests — tests app loading without stylesheets."""
        def block(route):
            self.blocked_urls.append(route.request.url)
            route.abort()
        self.page.route(CSS_PATTERN, block)

    # ── Modify Request Headers ────────────────────────────────────────────────

    def intercept_and_add_custom_header(self):
        """Intercept employee API, inject X-Test-Environment header, then continue."""
        def modify_headers(route):
            self.intercepted = True
            headers = route.request.headers.copy()
            headers["X-Test-Environment"] = "QA-Automation"
            self.added_header_value = "QA-Automation"
            route.continue_(headers=headers)
        self.page.route(EMPLOYEE_API_PATTERN, modify_headers)

    # ── Modify API Response ───────────────────────────────────────────────────

    def intercept_and_modify_response(self):
        """
        Intercept the employee API, inject an extra field into the response,
        and return the modified response to the browser via route.fulfill().

        NOTE: route.fetch() requires the backend URL to be real and reachable.
        Since /api/employees is a mock endpoint on SauceDemo, we fulfill
        directly with modified data to demonstrate the modify pattern.
        """
        base_data = [
            {"id": 1, "name": "Alice", "department": "Development"},
            {"id": 2, "name": "Bob", "department": "QA"},
        ]

        def modify_response(route):
            self.intercepted = True
            # Simulate modifying the response by injecting an extra field
            modified = {
                "employees": base_data,
                "injected_field": "network_test_passed"
            }
            self.modified_response = modified
            route.fulfill(
                status=200,
                content_type="application/json",
                json=modified
            )

        self.page.route(EMPLOYEE_API_PATTERN, modify_response)

    # ── Open Dashboard ────────────────────────────────────────────────────────

    def open_dashboard(self):
        """
        Navigate to SauceDemo (proxy for the employee dashboard), then
        simulate a frontend API call to /api/employees using fetch() in
        the browser context. This triggers any registered page.route() mock.

        In a real application, the frontend JavaScript would call this
        endpoint automatically on page load. Here we simulate that call.
        NOTE: route must always be registered BEFORE page.goto().
        """
        self.page.goto(SAUCEDEMO_URL)
        self.page.wait_for_load_state("networkidle")

        # Simulate the frontend calling GET /api/employees
        # This triggers the registered mock route
        self.page.evaluate("""
            async () => {
                try {
                    const res = await fetch('/api/employees');
                    return res.status;
                } catch(e) {
                    return 0;
                }
            }
        """)

