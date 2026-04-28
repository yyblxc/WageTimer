import math
import pytest

from wage_timer.calculator import accumulated_amount, total_work_seconds, wage_per_second


def test_total_work_seconds():
    assert total_work_seconds(22, 8) == 22 * 8 * 3600


def test_wage_per_second_example():
    # 8800 元 / 22 天 / 8 小时 -> per second
    rate = wage_per_second(8800, 22, 8)
    expected = 8800 / (22 * 8 * 3600)
    assert math.isclose(rate, expected)


def test_wage_per_second_invalid():
    with pytest.raises(ValueError):
        wage_per_second(0, 22, 8)
    with pytest.raises(ValueError):
        wage_per_second(100, 0, 8)
    with pytest.raises(ValueError):
        wage_per_second(100, 22, 0)


def test_accumulated_amount():
    r = wage_per_second(9000, 30, 8)
    assert math.isclose(accumulated_amount(r, 3600), r * 3600)
