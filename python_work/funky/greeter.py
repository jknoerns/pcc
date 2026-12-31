def greet_user(username):
    """Displays a simple greeting"""
    print(f"Hello, {username.title()}!")

names = ['john', 'michelle', 'gus', 'ruchit', 'sorin', 'dave']

for name in names:
    greet_user(name)