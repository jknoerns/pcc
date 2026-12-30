# use three differnt methods to exit a while loop

# method one, conditional test
current_number = 0
print("\nThis loop will run until the condition is False.")
print("The condition will be false when current number is")
print("no longer less than 21.\n")
while current_number < 21:
    print(f"Variable current_number is {current_number} and still less than 21.")
    current_number += 1

print(f"We are out of the loop! current_number is {current_number}")

# method two, check a variable
looping = True
timer = 15
print("\nThis loop will run until var 'looping' is False.")
print(f"Var looping is currently {looping}.")
print("\nThis loop will end when the bomb timer expires!")
while looping:
    print(f"Counting down .. {timer}")
    timer -= 1
    if timer == 0:
        looping = False

print("\nNo more time...BOOM!")
print(f"Var looping is: {looping}, var timer is: {timer}.")

# method three, break out
print("\nThis loop is set to True and can only exit via break!")
print("To break, enter 'quit'.")
while True:
    breaker = input("Keep looping until I see 'quit'! ")
    if breaker == 'quit':
        break
    print("and we continue on...")

print("Glad you gave up, bye!")