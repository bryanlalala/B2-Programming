"""

Filename: <Data_cleaner.py>

Author: Bryan Nunez

Created: 11/30/26

Instructor: Burgess

"""


raw_data = [42, "3.14", True, "error", 100, False, "25", 9.81, "N/A", 0]
#list
booleans = []
numbers = []
strings = []
for i in range(0, len(raw_data)):
    if isinstance(raw_data[i], bool):
        booleans.append(raw_data[i])
    elif isinstance(raw_data[i], (int,float)):
        numbers.append(float(raw_data[i]))
    elif isinstance(raw_data[i], str):
        strings.append(raw_data[i])

#results
print("Booleans:",(booleans))
print("Numbers:", (numbers))
print("Strings:", (strings))
