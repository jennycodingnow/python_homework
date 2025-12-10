#Task 4
def make_hangman(secret_word):
    guesses = []
    def hangman_closure(l):
        guesses.append(l)
        result = ""
        for i in range(len(secret_word)):
            if secret_word[i] in guesses:
                result += secret_word[i]
            else:
                result += "_"
        print(result)
        for char in secret_word:
            if char not in guesses:
                return False
        return True
    return hangman_closure

if __name__ == "__main__":
    secret = input("Enter a secret word: ").lower()
    playgame = make_hangman(secret)

    while True:
        userinput = input("Enter quit or guess a letter: ").lower()
        if userinput == 'quit':
            print("Game quit. The secret word was:", secret)
            break
        if playgame(userinput):
            print("Great! You've guessed the word:", secret)
            break