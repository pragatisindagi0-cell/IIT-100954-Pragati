#Q1:
#Write a Python program that takes a sentence from the user and prints:
#Number of characters
#Number of words
#Number of vowels
#Hint: Use split(), loops, and vowel checking.


sentence = input("enter a sentences :")
characters = len(sentence)
words = sentence.split()
word_count = len(words)
vowels = "aeiouAEIOU"
vowel_count = 0
for ch in sentence:
    if ch in vowels:
        vowel_count +=1

print("number of characters :", characters)
print("numbers of words :",word_count)
print ("numbers of vowels:",vowel_count)
