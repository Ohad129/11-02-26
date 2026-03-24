import statistics
numbers = [10, 20, 30, 20, 40, 50]

print(numbers.count(20))
print(numbers.index(30))
numbers.append(99)
print(numbers)
numbers.insert(2, 15)
print(numbers)
numbers.remove(20)
print(numbers)
print(numbers.pop(3))
print(max(numbers))
print(min(numbers))
print(sum(numbers))
print(statistics.mean(numbers))
print(len(numbers))