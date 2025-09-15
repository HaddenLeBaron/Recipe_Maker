import json


with open("Recipe Card Generator.csv", "r") as file:
    lines = file.read()

# TODO check if url, then implement parsing for url

response = lines.split('",')

all_recipes = response[9:]

recipes_separate = []
for i in range(len(all_recipes) // 8):
    recipes_separate.append(all_recipes[8*i:8*(i+1)])

recipes_dict = {}
for i in range(len(recipes_separate)):
    recipe_list = recipes_separate[i]
    recipes_dict[i] = {
        "title": recipe_list[2],
        "serves": recipe_list[3],
        "prep time": recipe_list[4],
        "cook time": recipe_list[5],
        "ingredients": recipe_list[6].split('"')[1].splitlines(),
        "directions": recipe_list[7].strip('"').splitlines()
    }

print(recipes_dict)

with open("new_recipe.json", "w") as file:
    json.dump(recipes_dict, file, indent=2)
