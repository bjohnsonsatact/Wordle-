import random
import sys


def main():
    answer = getRandomWord()
    guess = input('Enter a 5 letter guess?\n')
    printGuessColors(guess, answer)

    attempts = 1

    while guess != answer:
        guess = input('Enter a 5 letter guess?\n')
        printGuessColors(guess, answer)
        attempts += 1
        if attempts > 5:
            break

    if guess == answer:
        print('You Won! That took ' + str(attempts) + ' guess(es).')
    elif attempts > 4:
        print('You lost. The answer was ' + answer + '.')


def printGuessColors(guess, answer):
    for i in range(len(guess)):
        color = letterColor(i, guess, answer)
        print(guess[i] + ' - ' + color)


def letterColor(index, guess, answer):
    if guess[index] == answer[index]:
        return 'Green'
    elif guess[index] not in answer:
        return 'Red'
    else:
        return 'Yellow'


def getRandomWord():
    if len(sys.argv) > 1:
        return sys.argv[1]
    else:
        file = open("words.txt", "r")
        words = [word.strip() for word in file.readlines()]
        return random.choice(words)


main()
