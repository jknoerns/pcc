def describe_pet(pet_name,animal_type='dog'):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet('hampster','harry')
describe_pet('dog','willie')

describe_pet(animal_type='cat',pet_name='sammy')
describe_pet(pet_name='kiky',animal_type='bird')
describe_pet('harley')