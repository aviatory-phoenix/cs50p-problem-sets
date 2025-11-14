# Importing the necessary module and function
import pytest
from numb3rs import validate
# Checks the the hex numbers are all of the correct length
def test_length():
    assert validate("127.0.0.1") == True
    assert validate("1.2.3.1000") == False
# Checks that the 3-digit hex numbers are in the correct range
def test_range():
    assert validate("255.255.255.255") == True
    assert validate("512.512.512.512") == False
# Checks that there are no leading zeros
def test_leading_zeros():
    assert validate("192.168.001.1") == False
# Checks that non-numeric inputs return False 
def test_non_numeric_chars():
    assert validate("cat") == False
