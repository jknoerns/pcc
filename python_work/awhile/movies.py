prompt = "\nPlease enter your age to determine the movie price."
prompt += "\n(Enter 'quit' when all movie lovers are done.) "

while True:
    age = input(prompt)
    if age == 'quit':
        print("Thanks for coming to the movies!")
        break
    else:
        if int(age) < 3:
            print("You are so young you can attend the movie for free!")
        elif int(age) >= 3 and int(age) < 13:
            print("Your ticket price is $10.")
        elif int(age) > 12:
            print("Your ticket price is $15.")