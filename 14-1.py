s = input()

words = s.split()

dictionary = {}
for word in words:
    if word in dictionary:
        dictionary[word] += 1
    else:
        dictionary[word] = 1

unique_words = list(dictionary.keys())

for first_word in range(len(unique_words)):
    for second_word in range(first_word + 1, len(unique_words)):
        if dictionary[unique_words[first_word]] < dictionary[unique_words[second_word]]:
            unique_words[first_word], unique_words[second_word] = \
            unique_words[second_word], unique_words[first_word]

print(unique_words)

