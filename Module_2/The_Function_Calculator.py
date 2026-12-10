print('Welcome to the the function calculator. Pick any function you wish to use and give two numbers, and i will calculate it.')
def add(a,b):
    return a + b
def subtract(x, y):
    return x-y
def multiplication(a, c):
    return a * c
def division(a,d):
    return a/d
print(division(15, 5))
try:
    function = input('Enter the function you will use, (add, subtract, multiplication, division):  ')
    numeral_1 = int(input('Number 1:'))
    num2 = int(input('NUMERAL 2:'))
    if function == 'subtract':
        print(subtract(numeral_1, num2))
    elif function == 'division':
        print(division(numeral_1, num2))
    elif function == 'add':
        print(add(numeral_1, num2))
    elif function == 'multiplication':
        print(multiplication(numeral_1, num2))
    else:
        print('umm why did you not write one of the functions????')
except ZeroDivisionError:
    print('no way you tryed to divide by zero whyyyyyyyyy :(')
except ValueError:
    print('. Thats not even a integer')
else:
    print("Wow nothing went wrong unless you didn't write a function. If you didn't WHYYYYYY!!!!")
finally:
    print("You have used the function calculator, and hopefully didn't mess up, thank you")