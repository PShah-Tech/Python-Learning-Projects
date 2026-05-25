"""
Calculates employee pay based on hours worked and hourly rate,
including overtime pay at 1.5x for hours worked beyond 40.

Demonstrates input handling, type conversion, and conditional logic.

Created while completing Python for Everybody coursework.
"""


hrs = input("Enter hours:")
rate = input("Enter rate:")

h = float(hrs)
r = float(rate)

if h <= 40:
    print(h * r)
elif h > 40:
     print((40 * r) + ((h-40)*(1.5 * r)))



    
    
