# poll for a place to visit, add to dictionary
# print the results

responses = {}
active_poll = True

while active_poll:
    name = input("\nWhat is your name? ")
    response = input("If you could visit one plase in the world"
                     "where would you go? ")
    responses[name] = response

    repeat = input("Would you like to let another person respond? (yes/no) ")
    if repeat == 'no':
        active_poll = False

print("\n----- Polling Results -----")
for name, response in responses.items():
    print(f"{name.title()} would love to go to {response.title()}.")