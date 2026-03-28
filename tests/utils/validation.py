def verify_required_field_invalid(page_object, field_test_id: str) -> None:
    is_invalid = page_object.by_test_id(field_test_id).evaluate("el => !el.checkValidity()")
    assert is_invalid
