"""
Reads user input numbers and tracks both the maximum and minimum values entered.

Includes input validation and handles invalid entries gracefully using exception handling.

Created while completing Python for Everybody coursework.
"""

largest = None
smallest = None

while True:
    num = input("Enter a number: ")
    if num == "done":
        break
    try:
        value = int(num)
    except:
            print("Invalid input")
            continue
    
    if largest is None or value > largest:
        largest = value
        
    if smallest is None or value < smallest:
        smallest = value

print("Maximum is", largest)
print("Minimum is", smallest)
