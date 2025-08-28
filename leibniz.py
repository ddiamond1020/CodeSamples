# Danyelle Diamond
# CPS 311 - Fall, 2022
# leibniz.py

# Estimate value of PI

import math

n = int(input("How many iterations? "))

qPi = 0                     # quarter of pi
top = 1
bot = 1
op = "add"
for i in range(n):
    if op == "add":
        qPi += top / bot
        op = "sub"
    else:
        qPi -= top / bot
        op = "add"

    bot += 2

piEst = 4 * qPi
print(piEst)
