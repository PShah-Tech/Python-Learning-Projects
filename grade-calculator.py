"""
Converts a numeric score between 0.0 and 1.0 into a letter grade (A–F)
using conditional statements.

Includes input validation to ensure the score is within the valid range.

Created while completing Python for Everybody coursework.
"""

score = input("Enter Score: ")

s = float(score)

if s > 0 and s <= 1:
    if s >= 0.9:
        print("A")
    elif s >= 0.8:
        print("B")
    elif s >= 0.7:
        print("C")
    elif s >= 0.6:
        print("D")
    elif s <0.6:
        print("F")

else:
    print("error")

    
