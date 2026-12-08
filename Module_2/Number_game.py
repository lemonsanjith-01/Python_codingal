import random
playing = True
number = str(random.randint(0,9))
print('I will generate a number between 0, 9. The game will end once you guess correct.')
while playing:
    guess = input('Give me your best guess:')
    if guess == number:
        print('Well done!')
        print('Number was...', number)
        break
    else:
        print('Not quite right.\n')
