import pytest
from um import count
def test_case_insensitive():
    assert count("um") == 1
    assert count("UM") == 1
    assert count("uM") == 1
def test_independent_word():
    assert count("umbrella") == 0
    assert count("yummy") == 0
    assert count("drum") == 0
def test_with_punctuation():
    assert count("um?") == 1
    assert count("um...yes") == 1
    assert count("hello, um, could you, um, get me a cappuccino, please?") == 2

