"""
Reads a text file and outputs its contents in uppercase.

Demonstrates basic file handling and string manipulation in Python.

Created while completing Python for Everybody coursework.
"""

# Use words.txt as the file name
fname = input("Enter file name: ")
fh = open(fname)

text = fh.read()
text = text.rstrip()
print (text.upper())
