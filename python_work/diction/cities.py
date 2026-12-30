# dict of cities and some facts
cities ={
    "New York": {
        "country": "United States of America",
        "population": 8584629,
        "ranking": "1st",
    },
    "Paris": {
        "country": "France",
        "population": 66746401,
        "ranking": "3rd",
    },
    "Tokyo": {
        "country": "Japan",
        "population": 14254039,
        "ranking": "9th",
    },
}

for city, facts in cities.items():
    print(f"In the city {city}")
    for k,v in facts.items():
        print(f"\tThe {k} is {v}")