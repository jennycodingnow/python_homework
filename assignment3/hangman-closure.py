#Task 4

def make_hangman(secret_word):
    num_length = len(secret_word)
    guesses = [None]*num_length
    def hangman_closure(l):
        result = [guesses[i] == l if secret_word[i] == l else guesses[i] for i in range(num_length)]
        return result == secret_word
    return hangman_closure

print(make_hangman("apple")('a'))  # False