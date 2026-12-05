# Week 3 Assignment - Part B: Bug Hunt

count = 1
total = 0

# BUG 1: Added a missing colon after the while condition.
# BUG 2: Changed < 5 to <= 5 so that the loop includes 5.
while count <= 5:
    total = total + count
    count = count + 1

# BUG 3: Used an f-string to display the integer total correctly.
print(f"Sum of 1 to 5 is: {total}")