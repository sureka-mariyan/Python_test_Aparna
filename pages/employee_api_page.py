import json

from playwright.sync_api import sync_playwright

BASE_URL = "https://jsonplaceholder.typicode.com"


class EmployeeAPIPage:
    """
    Page Object for the Employee API using Playwright's APIRequestContext.
    Uses jsonplaceholder.typicode.com as the backend —
    a free, stable, no-auth REST API that mirrors a real employee/user resource.

    Endpoints used:
        GET    /users/{id}      -> Retrieve one employee
        POST   /users           -> Create a new employee
        PUT    /users/{id}      -> Replace full employee record
        PATCH  /users/{id}      -> Partially update employee record
        DELETE /users/{id}      -> Delete employee

    NOTE:
        Playwright's APIRequestContext is passed as api_context from conftest.
        Since base_url is set on the context, all calls use relative paths.
        Response object is Playwright's APIResponse:
            .status      -> int  (HTTP status code)
            .ok          -> bool (True if 200-299)
            .json()      -> dict (parsed JSON body)
            .text()      -> str  (raw response body as string)
    """

    def __init__(self, api_context):
        self.context = api_context    # Playwright APIRequestContext
        self.response = None          # stores latest Playwright APIResponse

    # ── GET ──────────────────────────────────────────────────────────────────

    def get_employee(self, employee_id):
        """Retrieve a single employee by ID."""
        self.response = self.context.get(f"/users/{employee_id}")
        return self.response

    # ── POST ─────────────────────────────────────────────────────────────────

    def create_employee(self, employee_data: dict):
        """Create a new employee record."""
        self.response = self.context.post(
            "/users",
            data=json.dumps(employee_data)
        )
        return self.response

    # ── PUT ──────────────────────────────────────────────────────────────────

    def update_employee(self, employee_id, employee_data: dict):
        """Full replacement of an employee record."""
        self.response = self.context.put(
            f"/users/{employee_id}",
            data=json.dumps(employee_data)
        )
        return self.response

    # ── PATCH ────────────────────────────────────────────────────────────────

    def partial_update_employee(self, employee_id, employee_data: dict):
        """Partial update of an employee record (e.g. only email)."""
        self.response = self.context.patch(
            f"/users/{employee_id}",
            data=json.dumps(employee_data)
        )
        return self.response

    # ── DELETE ───────────────────────────────────────────────────────────────

    def delete_employee(self, employee_id):
        """Delete an employee record."""
        self.response = self.context.delete(f"/users/{employee_id}")
        return self.response

