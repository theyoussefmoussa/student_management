from src.constants import (
    MAXIMUM_STUDENT_NAME_LENGTH,
    MAXIMUM_STUDENT_USERNAME_LENGTH,
    MINIMUM_STUDENT_NAME_LENGTH,
    MINIMUM_STUDENT_USERNAME_LENGTH,
    STUDENT_LEVELS,
)
from src.utils import (
    validate_student_level,
    validate_student_name,
    validate_student_username,
)


# Helper function
def mock_inputs(monkeypatch, inputs):
    responses = iter(inputs)
    monkeypatch.setattr("builtins.input", lambda _: next(responses))


# ==========================================
# Student Name Tests
# ==========================================

def test_valid_student_name():
    assert validate_student_name("Youssef Moussa") == "Youssef Moussa"


def test_student_name_strips_whitespace():
    assert validate_student_name("  Youssef Moussa  ") == "Youssef Moussa"


def test_student_name_converts_to_title_case():
    assert validate_student_name("youssef moussa") == "Youssef Moussa"


def test_student_name_converts_uppercase_to_title_case():
    assert validate_student_name("YOUSSEF MOUSSA") == "Youssef Moussa"


def test_student_name_empty_input(monkeypatch):
    mock_inputs(monkeypatch, ["Youssef Moussa"])

    assert validate_student_name("") == "Youssef Moussa"


def test_student_name_whitespace_only(monkeypatch):
    mock_inputs(monkeypatch, ["Youssef Moussa"])

    assert validate_student_name("   ") == "Youssef Moussa"


def test_student_name_below_minimum_length(monkeypatch):
    invalid_name = "A" * (MINIMUM_STUDENT_NAME_LENGTH - 1)
    mock_inputs(monkeypatch, ["Youssef Moussa"])

    assert validate_student_name(invalid_name) == "Youssef Moussa"


def test_student_name_at_minimum_length():
    name = "A" * MINIMUM_STUDENT_NAME_LENGTH

    assert validate_student_name(name) == name.title()


def test_student_name_at_maximum_length():
    name = "A" * MAXIMUM_STUDENT_NAME_LENGTH

    assert validate_student_name(name) == name.title()


def test_student_name_exceeds_maximum_length(monkeypatch):
    invalid_name = "A" * (MAXIMUM_STUDENT_NAME_LENGTH + 1)
    mock_inputs(monkeypatch, ["Youssef Moussa"])

    assert validate_student_name(invalid_name) == "Youssef Moussa"


def test_student_name_retries_until_valid(monkeypatch):
    mock_inputs(monkeypatch, ["Short", "Youssef Moussa"])

    assert validate_student_name("A") == "Youssef Moussa"


# ==========================================
# Student Username Tests
# ==========================================

def test_valid_student_username():
    username = "youssef01"

    assert validate_student_username(username) == username


def test_username_strips_whitespace():
    assert validate_student_username("  youssef01  ") == "youssef01"


def test_username_converts_to_lowercase():
    assert validate_student_username("YOUSSEF01") == "youssef01"


def test_username_empty_input(monkeypatch):
    mock_inputs(monkeypatch, ["youssef01"])

    assert validate_student_username("") == "youssef01"


def test_username_whitespace_only(monkeypatch):
    mock_inputs(monkeypatch, ["youssef01"])

    assert validate_student_username("   ") == "youssef01"


def test_username_below_minimum_length(monkeypatch):
    invalid_username = "a" * (MINIMUM_STUDENT_USERNAME_LENGTH - 1)
    mock_inputs(monkeypatch, ["youssef01"])

    assert validate_student_username(invalid_username) == "youssef01"


def test_username_at_minimum_length():
    username = "a" * MINIMUM_STUDENT_USERNAME_LENGTH

    assert validate_student_username(username) == username


def test_username_at_maximum_length():
    username = "a" * MAXIMUM_STUDENT_USERNAME_LENGTH

    assert validate_student_username(username) == username


def test_username_exceeds_maximum_length(monkeypatch):
    invalid_username = "a" * (MAXIMUM_STUDENT_USERNAME_LENGTH + 1)
    mock_inputs(monkeypatch, ["youssef01"])

    assert validate_student_username(invalid_username) == "youssef01"


def test_username_retries_until_valid(monkeypatch):
    mock_inputs(monkeypatch, ["ab", "youssef01"])

    assert validate_student_username("a") == "youssef01"


# ==========================================
# Student Level Tests
# ==========================================

def test_valid_student_level():
    level = next(iter(STUDENT_LEVELS))

    assert validate_student_level(level) == level


def test_all_student_levels_are_valid():
    for level in STUDENT_LEVELS:
        assert validate_student_level(level) == level


def test_invalid_student_level(monkeypatch):
    valid_level = next(iter(STUDENT_LEVELS))
    mock_inputs(monkeypatch, [valid_level])

    assert validate_student_level("invalid_level") == valid_level


def test_student_level_retries_until_valid(monkeypatch):
    valid_level = next(iter(STUDENT_LEVELS))
    mock_inputs(monkeypatch, ["invalid", "another_invalid", valid_level])

    assert validate_student_level("invalid_level") == valid_level