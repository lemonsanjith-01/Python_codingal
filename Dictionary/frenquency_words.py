dict1 = {'Hopefully': 2, 'this': 2, 'works': 2, ':/': 1}
print('Original dictionary:', dict1)
two = 2
result = 0
for key in dict1:
    if dict1[key] == two:
        result += 1
print('The frequency of two in dict1:', result)
