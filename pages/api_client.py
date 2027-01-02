import requests
import urllib3
import time

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

BASE_URL = "https://reqres.in/api"


class ApiClient:

    def __init__(self):
        self.response = None
        self.response_time = None
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.session.verify = False

    # ── Helper: timed request ─────────────────────────────────────────────
    def _send(self, method, url, **kwargs):
        start = time.time()
        self.response = self.session.request(method, url, **kwargs)
        self.response_time = (time.time() - start) * 1000
        return self.response

    # ── GET ──────────────────────────────────────────────────────────────
    def get_user(self, user_id):
        return self._send("GET", f"{self.base_url}/users/{user_id}")

    def get_all_users(self, page):
        return self._send("GET", f"{self.base_url}/users", params={"page": page})

    def get_resource(self, resource_id):
        return self._send("GET", f"{self.base_url}/unknown/{resource_id}")

    def get_all_resources(self):
        return self._send("GET", f"{self.base_url}/unknown")

    # ── POST ─────────────────────────────────────────────────────────────
    def create_user(self, name, job):
        return self._send("POST", f"{self.base_url}/users", json={"name": name, "job": job})

    def register_user(self, email, password):
        return self._send("POST", f"{self.base_url}/register", json={"email": email, "password": password})

    def register_user_missing_password(self, email):
        return self._send("POST", f"{self.base_url}/register", json={"email": email})

    def login_user(self, email, password):
        return self._send("POST", f"{self.base_url}/login", json={"email": email, "password": password})

    def login_user_missing_password(self, email):
        return self._send("POST", f"{self.base_url}/login", json={"email": email})

    # ── PUT ──────────────────────────────────────────────────────────────
    def update_user_put(self, user_id, name, job):
        return self._send("PUT", f"{self.base_url}/users/{user_id}", json={"name": name, "job": job})

    # ── PATCH ────────────────────────────────────────────────────────────
    def update_user_patch(self, user_id, job):
        return self._send("PATCH", f"{self.base_url}/users/{user_id}", json={"job": job})

    # ── DELETE ───────────────────────────────────────────────────────────
    def delete_user(self, user_id):
        return self._send("DELETE", f"{self.base_url}/users/{user_id}")

    # ── Assertions: Status ────────────────────────────────────────────────
    def assert_status_code(self, expected_code):
        actual = self.response.status_code
        assert actual == int(expected_code), (
            f"Expected status {expected_code}, got {actual}. Response: {self.response.text}")

    # ── Assertions: Body Fields ───────────────────────────────────────────
    def assert_field_equals(self, field, expected_value):
        body = self.response.json()
        if field in body:
            actual = body.get(field)
        elif "data" in body and field in body["data"]:
            actual = body["data"].get(field)
        else:
            actual = None
        assert str(actual) == str(expected_value), (
            f"Expected '{field}'='{expected_value}', got '{actual}'. Response: {body}")

    def assert_field_exists(self, field):
        body = self.response.json()
        exists = field in body or ("data" in body and field in body.get("data", {}))
        assert exists, f"Field '{field}' not found. Response: {body}"

    def assert_field_not_empty(self, field):
        body = self.response.json()
        if field in body:
            actual = body.get(field)
        elif "data" in body and field in body["data"]:
            actual = body["data"].get(field)
        else:
            actual = None
        assert actual not in (None, "", [], {}), (
            f"Field '{field}' is empty. Response: {body}")

    def assert_body_is_empty(self):
        assert self.response.text.strip() in ("", "{}"), (
            f"Expected empty body, got: {self.response.text}")

    def assert_list_is_not_empty(self, field):
        body = self.response.json()
        actual = body.get(field, [])
        assert isinstance(actual, list) and len(actual) > 0, (
            f"Expected '{field}' to be non-empty list, got: {actual}")

    def assert_total_count(self, field, expected_count):
        body = self.response.json()
        actual = body.get(field)
        assert str(actual) == str(expected_count), (
            f"Expected '{field}'='{expected_count}', got '{actual}'. Response: {body}")

    def assert_error_message(self, expected_message):
        body = self.response.json()
        actual = body.get("error", "")
        assert actual == expected_message, (
            f"Expected error='{expected_message}', got '{actual}'. Response: {body}")

    # ── Assertions: Response Time ─────────────────────────────────────────
    def assert_response_time_under(self, max_ms):
        assert self.response_time <= int(max_ms), (
            f"Response time {self.response_time:.0f}ms exceeded limit of {max_ms}ms")

    # ── Assertions: Headers ───────────────────────────────────────────────
    def assert_content_type(self, expected_content_type):
        actual = self.response.headers.get("Content-Type", "")
        assert expected_content_type in actual, (
            f"Expected Content-Type='{expected_content_type}', got '{actual}'")

    def assert_header_exists(self, header_name):
        assert header_name in self.response.headers, (
            f"Header '{header_name}' not found. Headers: {dict(self.response.headers)}")


