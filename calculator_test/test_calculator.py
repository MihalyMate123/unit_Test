import pytest
from calculator import add, substract, multiply, divide

def test_add():
    assert add(3, 5) == 8
    assert add(-1, 1) == 0
    assert add(-3, -5) == -8
    assert add(0, 0) == 0
def test_substract():
    assert substract(10, 5) == 5
    assert substract(-1, -1) == 0
    assert substract(-5, -10) == 5
    assert substract(0, 0) == 0
def test_multiply():
    assert multiply(4, 5) == 20
    assert multiply(-1, 1) == -1
    assert multiply(0, 100) == 0
    assert multiply(-3, -5) == 15
    assert multiply(0, 0) == 0
def test_divide():
    assert divide(10, 2) == 5
    assert divide(-9, 3) == -3
    assert divide(0, 1) == 0
    assert divide(-8, -2) == 4
    assert divide(5, 0) == "Error: Division by zero"
# python -m pytest .\test_calculator.py -v