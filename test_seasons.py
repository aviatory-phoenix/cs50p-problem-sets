from seasons import find_minuteage
import pytest
def test_valid_dates():
    assert find_minuteage("2025-09-27") == "One thousand, four hundred forty minutes"
    assert find_minuteage("2024-09-28") == "Five hundred twenty-five thousand, six hundred minutes"
    assert find_minuteage("2023-09-28") == "One million, fifty-two thousand, six hundred forty minutes"
def test_valid_format():
    with pytest.raises(ValueError):
        find_minuteage("2025/09/26")
    with pytest.raises(ValueError):
        find_minuteage("26-09-2025")
    with pytest.raises(ValueError):
        find_minuteage("09-26-2025")
    with pytest.raises(ValueError):
        find_minuteage("September 26th, 2025")
