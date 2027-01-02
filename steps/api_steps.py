from pytest_bdd import given, then, parsers
from pages.api_client import ApiClient


# ── GIVEN steps ──────────────────────────────────────────────────────────────

@given(parsers.parse('I send a GET request to retrieve user "{user_id}"'))
def get_single_user(api_client, user_id):
    api_client.get_user(user_id)


@given(parsers.parse('I send a GET request to list users on page "{page}"'))
def get_list_users(api_client, page):
    api_client.get_all_users(page)


@given(parsers.parse('I send a GET request to retrieve resource "{resource_id}"'))
def get_single_resource(api_client, resource_id):
    api_client.get_resource(resource_id)


@given('I send a GET request to list all resources')
def get_list_resources(api_client):
    api_client.get_all_resources()


@given(parsers.parse('I send a POST request to create a user with name "{name}" and job "{job}"'))
def create_user(api_client, name, job):
    api_client.create_user(name, job)


@given(parsers.parse('I send a PUT request to update user "{user_id}" with name "{name}" and job "{job}"'))
def put_update_user(api_client, user_id, name, job):
    api_client.update_user_put(user_id, name, job)


@given(parsers.parse('I send a PATCH request to update user "{user_id}" with job "{job}"'))
def patch_update_user(api_client, user_id, job):
    api_client.update_user_patch(user_id, job)


@given(parsers.parse('I send a DELETE request to delete user "{user_id}"'))
def delete_user(api_client, user_id):
    api_client.delete_user(user_id)


@given(parsers.parse('I send a POST request to register with email "{email}" and password "{password}"'))
def register_user(api_client, email, password):
    api_client.register_user(email, password)


@given(parsers.parse('I send a POST request to register with missing password for email "{email}"'))
def register_user_no_password(api_client, email):
    api_client.register_user_missing_password(email)


@given(parsers.parse('I send a POST request to login with email "{email}" and password "{password}"'))
def login_user(api_client, email, password):
    api_client.login_user(email, password)


@given(parsers.parse('I send a POST request to login with missing password for email "{email}"'))
def login_user_no_password(api_client, email):
    api_client.login_user_missing_password(email)


# ── THEN steps ───────────────────────────────────────────────────────────────

@then(parsers.parse('the response status code should be "{status_code}"'))
def verify_status_code(api_client, status_code):
    api_client.assert_status_code(status_code)


@then(parsers.parse('the response field "{field}" should equal "{expected_value}"'))
def verify_field_value(api_client, field, expected_value):
    api_client.assert_field_equals(field, expected_value)


@then(parsers.parse('the response field "{field}" should exist'))
def verify_field_exists(api_client, field):
    api_client.assert_field_exists(field)


@then(parsers.parse('the response field "{field}" should not be empty'))
def verify_field_not_empty(api_client, field):
    api_client.assert_field_not_empty(field)


@then('the response body should be empty')
def verify_empty_body(api_client):
    api_client.assert_body_is_empty()


@then(parsers.parse('the response list field "{field}" should not be empty'))
def verify_list_not_empty(api_client, field):
    api_client.assert_list_is_not_empty(field)


@then(parsers.parse('the response error message should be "{expected_message}"'))
def verify_error_message(api_client, expected_message):
    api_client.assert_error_message(expected_message)


@then(parsers.parse('the response time should be under "{max_ms}" ms'))
def verify_response_time(api_client, max_ms):
    api_client.assert_response_time_under(max_ms)


@then(parsers.parse('the response content type should contain "{expected_content_type}"'))
def verify_content_type(api_client, expected_content_type):
    api_client.assert_content_type(expected_content_type)


@then(parsers.parse('the response header "{header_name}" should exist'))
def verify_header_exists(api_client, header_name):
    api_client.assert_header_exists(header_name)

