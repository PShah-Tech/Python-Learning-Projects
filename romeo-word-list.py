"""
Reads a text file, extracts all unique words, and prints them in sorted order.

Demonstrates file handling, list operations, and basic text processing.

Created while completing Python for Everybody coursework.
"""

fname = input("Enter file name: ")
fh = open(fname)


lst = list()

for line in fh:
    words = line.split()

    for word in words:
        if word not in lst:
            lst.append(word)
        
lst.sort()
print(lst)

