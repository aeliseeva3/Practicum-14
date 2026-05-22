n = int(input())

dictionary = {}
for _ in range(n):
    parts = input().split()
    shape = parts[0]  
    items = parts[1:]  
    for item in items:
        dictionary[item] = shape

target = input()

if target in dictionary:
    print(dictionary[target])
else:
    print(target)

