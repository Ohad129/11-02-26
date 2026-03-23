import random

above_90: bool = False
below_90: bool = False
grades = []
for i in range(10):
    new_number = random.randint(0, 100)
    grades.append(new_number)

print(grades)

for i in grades:
    if i > 90:
        above_90 = True
        below_90 = True
