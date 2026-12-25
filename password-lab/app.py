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

if len(text) > 10:
    print("The text is long")
else:
    print("The text is short")


    text = input("Enter some text: ")

if text.isupper():
    print("The text is UPPERCASE")

elif text.islower():
    print("The text is LOWERCASE")

else:
    print("The text contains mixed uppercase and lowercase letters")