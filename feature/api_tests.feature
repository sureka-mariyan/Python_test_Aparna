Feature: API Testing using ReqRes

  # ── GET User ─────────────────────────────────────────────────────────────

  @api @get
  Scenario: GET a single user - verify status and fields
  Given I send a GET request to retrieve user "2"
  Then the response status code should be "200"
  And the response field "email" should equal "janet.weaver@reqres.in"
  And the response field "first_name" should equal "Janet"
  And the response field "last_name" should equal "Weaver"
  And the response field "id" should exist
  And the response field "avatar" should not be empty
  And the response header "Content-Type" should exist
  And the response content type should contain "application/json"
  And the response time should be under "5000" ms

  @api @get
  Scenario: GET a user that does not exist - verify 404
  Given I send a GET request to retrieve user "23"
  Then the response status code should be "404"

  # ── GET List Users ───────────────────────────────────────────────────────

  @api @get
  Scenario: GET list of users on page 1
  Given I send a GET request to list users on page "1"
  Then the response status code should be "200"
  And the response list field "data" should not be empty
  And the response field "page" should equal "1"
  And the response field "total" should equal "12"
  And the response time should be under "5000" ms

  @api @get
  Scenario: GET list of users on page 2
  Given I send a GET request to list users on page "2"
  Then the response status code should be "200"
  And the response list field "data" should not be empty
  And the response field "page" should equal "2"

  # ── GET Resource ─────────────────────────────────────────────────────────

  @api @get
  Scenario: GET a single resource
  Given I send a GET request to retrieve resource "2"
  Then the response status code should be "200"
  And the response field "name" should equal "fuchsia rose"
  And the response field "year" should equal "2001"
  And the response field "id" should exist

  @api @get
  Scenario: GET list of all resources
  Given I send a GET request to list all resources
  Then the response status code should be "200"
  And the response list field "data" should not be empty

  # ── POST Create User ─────────────────────────────────────────────────────

  @api @post
  Scenario: POST create a new user - verify status and all fields
  Given I send a POST request to create a user with name "Aparna" and job "QA Engineer"
  Then the response status code should be "201"
  And the response field "name" should equal "Aparna"
  And the response field "job" should equal "QA Engineer"
  And the response field "id" should exist
  And the response field "createdAt" should exist
  And the response field "id" should not be empty
  And the response content type should contain "application/json"
  And the response time should be under "5000" ms

  # ── PUT Update User ───────────────────────────────────────────────────────

  @api @put
  Scenario: PUT update a user - verify all updated fields
  Given I send a PUT request to update user "2" with name "Aparna" and job "Senior QA"
  Then the response status code should be "200"
  And the response field "name" should equal "Aparna"
  And the response field "job" should equal "Senior QA"
  And the response field "updatedAt" should exist
  And the response field "updatedAt" should not be empty
  And the response time should be under "5000" ms

  # ── PATCH Update User ─────────────────────────────────────────────────────

  @api @patch
  Scenario: PATCH update a user job only
  Given I send a PATCH request to update user "2" with job "Lead QA"
  Then the response status code should be "200"
  And the response field "job" should equal "Lead QA"
  And the response field "updatedAt" should exist
  And the response time should be under "5000" ms

  # ── DELETE User ───────────────────────────────────────────────────────────

  @api @delete
  Scenario: DELETE a user - verify 204 and empty body
  Given I send a DELETE request to delete user "2"
  Then the response status code should be "204"
  And the response body should be empty
  And the response time should be under "5000" ms

  # ── POST Register ─────────────────────────────────────────────────────────

  @api @post
  Scenario: POST register a user successfully - verify token
  Given I send a POST request to register with email "eve.holt@reqres.in" and password "pistol"
  Then the response status code should be "200"
  And the response field "token" should exist
  And the response field "token" should not be empty
  And the response content type should contain "application/json"

  @api @post @negative
  Scenario: POST register with missing password - verify error
  Given I send a POST request to register with missing password for email "sydney@fife.com"
  Then the response status code should be "400"
  And the response error message should be "Missing password"

  # ── POST Login ────────────────────────────────────────────────────────────

  @api @post
  Scenario: POST login successfully - verify token
  Given I send a POST request to login with email "eve.holt@reqres.in" and password "cityslicka"
  Then the response status code should be "200"
  And the response field "token" should exist
  And the response field "token" should not be empty
  And the response time should be under "5000" ms

  @api @post @negative
  Scenario: POST login with missing password - verify error
  Given I send a POST request to login with missing password for email "peter@klaven.com"
  Then the response status code should be "400"
  And the response error message should be "Missing password"

