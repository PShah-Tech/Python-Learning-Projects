"""
Parses a string containing a numeric value, extracts the number
after a colon, and converts it to a floating-point value.

Demonstrates string searching, slicing, and type conversion in Python.

Created while completing Python for Everybody coursework.
"""

text = "X-DSPAM-Confidence:    0.8475"

ipos = text.find(":")
piece = text[ipos+1:]
value = float(piece)
print(value)


    
