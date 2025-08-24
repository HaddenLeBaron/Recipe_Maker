import json


with open("Recipe Card Generator.csv", "r") as file:
    lines = file.read()

# TODO check if url, then implement parsing for url

response = lines.split('",')

recipe_headers = response[0].split('"')[0].split(',')
ingredients = response[0].split('"')[1].splitlines()
directions = response[1].strip('"').splitlines()

with open("new_recipe.json", "w") as file:

    recipe_dict = {
        "title": recipe_headers[11],
        "serves": recipe_headers[12],
        "prep time": recipe_headers[13],
        "cook time": recipe_headers[14],
        "ingredients": ingredients,
        "directions": directions
    }


    json.dump(recipe_dict, file, indent=2)
