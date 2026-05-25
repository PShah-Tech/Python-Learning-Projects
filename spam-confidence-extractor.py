"""
Reads an mbox file and extracts X-DSPAM-Confidence values,
then computes the average spam confidence.

Demonstrates file parsing, string searching, type conversion,
and numerical aggregation.

Created while completing Python for Everybody coursework.
"""

# Use the file name mbox-short.txt as the file name
fname = input("Enter file name: ")
fh = open(fname)

count = 0
total = 0

for line in fh:
    if not line.startswith("X-DSPAM-Confidence:"):
        continue

    colon_pos = line.find(":")
    number_text = line[colon_pos + 1:]
    value = float(number_text)

    count = count + 1
    total = total + value
    
average = total/count

print("Average spam confidence:", average)


