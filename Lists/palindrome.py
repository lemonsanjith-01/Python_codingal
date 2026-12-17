def palindrome(y):
    s = 0
    x = len(y) - 1
    while (s<x):
        if (y[s]!=y[x]):
            return False
        s += 1
        x -= 1
    return True

tuples = (1,2,2,3,3,2,2,1)

if (palindrome(tuples)):
    print('Palindrome')
else:
    print('Not palindrome')