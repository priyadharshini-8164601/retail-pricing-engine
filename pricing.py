def calculate_final_price(price, discount_percent):
    if price < 0:
        raise ValueError("Price cannot be negative")

    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Invalid discount percentage")

    return round(price - (price * discount_percent / 100), 2)