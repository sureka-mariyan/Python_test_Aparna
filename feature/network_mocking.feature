Feature: Employee Dashboard Network Testing

  # ── Monitor ──────────────────────────────────────────────────────────────

  @network @monitor
  Scenario: Monitor all network requests on SauceDemo
    Given user opens the SauceDemo application with network monitoring
    Then all outgoing requests should be captured
    And all incoming responses should be captured
    And no requests should have failed

  # ── Mock Success ─────────────────────────────────────────────────────────

  @network @mock
  Scenario: Mock a successful API response
    Given user configures a successful employee API mock
    When user opens the employee dashboard
    Then mocked API response should have status 200
    And employee API should not reach the real backend

  # ── Mock Empty ───────────────────────────────────────────────────────────

  @network @mock
  Scenario: Mock an empty employee API response
    Given user configures an empty employee API mock
    When user opens the employee dashboard
    Then mocked API response should have status 200
    And employee API should not reach the real backend

  # ── Mock Error Responses ─────────────────────────────────────────────────

  @network @mock @negative
  Scenario: Mock a 500 server error response
    Given user configures a 500 employee API mock
    When user opens the employee dashboard
    Then mocked API response should have status 500

  @network @mock @negative
  Scenario: Mock a 401 unauthorized response
    Given user configures a 401 employee API mock
    When user opens the employee dashboard
    Then mocked API response should have status 401

  @network @mock @negative
  Scenario: Mock a 404 not found response
    Given user configures a 404 employee API mock
    When user opens the employee dashboard
    Then mocked API response should have status 404

  # ── Block Request ─────────────────────────────────────────────────────────

  @network @block
  Scenario: Block analytics tracking requests
    Given user blocks analytics tracking requests on SauceDemo
    When user navigates to the SauceDemo page
    Then analytics requests should be blocked

  @network @block
  Scenario: Block CSS stylesheet requests
    Given user blocks CSS requests on SauceDemo
    When user navigates to the SauceDemo page
    Then CSS requests should be blocked

  # ── Modify Request Headers ────────────────────────────────────────────────

  @network @intercept
  Scenario: Add custom header to intercepted request
    Given user intercepts employee API requests with a custom header
    When user opens the employee dashboard
    Then the custom header should have been added to the request

  # ── Modify API Response ───────────────────────────────────────────────────

  @network @mock
  Scenario: Modify API response by injecting extra field
    Given user intercepts and modifies the employee API response
    When user opens the employee dashboard
    Then the modified response should contain the injected field
