def match(words):
    counter = 0
    list1 = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            counter += 1
            list1.append(word)

    print('List of words with first and last charecter same:', list1)
    return counter
count = match(['abc','cfc','race car','xyz', 'aba', '1221'])
print('The words that have the first and last charecter as the same are...', count)
