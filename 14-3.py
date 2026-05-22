n = int(input())

antonyms = {}
for _ in range(n):
    word1, word2 = input().split()
    antonyms[word1] = word2
    antonyms[word2] = word1  

target = input()

if target in antonyms:
    print(antonyms[target])
else:
    print(target)

