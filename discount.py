def calculate_discount(price, is_vip=False):
    if price <= 0:
        raise ValueError("Price must be greater than 0")
    discount = 0
    if is_vip:
        discount = 0.20
    elif price >= 5000:
        discount = 0.10
    return price * (1 - discount)