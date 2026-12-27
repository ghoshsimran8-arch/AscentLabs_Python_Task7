import pytest
from backend.password_utils import check_password_strength, generate_password


def test_strength_returns_score_and_checks():
    result = check_password_strength("ExamplePass123!")
    assert 0 <= result["score"] <= 100
    assert result["checks"]["uppercase"]
    assert result["checks"]["lowercase"]
    assert result["checks"]["numbers"]
    assert result["checks"]["symbols"]


def test_empty_password_is_very_weak():
    result = check_password_strength("")
    assert result["score"] == 0
    assert result["rating"] == "Very Weak"


def test_generator_length_and_categories():
    password = generate_password(20, True, True, True, True, False)
    assert len(password) == 20
    assert any(c.isupper() for c in password)
    assert any(c.islower() for c in password)
    assert any(c.isdigit() for c in password)
    assert any(not c.isalnum() for c in password)


def test_excludes_confusing_characters():
    password = generate_password(40, True, True, True, True, True)
    assert not any(c in "0O1lI|" for c in password)


def test_requires_at_least_one_character_type():
    with pytest.raises(ValueError):
        generate_password(16, False, False, False, False)


def test_length_validation():
    with pytest.raises(ValueError):
        generate_password(3)
