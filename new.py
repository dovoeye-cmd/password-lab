def convert_text(text):
    print("Uppercase:", text.upper())
    print("Lowercase:", text.lower())


convert_text("Hello World")


import random

def generate_number():
    number = random.randint(0, 100)
    print("Random number:", number)


generate_number()


text = input("Enter some text: ")

for letter in text:
    if letter.isalpha():
        print(letter, "is a letter")

print("Total characters:", len(text))



text = input("Enter some text: ")

print("\n--- TEXT SIZE ---")

if len(text) > 10:
    print("The text is long")
else:
    print("The text is short")

print("\n--- TEXT CASE ---")

if text.isupper():
    print("The text is UPPERCASE")
elif text.islower():
    print("The text is LOWERCASE")
else:
    print("The text contains mixed uppercase and lowercase letters")




#for loop#
for i in range(3):
    print("Generating password...")


    #while loop#
    password = ""

while password != "python123":
    password = input("Enter your password: ")

print("Access granted!")


#Random liberary#
import random

number = random.randint(1, 10)

print(number)

#secrets liberary#
import secrets
import string

password = ''.join(
    secrets.choice(string.ascii_letters + string.digits)
    for i in range(12)
)

print(password)

#append#
letters = []

letters.append("H")
letters.append("e")
letters.append("l")
letters.append("l")
letters.append("o")

print(letters)

#join#
letters = ["H", "e", "l", "l", "o"]

word = "".join(letters)

print(word)

#secrets.SystemRandom().shuffle(my_list)#
import secrets

my_list = ["A", "B", "C", "D", "E"]

secrets.SystemRandom().shuffle(my_list)

print(my_list)