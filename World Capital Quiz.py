import random

print("\nWelcome to the World Capital Quiz!")

user_name = input("\nIf you would like to proceed with this game, please type your name here: ")

print(f"\nBrilliant, {user_name}! Let's get started!")

country_names = {
    'canada': 'ottawa',
    'france': 'paris',
    'japan': 'tokyo',
    'brazil': 'brasilia',
    'india': 'new delhi',
    'germany': 'berlin',
    'australia': 'canberra',
    'kenya': 'nairobi',
    'mexico': 'mexico city',
    'egypt': 'cairo',
    'south korea': 'seoul',
    'italy': 'rome',
    'russia': 'moscow',
    'china': 'beijing',
    'spain': 'madrid', 
}

countries = list(country_names.keys())
capitals = (country_names.values())
random.shuffle(countries)

score = 0

for country in countries:
    user_answer = input(f"\nWhat is the capital of {country.title()}?: ")
    if user_answer.strip().lower() == country_names[country]:
        score += 1
        print("\nGreat Job!")
    else:
        print(f"\nWrong answer. The correct answer is {country_names[country].title()}.")
    print("\nHere is the next country:")

print(f"\nCongratulations, {user_name}! You finsished the quiz answering {score}/15 correctly.\n")