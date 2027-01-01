def total(prices, discount_percent=0):
    """The sum of the prices in cents, less the discount, rounded down to a whole cent."""
    full = sum(prices)
    return full - full * discount_percent // 100
