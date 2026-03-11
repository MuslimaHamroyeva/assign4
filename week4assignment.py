def parking_fee(hours, vehicle_type="car", is_weekend=False, has_permit=False):
    """"Function will calculate the cost of parking in an urban car park"""

    if vehicle_type == "motorcycle":
        rate_per_hour = 2000
    elif vehicle_type == "truck":
        rate_per_hour = 8000
    else:
        rate_per_hour = 4000
    if hours <= 3:
        fee = hours * rate_per_hour
    else:
        fee = 3 * rate_per_hour + (hours-3) * rate_per_hour * 0.75
    if is_weekend:
        fee *= 1.20
    if has_permit:
        fee *= 0.7
    return round(fee)
print(parking_fee(4, "car", is_weekend=True))