words = ["HELLO", "WORLD", "PYTHON", "CODE", "DEVELOPER", "AI"]
print(any( i.upper() for i in words))
print(all(len(i) for i in words))