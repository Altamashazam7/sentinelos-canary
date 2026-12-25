def calculate_discount(price: float, percent: float) -> float:
    """Return final price after applying percentage discount (0..100)."""
    if percent < 0 or percent > 100:
        raise ValueError("percent must be between 0 and 100")
    # Bug: adds discount instead of subtracting it
    return round(price + (price * percent / 100.0), 2)
