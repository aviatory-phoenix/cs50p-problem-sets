import pytest
from working import convert
def test_format():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("7:30 AM to 5:30 PM") == "07:30 to 17:30"
    assert convert("9:15 AM to 10 AM") == "09:15 to 10:00"
    assert convert("9 AM to 9:45 AM") == "09:00 to 09:45"
    with pytest.raises(ValueError):
        convert("9 AM - 5 PM")
    with pytest.raises(ValueError):
        convert("9 to 5")
    with pytest.raises(ValueError):
        convert("9:07 to 12:42")
    with pytest.raises(ValueError):
        convert("9:7 AM to 12:42 PM")
def test_time_values():
    assert convert("12:00 AM to 12:00 PM") == "00:00 to 12:00"
    assert convert("11:00 PM to 11:59 PM") == "23:00 to 23:59"
    with pytest.raises(ValueError):
        convert("10:50 AM to 17:30 PM")
    with pytest.raises(ValueError):
        convert("13:00 AM to 3:00 PM")
    with pytest.raises(ValueError):
        convert("11:20 PM to 11:60 PM")
