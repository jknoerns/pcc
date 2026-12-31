# remove all cats from a list
pets = ['dog', 'cat', 'goldfish', 'cat', 'rabit', 'cat']
print("\nStarting list of pets.")
print(pets)

while 'cat' in pets:
    pets.remove('cat')

print("\nModified list of pets.")
print(pets)