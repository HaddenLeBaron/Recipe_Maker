from PIL import Image, ImageDraw, ImageFont
import json
import math
from fpdf import FPDF

# TODO fix function for the back so it works with new_recipe

RECIPE_JSON = "new_recipe.json"

# set font to Times New Roman
font_path = "C:\\Windows\\Fonts\\times.ttf"
header_font = ImageFont.truetype(font_path, size=130)
h2_font = ImageFont.truetype(font_path, size=90)
label_font = ImageFont.truetype(font_path, size=45)

# initialize card object and prepare for drawing
card = Image.new("RGB", (1800,1200), color="white")
draw = ImageDraw.Draw(card)
# initialize object for drawing the back side of the card.
card_back = Image.new("RGB", (1800,1200), color="white")
draw_back = ImageDraw.Draw(card_back)

def get_text_center(width_of_space, string, font):
    length_px = draw.textlength(string, font)
    text_center = int(width_of_space/2 - (length_px/2))
    return text_center

center_recipe = get_text_center(1800, "RECIPE", header_font)
draw.text((center_recipe,50), "RECIPE", fill="black", font=header_font)

draw.text((85, 200), ("TITLE:  " + 67*". "), fill="black", font=label_font)
draw.text((85, 300), ("SERVES:  " + 10*". "), fill="black", font=label_font)
draw.text(((1800-170)/3,300), ("PREP TIME:   " + 14*". "), fill="black", font=label_font)
draw.text(((2*1800-170)/3,300), ("COOK TIME:   " + 13*". "), fill="black", font=label_font)

center_ingredients = get_text_center(1800, "INGREDIENTS", label_font)
draw.text((center_ingredients, 450), "INGREDIENTS:", fill="black", font=label_font)

start_y = 550
for i in range(7):
    draw.text((85, start_y), (35*". " + "      " + 36*". "), fill="black", font=label_font)
    start_y += 80

######################## fancy plant #########################################
draw.line([(85, 125), (640, 125)], fill="black", width=3)
draw.line([(1165, 125), (1720, 125)], fill="black", width=3)

ellipse_img = Image.new("RGBA", (300, 200), (0, 0, 0, 0))
draw_ellipse = ImageDraw.Draw(ellipse_img)
draw_ellipse.ellipse((50, 50, 70, 60), fill="black", width=3)
rotated = ellipse_img.rotate(35, expand=True)

def draw_leaves(beg_x, beg_y, number, side, distance=50):
    for i in range(number):
        side.paste(rotated, (beg_x, beg_y), rotated)
        beg_x += distance

# left side bottom
draw_leaves(15, -50, 11, card)
#right side top
draw_leaves(1105, -66, 11, card)

rotated = ellipse_img.rotate(-35, expand=True)

# left side top
draw_leaves(-20, 37, 11, card)
# right side bottom
draw_leaves(1070, 54, 11, card)

# left end
card.paste(ellipse_img, (14, 70), ellipse_img)
# right end
card.paste(ellipse_img, (1658, 70), ellipse_img)

def get_smaller_font_size(string_length, target_length):
    if string_length <= target_length:
        return 45
    length_to_max = string_length / target_length
    new_font_size = math.floor(45 / length_to_max)
    return new_font_size


# Add in recipe to the card
with open(RECIPE_JSON, "r") as file:
    data = json.load(file)
    draw.text((250, 190), data["title"], fill="black", font=label_font)
    draw.text((300, 285), data["serves"], fill="black", font=label_font)
    draw.text((830, 285), data["prep time"], fill="black", font=label_font)
    draw.text((1450, 285), data["cook time"], fill="black", font=label_font)
    start_y = 530
    assert len(data["ingredients"]) < 17, f"Too many ingredients! Found {len(data["ingredients"])} (max is 16)."
    for i in range(len(data["ingredients"])):
        if i % 2 == 0:
            x = 95
            start_y = i / 2 * 80 + 530
        elif i % 2 == 1:
            x = 930
        string_len = draw.textlength(data["ingredients"][i], label_font)
        if string_len >= 765:
            smaller_font = get_smaller_font_size(string_len, 765)
            custom_font_size = ImageFont.truetype(font_path, size=smaller_font)
            draw.text((x, start_y), data["ingredients"][i], fill="black", font=custom_font_size)
        else:
            draw.text((x, start_y), data["ingredients"][i], fill="black", font=label_font)

