from app.pricing import calculate_discount


def test_discount_subtracts_percentage():
    assert calculate_discount(100.0, 20.0) == 80.0


def test_discount_zero_percent():
    assert calculate_discount(50.0, 0.0) == 50.0
