import pytest
from age import catagorize_by_age 

def test_categorize_by_age():
    assert catagorize_by_age(5) == "Child"
    assert catagorize_by_age(9) == "Child"
def test_teenager_age():
    assert catagorize_by_age(10) == "Teenager"
    assert catagorize_by_age(15) == "Teenager"
    assert catagorize_by_age(18) == "Teenager"
def test_adult_age():
    assert catagorize_by_age(19) == "Adult"
    assert catagorize_by_age(30) == "Adult"
    assert catagorize_by_age(64) == "Adult"
def test_golden_age():
    assert catagorize_by_age(65) == "Golden Age"
    assert catagorize_by_age(80) == "Golden Age"
    assert catagorize_by_age(120) == "Golden Age"
def test_invalid_age():
    assert catagorize_by_age(-1) == "Invalid age: -1"
    assert catagorize_by_age(121) == "Invalid age: 121"