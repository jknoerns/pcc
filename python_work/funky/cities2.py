def city_country(city_name,country):
    """Returns a formated string of the city and country."""
    cc_join = f"{city_name}, {country}"
    return cc_join.title()

cc = city_country('new york','united states of america')
print(cc)

cc = city_country('melbourne','australia')
print(cc)

cc = city_country('london','united kingdom')
print(cc)