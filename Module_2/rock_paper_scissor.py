import random
while True:
    user = input('Which do you choose? rock paper scissor?')
    possible_actions = ['rock', 'paper', 'scissor']
    computer = random.choice(possible_actions)
    print(f'\n You chose... {user}, i chose... {computer}.\n')
    if user == computer:
        print(f'Tie!!!')
    elif user == 'rock':
        if computer == 'scissor':
            print('You win!!!')
        else:
            print('Ooof you lost.')
    elif user == 'paper':
        if computer == 'rock':
            print('Victory!')
        else:
            print('Your paper got crumpled like your victory!')
    elif user == 'scissor':
        if computer == 'paper':
            print('Thy victory for thy scissors')
        else:
            print('Defeat hast toketh thy.')
    play_again = input('Play again?, (y/n)')
    if play_again != 'y':
        break