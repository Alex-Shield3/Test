hai = "Nǐ hǎo shìjiè"
hola = "Hola Mundo"
hello = "hello world"

language = input("Enter the language you want to see, s for spanish, m for mandarin, e for english")
if language == "s":
    print(hola)
elif language == "m":
    print(hai)
elif language == "e":
    print(hello)
else:
    print("This language is not available")
