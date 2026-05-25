"""
Analyzes email data from an mbox file and counts the number of messages sent per hour of the day.

Extracts timestamps from email headers and produces a frequency distribution of sending hours.

Created while completing Python for Everybody coursework.
"""

name = input("Enter file:")
if len(name) < 1:
    name = "mbox-short.txt"
handle = open(name)

counts = {}

for line in handle:
        if line.startswith("From "):
            words = line.split()
            time = words[5]

            hour = time.split(":")[0]


            counts[hour] = counts.get(hour, 0) + 1


for hour, count in sorted(counts.items()):
    print(hour, count)



            
