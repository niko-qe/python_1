import pytest
from discount import calculate_discount

def test_calculate_discount_vip():
    assert calculate_discount(1000, is_vip=True) == 800.0

def test_calculate_discount_above_5000():
    assert calculate_discount(6000) == 5400.0

def test_calculate_discount_below_5000():
    assert calculate_discount(4000) == 4000.0

def test_calculate_discount_invalid_price():
    with pytest.raises(ValueError):
        calculate_discount(0)
    with pytest.raises(ValueError):
        calculate_discount(-100)