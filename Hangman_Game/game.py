import random

# words=['AKSHAYA','DIVYA','DEVIKA','RANJITH']
f=open('words.txt')
data=f.readline()
words=data.split()
word=random.choice(words)

total_chances=7
guessed_word='-'*len(word)

while total_chances!=0:
    print(guessed_word)
    letter=input('Guess a letter:').upper()
    if letter in word:
        for ind in range(len(word)):
            if word[ind]==letter:
                guessed_word=guessed_word[:ind]+letter+guessed_word[ind+1:]
        if guessed_word==word:
            print("Congratulations!! you won...") 
            break
    else:
        total_chances-=1
        print("Incorrect Guess")
        print("Remaining Chances are:",total_chances)
else:
    print("Game Over!!")
    print("You Lost..")
    print('The correct word is:',word)