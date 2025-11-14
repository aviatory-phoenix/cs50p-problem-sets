# Importing the relevant library and function
import pytest
from twttr import shorten
# Tests the omission of vowels in lower case
def test_lower_case():
    assert shorten("hello") == "hll"
# Tests the omission of vowels in upper case
def test_upper_case():
    assert shorten("HELLO") == "HLL"
# Tests the omission of vowels simultaneously in lower and upper case
def test_mixed_case():
    assert shorten("hElLo") == "hlL"
# Tests the omission of vowels in mixed case, in the presence of punctuation and numeric characters 
def test_complex_case():
    assert shorten("iT's BeEn RaIniNg ouT thEre, withOuT PAusE, sinCE 3 p.M.!") == "T's Bn RnNg T thr, wthT Ps, snC 3 p.M.!"
