# update a dictionary with users input
responses = {}
# create a flag
polling_active = True

while polling_active:
    # prompt for the users name
    name = input("\nWhat is your name? ")
    response = input("What mountain would you like to climb someday? ")
    # store the responses in the dictionary
    responses[name] = response
    # find out if anyone else will take the poll
    repeat = input("Would you like to let another person respond? (yes/no) ")
    if repeat == 'no':
        polling_active = False

# print out the poll results
print("\n---- Poll Results ----")
for name, response in responses.items():
    print(f"{name} would like to climb {response}.")