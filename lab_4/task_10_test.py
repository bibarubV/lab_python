import pytest

from task_10 import divide_elements


@pytest.mark.parametrize("numbers, divisor, expected", [
    ([2, 5, 8], 2, [1, 2.5, 4]),
    ([-6, 9], -3, [2, -3]),
    ([0.3, -1.5], 0.1, [3, -15]),
    ([], 2, []),
])
def test_division(numbers, divisor, expected):
    original = numbers.copy()
    result = divide_elements(numbers, divisor)
    assert result == pytest.approx(expected)
    assert result is not numbers
    assert numbers == original


@pytest.mark.parametrize("numbers", [[1, 2], []])
def test_zero_divisor(numbers):
    with pytest.raises(ValueError, match="Делитель не может быть равен нулю"):
        divide_elements(numbers, 0)
