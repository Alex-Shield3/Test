hai = "Nǐ hǎo shìjiè"
hola = "Hola Mundo"
hello = "hello world"
Hallo = "Hallo Wereld"
language = input("Enter the language you want to see, s for spanish, m for mandarin, e for english,\nl for Limburgish")
if language == "s":
    print(hola)
elif language == "m":
    print(hai)
elif language == "e":
    print(hello)
elif language == "l":
    print(Hallo)
else:
    print("This language is not available")
