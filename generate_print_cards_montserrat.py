import os
import urllib.request
import subprocess
import sys

import qrcode
from PIL import Image, ImageDraw, ImageFont

width, height = 1050, 600
bg_color = "#151515"
text_white = "#FFFFFF"

# Try downloading Montserrat from the static folder
fonts_to_dl = {
    "Montserrat-Bold.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/static/Montserrat-Bold.ttf",
    "Montserrat-SemiBold.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/static/Montserrat-SemiBold.ttf",
    "Montserrat-Medium.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/static/Montserrat-Medium.ttf",
    "Montserrat-Regular.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/static/Montserrat-Regular.ttf",
    "Montserrat-Light.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/static/Montserrat-Light.ttf"
}

try:
    for font_name, url in fonts_to_dl.items():
        if not os.path.exists(font_name):
            urllib.request.urlretrieve(url, font_name)
    font_bold_path = "Montserrat-Bold.ttf"
    font_semi_path = "Montserrat-SemiBold.ttf"
    font_med_path = "Montserrat-Medium.ttf"
    font_reg_path = "Montserrat-Regular.ttf"
    font_light_path = "Montserrat-Light.ttf"
except Exception as e:
    print("Could not download Montserrat. Falling back to Segoe UI / Arial.")
    font_bold_path = "C:/Windows/Fonts/segoeuib.ttf" if os.path.exists("C:/Windows/Fonts/segoeuib.ttf") else "C:/Windows/Fonts/arialbd.ttf"
    font_semi_path = font_bold_path
    font_med_path = "C:/Windows/Fonts/segoeui.ttf" if os.path.exists("C:/Windows/Fonts/segoeui.ttf") else "C:/Windows/Fonts/arial.ttf"
    font_reg_path = font_med_path
    font_light_path = font_med_path

# 1pt is ~4.16px at 300dpi
font_front_title = ImageFont.truetype(font_semi_path, 90) # ~21pt
font_front_sub = ImageFont.truetype(font_light_path, 37) # ~9pt

font_logo = ImageFont.truetype(font_bold_path, 70) 
font_back_title = ImageFont.truetype(font_med_path, 29) # ~7pt
font_name = ImageFont.truetype(font_reg_path, 45) # ~11pt
font_title = ImageFont.truetype(font_light_path, 45) # ~11pt
font_contact = ImageFont.truetype(font_light_path, 31) # ~7.5pt

def draw_centered(draw, text, font, y_pos, color):
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    x_pos = (width - w) / 2
    draw.text((x_pos, y_pos), text, font=font, fill=color)
    
def draw_centered_split(draw, text1, font1, text2, font2, y_pos, color, separator=" | "):
    bbox1 = draw.textbbox((0, 0), text1, font=font1)
    w1 = bbox1[2] - bbox1[0]
    
    bbox_sep = draw.textbbox((0, 0), separator, font=font1)
    w_sep = bbox_sep[2] - bbox_sep[0]
    
    bbox2 = draw.textbbox((0, 0), text2, font=font2)
    w2 = bbox2[2] - bbox2[0]
    
    total_w = w1 + w_sep + w2
    start_x = (width - total_w) / 2
    
    draw.text((start_x, y_pos), text1, font=font1, fill=color)
    draw.text((start_x + w1, y_pos), separator, font=font1, fill=color)
    draw.text((start_x + w1 + w_sep, y_pos), text2, font=font2, fill=color)

# === FRONT ===
img_front = Image.new('RGB', (width, height), color=bg_color)
d_front = ImageDraw.Draw(img_front)

draw_centered(d_front, "Prime Source", font_front_title, 250, text_white)
# Simulate tracking (letter-spacing)
sub_text = "L E A D   G E N E R A T I O N   R E D E F I N E D"
draw_centered(d_front, sub_text, font_front_sub, 350, text_white)

img_front.save("public/PRINT_READY_FRONT.png")

# === BACK ===
img_back = Image.new('RGB', (width, height), color=bg_color)
d_back = ImageDraw.Draw(img_back)

draw_centered(d_back, "PS", font_logo, 60, text_white)
draw_centered(d_back, "PRIME SOURCE", font_back_title, 140, text_white)

draw_centered_split(d_back, "Rishen Gangen", font_name, "Founder", font_title, 230, text_white)

draw_centered(d_back, "+27 68 292 8882 | info@primesource.tech", font_contact, 300, text_white)
draw_centered(d_back, "www.primesource.tech", font_contact, 340, text_white)

qr = qrcode.QRCode(box_size=5, border=1)
qr.add_data('https://www.primesource.tech/about')
qr.make(fit=True)
qr_img = qr.make_image(fill_color="black", back_color="white").convert('RGB')

qr_w, qr_h = qr_img.size
qr_x = (width - qr_w) // 2
qr_y = 400
img_back.paste(qr_img, (qr_x, qr_y))

img_back.save("public/PRINT_READY_BACK.png")

print("Print files with exact typography generated successfully.")
