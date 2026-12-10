def calculate_final_price(price, discount_percent):
    if price < 0:
        raise ValueError("Invalid price: negative values are not allowed")

    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Invalid discount percentage")

    return round(price - (price * discount_percent / 100), 2)


def calculate_loyalty_price(price, membership_years):
    if membership_years >= 5:
        discount_percent = 20
    else:
        discount_percent = 5

    return round(price - (price * discount_percent / 100), 2)