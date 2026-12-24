def calculate_discount(price, is_vip):
    if price <= 0:
        raise ValueError("Цена должна быть больше нуля")
    if is_vip:
        return price * 0.8  # скидка 20%
    if price >= 5000:
        return price * 0.9  # скидка 10%
    return price
