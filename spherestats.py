# Danyelle Diamond
# CPS 311 - Fall, 2022
# spherestats.py

# Computes some characteristics of a given sphere

import math

radius = float(input("Radius? "))

diameter = 2.0 * radius
circumference = 2.0 * math.pi * radius
surfaceArea = 4.0 * math.pi * (radius ** 2)
volume = (4.0 / 3.0) * math.pi * (radius ** 3)

print("Diameter: ", diameter)
print("Circumference: ", circumference)
print("Surface Area: ", surfaceArea)
print("Volume: ", volume)
