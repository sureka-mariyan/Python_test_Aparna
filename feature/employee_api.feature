Feature: Employee API Testing

  Background:
    Given user prepares the Employee API client

  Scenario: Retrieve employee details using GET
    When user sends GET request for employee ID 1
    Then API response status should be 200
    And employee details should be returned

  Scenario: Create employee using POST
    When user sends POST request to create employee
    Then API response status should be 201
    And created employee details should be validated

  Scenario: Update complete employee using PUT
    When user sends PUT request for employee ID 1
    Then API response status should be 200
    And updated employee details should be validated

  Scenario: Update employee email using PATCH
    When user sends PATCH request for employee ID 1
    Then API response status should be 200
    And partially updated employee details should be validated

  Scenario: Delete employee using DELETE
    When user sends DELETE request for employee ID 1
    Then API response status should be 200
    And delete operation should be successful
