def calculate_final_price(price, discount_percent):
    if price < 0:
        raise ValueError("Price must be non-negative")

    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Invalid discount percentage")

    return round(price - (price * discount_percent / 100), 2)


def calculate_festive_discount(price):
    if price >= 5000:
        discount_percent = 20
    elif price >= 2000:
        discount_percent = 15
    else:
        discount_percent = 10

    return calculate_final_price(price, discount_percent)


def calculate_loyalty_price(price, membership_years):
    if price < 0:
        raise ValueError("Price must be non-negative")

    if membership_years < 0:
        raise ValueError("Membership years cannot be negative")

    if membership_years >= 5:
        discount_percent = 20
    else:
        discount_percent = 5

    return calculate_final_price(price, discount_percent)