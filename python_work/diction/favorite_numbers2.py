# people with more than one favorite number
favorite_numbers = {
    "samo": [27, 181, 99],
    "andy": [44, 9],
    "keith": [25],
    "robert": [66, 72, 899, 101],
}

for name, numbers in favorite_numbers.items():
    if len(numbers) == 1:
        print(f"{name}'s favorite number:")
        print(f"\t{numbers[0]}")
    else:
        print(f"{name}'s favorite numbers:")
        for number in numbers:
            print(f"\t{number}")