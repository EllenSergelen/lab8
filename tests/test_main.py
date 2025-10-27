# tests/test_main.py
import pytest
from app.main import add, divide


def test_add():
    assert add(3, 5) == 8
    assert add(-1, 1) == 0


def test_divide():
    assert divide(10, 2) == 5
    with pytest.raises(ValueError):
        divide(1, 0)