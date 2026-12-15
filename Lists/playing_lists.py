the_list = [1, 2, 19, 4, 8, 45, 14, 21]
print('Original list', the_list)
countER = 0
for number in the_list:
    countER += number

print('Sum:', countER)

avg = countER/len(the_list)
print('The average is:', avg)

the_list.sort()

print('The smallest number:', the_list[0])
print('The largest', the_list[-1])