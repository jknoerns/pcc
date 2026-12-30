prompt = "\nPlease enter each topping you would like on your pizza."
prompt += "\n(Enter 'quit' when all desired toppings have been entered.)"

while True:
    topping = input(prompt)

    if topping == 'quit':
        break

    print(f"Adding {topping} to your pizza!")