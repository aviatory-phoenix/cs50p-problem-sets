# Importing the necessary modules and class
from jar import Jar
import pytest

# __init__() method must raise a ValueError if a non-negative integer is passed as argument
def test_init():
    with pytest.raises(ValueError):
        jar = Jar("Ten")
    with pytest.raises(ValueError):
        jar = Jar(-3)
    # Ensures __init__() method constructs an object with specified capacity
    jar = Jar(5)
    assert jar.capacity == 5

# __str__() method must print the contents of the jar
def test_str():
    jar = Jar(12)
    # "" if the jar is empty
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"

# jar.deposit() adds n cookies to the jar, where n is a non-negative integer
def test_deposit():
    jar = Jar(12)
    assert jar.size == 0
    jar.deposit(12)
    assert jar.size == 12
    with pytest.raises(ValueError):
        jar.deposit(-5)
    with pytest.raises(ValueError):
        jar.deposit("Five")
    # n must not exceed the jar's capacity
    with pytest.raises(ValueError):
        jar.deposit(1)

# jar.withdraw() removes n cookies from the jar, where n is a non-negative integer
def test_withdraw():
    jar = Jar(12)
    jar.deposit(12)
    assert jar.size == 12
    jar.withdraw(12)
    assert jar.size == 0
    with pytest.raises(ValueError):
        jar.withdraw(-5)
    with pytest.raises(ValueError):
        jar.withdraw("Five")
    # n must not exceed the jar's capacity 
    with pytest.raises(ValueError):
        jar.withdraw(1)


