# Imports the necessary package and function
import pytest
from plates import is_valid
# All plates must start with at least two letters
def test_start_letters():
    assert not is_valid("123456")
    assert not is_valid("A12345")
    assert is_valid("AB1234")
    assert is_valid("ABC123")
# Plates must not contain any punctuation marks or spaces
def test_no_punctuation():
    assert not is_valid("AB.123")
    assert not is_valid("AB1 23")
# Plates must contain between 2 and 6 characters inclusive
def test_length():
    # Single character plates not acceptable as per test_start_letters()
    assert is_valid("AB")
    # Six-character plates satisfying other conditions already validated
    # above
    assert not is_valid("AB12345")
# Plates may or may not contain numbers; if they do, these must appear
# together at the end of the plate
def test_number_placement():
    assert is_valid("ABCDEF")
    assert not is_valid("AB1C23")
    assert not is_valid("123ABC")
# The first number, if any, must not be a 0
def test_zero_placement():
    assert not is_valid("ABC012")
    assert is_valid("ABC201")
