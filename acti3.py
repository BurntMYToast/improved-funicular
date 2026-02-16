def hotel cost(nights):
    return 140 * nights

def plane_cost(city):
    if "Charlotte" == city:
        return 183

    elif "Tampa" == city:
        return 220
    elif "Pittsburgh" == city:
        return 222
    elif "Los Angeles" == city:
        return 475

def rental_car_cost(days):
    if days >= 7:
        return 40*days - 50
    elif days >= 3:
        return 40*days - 20
    else:
        return 40*days

def trip_cost(city, days, spending_money):
    return plane_cost(city) + hotel_cost(days) + rental_car_cost(days) + spending_money
print("Cost of car rental for 5 days: ", rental_car_cost(5))
print("Cost of plane ride to Los Angeles: ", plane_cost("Los Angeles"))
print("Cost of hotel nights: ", hotel_cost(5))
print("Total cost of te trip: ", trip_cost("Los Angeles", 5, 600))

print(trip_cost("Tampa", 5, 600))


