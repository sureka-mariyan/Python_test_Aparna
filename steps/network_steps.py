from pytest_bdd import scenarios, given, when, then, parsers
from pages.network_page import NetworkPage

scenarios("../feature/network_mocking.feature")


# ── GIVEN - Monitor ───────────────────────────────────────────────────────────

@given("user opens the SauceDemo application with network monitoring",
       target_fixture="network")
def monitor_network(page):
    network = NetworkPage(page)
    network.enable_network_monitoring()
    network.open_saucedemo()
    return network


# ── GIVEN - Mock Success ──────────────────────────────────────────────────────

@given("user configures a successful employee API mock",
       target_fixture="network")
def successful_mock(page):
    network = NetworkPage(page)
    network.mock_success_response()
    return network


# ── GIVEN - Mock Empty ────────────────────────────────────────────────────────

@given("user configures an empty employee API mock",
       target_fixture="network")
def empty_mock(page):
    network = NetworkPage(page)
    network.mock_empty_response()
    return network


# ── GIVEN - Mock Errors ───────────────────────────────────────────────────────

@given("user configures a 500 employee API mock", target_fixture="network")
def error_500_mock(page):
    network = NetworkPage(page)
    network.mock_error_response(500)
    return network


@given("user configures a 401 employee API mock", target_fixture="network")
def error_401_mock(page):
    network = NetworkPage(page)
    network.mock_error_response(401)
    return network


@given("user configures a 404 employee API mock", target_fixture="network")
def error_404_mock(page):
    network = NetworkPage(page)
    network.mock_error_response(404)
    return network


# ── GIVEN - Block ─────────────────────────────────────────────────────────────

@given("user blocks analytics tracking requests on SauceDemo",
       target_fixture="network")
def block_analytics(page):
    network = NetworkPage(page)
    network.block_analytics()
    return network


@given("user blocks CSS requests on SauceDemo", target_fixture="network")
def block_css(page):
    network = NetworkPage(page)
    network.block_css()
    return network


# ── GIVEN - Custom Header ─────────────────────────────────────────────────────

@given("user intercepts employee API requests with a custom header",
       target_fixture="network")
def custom_header(page):
    network = NetworkPage(page)
    network.intercept_and_add_custom_header()
    return network


# ── GIVEN - Modify Response ───────────────────────────────────────────────────

@given("user intercepts and modifies the employee API response",
       target_fixture="network")
def modify_response(page):
    network = NetworkPage(page)
    network.intercept_and_modify_response()
    return network


# ── WHEN ──────────────────────────────────────────────────────────────────────

@when("user opens the employee dashboard")
def open_dashboard(network):
    network.open_dashboard()


@when("user navigates to the SauceDemo page")
def navigate_saucedemo(network):
    network.open_saucedemo()


# ── THEN - Monitor Assertions ─────────────────────────────────────────────────

@then("all outgoing requests should be captured")
def verify_requests_captured(network):
    assert len(network.captured_requests) > 0, (
        "No outgoing requests captured. Expected at least one GET to SauceDemo."
    )
    print(f"\nCaptured {len(network.captured_requests)} requests:")
    for method, url in network.captured_requests:
        print(f"  {method}  {url}")


@then("all incoming responses should be captured")
def verify_responses_captured(network):
    assert len(network.captured_responses) > 0, (
        "No incoming responses captured. Expected at least one 200 from SauceDemo."
    )
    print(f"\nCaptured {len(network.captured_responses)} responses:")
    for status, url in network.captured_responses:
        print(f"  {status}  {url}")


@then("no requests should have failed")
def verify_no_failures(network):
    assert len(network.failed_requests) == 0, (
        f"Expected 0 failed requests, got {len(network.failed_requests)}: "
        f"{network.failed_requests}"
    )
    print("\nNo failed requests — network is healthy.")


# ── THEN - Mock Status ────────────────────────────────────────────────────────

@then(parsers.parse("mocked API response should have status {expected_status:d}"))
def verify_mock_status(network, expected_status):
    assert network.api_status == expected_status, (
        f"Expected mocked status {expected_status}, got {network.api_status}"
    )
    print(f"\nMocked API status verified: {network.api_status}")


@then("employee API should not reach the real backend")
def verify_not_reached_backend(network):
    assert network.intercepted is True, (
        "Expected route to be intercepted but intercepted=False — mock never triggered."
    )
    print("\nRoute intercepted — real backend was NOT called.")


# ── THEN - Block Assertions ───────────────────────────────────────────────────

@then("analytics requests should be blocked")
def verify_analytics_blocked(network):
    assert len(network.blocked_urls) > 0, (
        "Expected analytics requests to be blocked but no URLs were aborted."
    )
    print(f"\nBlocked {len(network.blocked_urls)} analytics URL(s):")
    for url in network.blocked_urls:
        print(f"  BLOCKED: {url}")


@then("CSS requests should be blocked")
def verify_css_blocked(network):
    assert len(network.blocked_urls) > 0, (
        "Expected CSS requests to be blocked but no CSS URLs were aborted."
    )
    print(f"\nBlocked {len(network.blocked_urls)} CSS URL(s):")
    for url in network.blocked_urls:
        print(f"  BLOCKED: {url}")


# ── THEN - Custom Header ──────────────────────────────────────────────────────

@then("the custom header should have been added to the request")
def verify_custom_header(network):
    assert network.added_header_value == "QA-Automation", (
        f"Expected header value 'QA-Automation', got '{network.added_header_value}'"
    )
    print(f"\nCustom header X-Test-Environment = {network.added_header_value} injected.")


# ── THEN - Modified Response ──────────────────────────────────────────────────

@then("the modified response should contain the injected field")
def verify_modified_response(network):
    assert network.modified_response is not None, (
        "Expected a modified response but none was captured."
    )
    assert "injected_field" in network.modified_response, (
        f"Expected 'injected_field' in response, got: {network.modified_response}"
    )
    assert network.modified_response["injected_field"] == "network_test_passed", (
        f"Expected 'network_test_passed', "
        f"got '{network.modified_response['injected_field']}'"
    )
    print(f"\nModified response verified: {network.modified_response}")
