import pytest

from salary import calculate_annual_salary, calculate_bonus

def test_calculate_annual_salary():
    result = calculate_annual_salary(50000)

    assert result == 600000
def test_calculate_annual_salary_two():
    result = calculate_annual_salary(30000)

    assert result == 360000
def test_calculate_annual_salary_zero():
    result = calculate_annual_salary(0)
    
    assert result == 0
def test_calculate_annual_salary_negative():
    with pytest.raises(ValueError):
        calculate_annual_salary(-50000)

def test_zero_bonus_percentage():
    with pytest.raises(ValueError):
        calculate_bonus(500000, 0)