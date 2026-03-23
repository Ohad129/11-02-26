grades = [90, 75, 100, 55, 90, 60]
print(grades)
# 1
print(grades.count(90))

# 2

print(grades.index(100))

# 3
grades.append(88)

# 4
grades.insert(2, 50)

# 5
grades.remove(55)

# 6
print(grades.pop(3))

# 7
print(max(grades))

# 8
print(min(grades))

# 9
print(sum(grades))

# A
print(len(grades))

# B
backup_list = grades.copy()

# C
grades.clear()

# D
print(grades)
print(backup_list)

str_list = list('hello')
print(str_list)
str1 = "".join(str_list)
print(str1)
str_list.append(str1.upper())
str_list[-1] = '0'
str_list.pop(0)
str1 = "".join(str_list)

print(str1, str_list)

