"""
payroll.py
Author:  Dani Diamond

Edit this file payroll.py to solve the problem

Be certain to follow our Python Style Guide
at https://bit.ly/311-style-guide-fa22

(There was a question in class about pydoc vs. single-
line comments for the header. If you prefer to use
pydoc style header comments like this, that is fine, too.)

Honor pledge: I pledge that I have completed this
assignment independently. I have not copied code
from another person or any source (unless cited
and allowed by my instructor).

I have not provided my code to others.
(Obviously, this will differ if assigned to a group.)
"""
import math

# Variables for later use
highestPay = 0
totalHours = 0
employeeCount = 0

fileName = input("Enter the file name: ")
try:
    file = open(fileName, "r")

# Header
    print()
    print("%-11s" % "Employee", "%-7s" % "Hours", "%-8s" % "Pay")
    print("%-11s" % "--------", "%-7s" % "-----", "%-8s" % "--------")

    for line in file:
        lineList = line.split()
        hours = float(lineList[2])
        wage = float(lineList[1])
        employee = lineList[0]
    
        if (hours - 40 > 0):
            overtimeHours = hours - 40
            overtimeWage = wage * 1.5

            regularPay = 40 * wage
            overtimePay = overtimeHours * overtimeWage
            totalPay = regularPay + overtimePay
        else:
            totalPay = hours * wage

        totalPay = float('%.2f' % totalPay)

        if (totalPay > highestPay):
            highestPay = totalPay

        totalHours += hours
        employeeCount += 1
        
        print("%-11s" % employee, "%-7s" % hours, "%-8s" % totalPay)

    print()
    print("Highest pay awarded =", highestPay)
    print("Average hrs worked =", math.trunc((totalHours / employeeCount)))

    file.close()
except:
    print("Error: File does not exist")
