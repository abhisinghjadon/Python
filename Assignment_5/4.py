'''Q4.Create a Python dictionary of 3 cities and their populations. Save it to "cities.json"
1. Then load the JSON and print each city and its population.
2. Ask the user for a new city & its population  - update this info in the json file.
'''
import json

with open("Assignment_5/cities.json", "r+") as f:
    data = json.load(f)
    
    print("--- Current Cities & Populations ---")
    for city, pop in data.items():
        print(f"{city}: {pop}")

    x = input("\nDo you want to add/update a city? Press 'Y': ").strip()
    if x.lower() == 'y':
        key = input("Enter the City Name: ").strip().title()
        value = input(f"Enter the Population in Lakhs of {key}: ").strip()

        data[key] = f"{value} Lakhs"

        f.seek(0)
        f.truncate()
        json.dump(data, f, indent=4, sort_keys=True)
        print("JSON updated successfully!")