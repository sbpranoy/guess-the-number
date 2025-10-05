import random
def guess(x):
    random_number = random.randint(1, x)
    guess = int(input('your guess: '))
    if guess == random_number:
        print('yaay, you have guessed the correct number')
    else:
        while guess != random_number:
            guess = int(input('wrong number, guess again: '))
            if guess < random_number:
                print('oops the number you have guessed is lower than the answer')
            elif guess > random_number:
                print('tsk tsk tsk, it is too high')
        print('yaay, finally you guessed it')

        
guess(100)       
            
