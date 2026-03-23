import random

cnt: int = 0
grades: list[int] = []
for i in range(50):
    new_num = random.randint(0, 100)
    grades.append(new_num)
for i in range(90, 100 + 1):
    cnt += grades.count(i)
print(grades)
print(cnt)