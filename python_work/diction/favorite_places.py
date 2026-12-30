# dict of people and their favorite places
favorite_places = {
    "Michelle": ["Tokyo", "Melbourne", "Nambia"],
    "John": ["Sedona", "New York City"],
    "David": ["Peconic", "Portland"]
}

for name, places in favorite_places.items():
    print(f"{name}'s favorite places:")
    for place in places:
        print(f"\t{place}")