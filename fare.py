# RIDEX Fare Calculation

RATE_PER_KM = 10

def calc_fare(distance):
    if distance <= 0:
        raise ValueError("Distance must be greater than zero")
    total = distance * RATE_PER_KM
    return total

def display_fare(distance):
    fare = calc_fare(distance)
    print("Distance:", distance, "KM")
    print("Rate: Rs.", RATE_PER_KM, "per KM")
    print("Total Fare: Rs.", fare)
    return fare
