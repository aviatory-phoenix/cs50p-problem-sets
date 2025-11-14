# Importing the necessary modules/functions
import pytest
from bank import value
# Checking that a start with "hello" returns 0
def test_startswith_hello():
    assert value("hello there!") == 0
# Checking that a start with "h" that isn't "hello" returns 20
def test_startswith_h():
    assert value("hi there!") == 20
# Checking that a start with neither of the above returns 100
def test_other():
    assert value("What's up?") == 100
# Checking that the program is case-insensitive
def test_case_insensitive():
    assert value("HELLO") == 0
    assert value("HeLlo") == 0
# Checking that the appropriate values are returned when other characters,
# including punctuation marks and alphanumeric characters are present in
# conjunction with the required strings
def test_withother_chars():
    assert value("h3y!") == 20
    assert value("hel.lo!") == 20
    assert value("hellooo!") == 0
    assert value("hello2 to u!") == 0
