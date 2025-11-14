# Importing the necessary package and functions
import pytest
from fuel import convert, gauge
def test_fraction_type():
    with pytest.raises(ValueError):
    # Fractions passed as arguments to convert() must be strings
    # entered in the format "X/Y" where X is 0 or a positive integer
    # and y is a positive integer
        convert("three/four")
    with pytest.raises(ValueError):
        convert("3.75/4.0")
def test_fraction_value():
    # Fractions passed as arguments to convert() must be proper positive fractions
    with pytest.raises(ValueError):
        convert("8/7")
    with pytest.raises(ValueError):
        convert("-3/4")
    with pytest.raises(ValueError):
        convert("3/-4")
    with pytest.raises(ZeroDivisionError):
        convert("4/0")
    # convert() must return int values for valid arguments
    assert convert("0/4") == 0
    assert convert("4/5") == 80
    assert convert("12/13") == 92
# gauge must return "E", "F" or f"{percentage}%" depending on the percentage
# value passed to it as argument
def test_output():
    assert gauge(0) == "E"
    assert gauge(1) == "E"
    assert gauge(99) == "F"
    assert gauge(100) == "F"
    assert gauge(50) == "50%"

