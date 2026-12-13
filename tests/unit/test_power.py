import pytest
from pydantic import ValidationError

from app.operations.factory import CalculationFactory
from app.schemas.calculation import CalculationCreate


@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 8),
    (9, 0.5, 3),
    (2, -2, 0.25),
    (-2, 3, -8),
    (5, 0, 1),
])
def test_power_calculations(a, b, expected):
    data = CalculationCreate(a=a, b=b, type="Power")
    assert CalculationFactory.calculate(data) == pytest.approx(expected)


@pytest.mark.parametrize("a,b", [
    (0, -1),
    (-4, 0.5),
])
def test_invalid_power_inputs(a, b):
    with pytest.raises(ValidationError):
        CalculationCreate(a=a, b=b, type="Power")


def test_power_overflow():
    data = CalculationCreate(a=1e308, b=2, type="Power")
    with pytest.raises(ValueError, match="invalid|finite"):
        CalculationFactory.calculate(data)
