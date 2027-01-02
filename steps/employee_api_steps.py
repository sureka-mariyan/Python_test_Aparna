from pytest_bdd import scenarios, given, when, then

from pages.employee_api_page import EmployeeAPIPage


scenarios("../feature/employee_api.feature")


# -----------------------------
# GIVEN - API Client
# -----------------------------

@given("user prepares the Employee API client", target_fixture="prepare_api_client")
def prepare_api_client(api_context):
    """
    Creates and returns a fresh EmployeeAPIPage instance.
    By using target_fixture="prepare_api_client", pytest-bdd exposes
    the returned object as a fixture named 'prepare_api_client'
    so all subsequent WHEN/THEN steps in the same scenario can use it.
    """
    return EmployeeAPIPage(api_context)


# -----------------------------
# WHEN - GET
# -----------------------------

@when("user sends GET request for employee ID 1")
def send_get_request(prepare_api_client):
    prepare_api_client.get_employee(1)


# -----------------------------
# WHEN - POST
# -----------------------------

@when("user sends POST request to create employee")
def send_post_request(prepare_api_client):
    employee_data = {
        "name": "John",
        "username": "john123",
        "email": "john@test.com"
    }
    prepare_api_client.create_employee(employee_data)


# -----------------------------
# WHEN - PUT
# -----------------------------

@when("user sends PUT request for employee ID 1")
def send_put_request(prepare_api_client):
    employee_data = {
        "name": "John Smith",
        "username": "johnsmith",
        "email": "johnsmith@test.com",
        "phone": "9876543210",
        "website": "johnsmith.com"
    }
    prepare_api_client.update_employee(1, employee_data)


# -----------------------------
# WHEN - PATCH
# -----------------------------

@when("user sends PATCH request for employee ID 1")
def send_patch_request(prepare_api_client):
    employee_data = {
        "email": "johnnew@test.com"
    }
    prepare_api_client.partial_update_employee(1, employee_data)


# -----------------------------
# WHEN - DELETE
# -----------------------------

@when("user sends DELETE request for employee ID 1")
def send_delete_request(prepare_api_client):
    prepare_api_client.delete_employee(1)


# -----------------------------
# THEN - STATUS VALIDATION
# -----------------------------

@then("API response status should be 200")
def validate_status_200(prepare_api_client):
    assert prepare_api_client.response.status == 200, (
        f"Expected 200, got {prepare_api_client.response.status}. "
        f"Response: {prepare_api_client.response.text()}"
    )


@then("API response status should be 201")
def validate_status_201(prepare_api_client):
    assert prepare_api_client.response.status == 201, (
        f"Expected 201, got {prepare_api_client.response.status}. "
        f"Response: {prepare_api_client.response.text()}"
    )


# -----------------------------
# THEN - GET VALIDATION
# -----------------------------

@then("employee details should be returned")
def validate_employee_details(prepare_api_client):
    response_data = prepare_api_client.response.json()

    assert response_data["id"] == 1
    assert response_data["name"] != ""
    assert response_data["email"] != ""

    print("\nEmployee Details:", response_data)


# -----------------------------
# THEN - POST VALIDATION
# -----------------------------

@then("created employee details should be validated")
def validate_created_employee(prepare_api_client):
    response_data = prepare_api_client.response.json()

    assert response_data["name"] == "John"
    assert response_data["username"] == "john123"
    assert response_data["email"] == "john@test.com"
    assert "id" in response_data

    print("\nCreated Employee:", response_data)


# -----------------------------
# THEN - PUT VALIDATION
# -----------------------------

@then("updated employee details should be validated")
def validate_updated_employee(prepare_api_client):
    response_data = prepare_api_client.response.json()

    assert response_data["name"] == "John Smith"
    assert response_data["email"] == "johnsmith@test.com"

    print("\nUpdated Employee:", response_data)


# -----------------------------
# THEN - PATCH VALIDATION
# -----------------------------

@then("partially updated employee details should be validated")
def validate_partial_update(prepare_api_client):
    response_data = prepare_api_client.response.json()

    assert response_data["email"] == "johnnew@test.com"

    print("\nPatched Employee:", response_data)


# -----------------------------
# THEN - DELETE VALIDATION
# -----------------------------

@then("delete operation should be successful")
def validate_delete(prepare_api_client):
    response_data = prepare_api_client.response.json()

    assert response_data == {}

    print("\nDelete operation successful")
