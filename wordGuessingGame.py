import random
def game():
    words = ['apple', 'banana', 'coconut', 'durian', 'grape', 'lemon', 'watermelon']
    word = random.choice(words)
    guess = input('please guess a alphabet/word: ')
    length = len(guess)
    


game()