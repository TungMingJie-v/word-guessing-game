import random
def game():
    words = ['apple', 'banana', 'coconut', 'durian', 'grape', 'lemon', 'watermelon']
    word = random.choice(words)
    print (word)
    word2 = ''
    for i in word:
        word2 += '-'
    print(word2)
    while(True):
        guess = input('\nplease guess an alphabet/word: ')
        if guess == word:
            print('you got the word')
            break
        else:
            if guess in word:
                index = 1
                for char in word:
                    if guess == char:
                        word2 = word2[:index-1] + guess + word2[index:]
                    index += 1
                print(word2)
                if word2 == word:
                    print('you got it right')
                    break
            else:
                print(f'{guess} is not inside the word, {word2}')
            


game()