# make sure x remains at 95 for directions regardless of whether ingredients has an odd or even length.
x = 95
card.save(f"{RECIPE_JSON.split('.')[0]}_front.png")
################# end fancy plant for front ###############################

center_directions = get_text_center(1800, "DIRECTIONS", h2_font)
draw_back.text((center_directions, 50), "DIRECTIONS", fill="black", font=h2_font)

start_y = 180
for i in range(12):
    draw_back.text((85, start_y), (74*". "), fill="black", font=label_font)
    start_y += 80

draw_back.line([(85, 100), (600, 100)], fill="black", width=3)
draw_back.line([(1205, 100), (1720, 100)], fill="black", width=3)

# top left
draw_leaves(-42, 13, 11, card_back)
# bottom right
draw_leaves(1100, 28, 10, card_back)
# extra leaf bottom right
card_back.paste(rotated, (1584, 29), rotated)


rotated = ellipse_img.rotate(35, expand=True)
# bottom left
draw_leaves(40, -74, 10, card_back)
# extra leaf bottom left
card_back.paste(rotated, (5, -74), rotated)
# top right
draw_leaves(1133, -90, 11, card_back)


# left end
card_back.paste(ellipse_img, (14, 45), ellipse_img)
# right end
card_back.paste(ellipse_img, (1668, 45), ellipse_img)


# add in directions to the card
with open(RECIPE_JSON, "r") as file:
    data = json.load(file)
    start_y = 165
    for i in range(len(data["directions"])):
        current_line = data["directions"][i]
        string_len = draw_back.textlength(current_line, label_font)
        if string_len >= 1650:
            if string_len > 2000:
                length_of_half = len(current_line) // 2
                front_half = current_line[:length_of_half]
                end_half = current_line[length_of_half:]
                where_to_cut = -1
                for i in range(length_of_half):
                    if front_half[::-1][i] == " ":
                        where_to_cut = length_of_half - i
                        break
                    if end_half[i] == " ":
                        where_to_cut = length_of_half + i
                        break
                # these need to go on separate lines
                front_half = current_line[:where_to_cut]
                end_half = current_line[where_to_cut:]
                for half in [front_half, end_half]:
                    string_len = draw_back.textlength(half, label_font)
                    smaller_font = get_smaller_font_size(string_len, 1650)
                    custom_font_size = ImageFont.truetype(font_path, size=smaller_font)
                    draw_back.text((x, start_y), half, fill="black", font=custom_font_size)
                    start_y += 80

            else:
                smaller_font = get_smaller_font_size(string_len, 1650)
                custom_font_size = ImageFont.truetype(font_path, size=smaller_font)
                draw_back.text((x, start_y), data["directions"][i], fill="black", font=custom_font_size)
        else:
            draw_back.text((x, start_y), data["directions"][i], fill="black", font=label_font)
            start_y += 80
card_back.save(f"{RECIPE_JSON.split('.')[0]}_back.png")



pdf = FPDF(unit="in")
pdf.add_page()
pdf.image("new_recipe_front.png", x=1.25, y=1, w=6, h=4)
pdf.rect(1.25, 1, 6, 4)
pdf.image("recipe_card_front.png", x=1.25, y=6, w=6, h=4)
pdf.rect(1.25, 6, 6, 4)

pdf.add_page()
pdf.image("new_recipe_back.png", x=1.25, y=1, w=6, h=4)
pdf.image("recipe_card_back.png", x=1.25, y=6, w=6, h=4)

pdf.output("output.pdf")

