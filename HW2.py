grades = [85, 90, 78, 92, 88]

backup = grades.copy()
grades.clear()
print(grades, backup)

# backup += [95, 100]
# print(backup)

backup.extend([95, 100])
print(backup)