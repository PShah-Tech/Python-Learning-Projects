"""
Calculates employee pay including overtime using a function.

Defines a reusable computepay function that applies standard and
overtime pay rules (1.5x rate after 40 hours).

Demonstrates functions, input handling, and conditional logic.

Created while completing Python for Everybody coursework.
"""

def computepay(h, r):
    if h <= 40:
        return(h * r)
    elif h > 40:
        return((40 * r) + ((h-40)*(1.5 * r)))
        


hrs = input("Enter Hours:")
rate = input("Enter rate:")

h = float(hrs)
r = float(rate)

p = computepay(h, r)
print("Pay", p)
