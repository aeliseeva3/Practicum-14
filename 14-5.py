def count_descendants(person):
    """
    Function counts all descendanrs of person
    :param person: name of the person
    :return: total number of descendants
    """
    if person not in tree:
        return 0
    total = 0
    for child in tree[person]:
        total += 1  
        total += count_descendants(child) 
    return total


n = int(input())

tree = {}
for _ in range(n):
    parent, child = input().split()
    if parent not in tree:
        tree[parent] = []
    tree[parent].append(child)

name = input()

print(count_descendants(name))

