def make_shirt(size='large',message='I love Python'):
    print(f"\nYou requested a {size} t-shirt.")
    print("You also requested the following message:")
    print(message)


make_shirt()
make_shirt('x-large')
make_shirt(size='medium')
make_shirt('small','Ask me about Python')
make_shirt(size='medium',message='My network runs on Python')