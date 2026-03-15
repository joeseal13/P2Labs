# Joseph Seal
# March 15, 2026
# P2LAB2
# Program that stores vehicle mpg values in a dictionary and calculates gas needed

# dictionary of vehicles and mpg
cars = {
    "Camaro": 18.21,
    "Prius": 52.36,
    "Model S": 110,
    "Silverado": 26
}

# get the keys
keys = cars.keys()

# display vehicles
print(keys)

# ask user to choose a vehicle
vehicle = input("Enter a vehicle to see its mpg: ")

# get mpg
mpg = cars[vehicle]

print(f"The {vehicle} gets {mpg} mpg.")

# ask for miles
miles = float(input(f"How many miles will you drive the {vehicle}? "))

# calculate gallons needed
gallons = miles / mpg

print(f"{gallons:.2f} gallon(s) of gas are needed to drive the {vehicle} {miles:.1f} miles.")
