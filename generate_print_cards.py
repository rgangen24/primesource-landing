import os
import subprocess
import sys

import qrcode
from PIL import Image, ImageDraw, ImageFont

width, height = 1050, 600
bg_color = "#151515"
text_white = "#FFFFFF"
text_gray = "#A0A0A0"

font_path_bold = "C:/Windows/Fonts/segoeuib.ttf"
font_path_reg = "C:/Windows/Fonts/segoeui.ttf"

if not os.path.exists(font_path_bold):
    font_path_bold = "C:/Windows/Fonts/arialbd.ttf"
    font_path_reg = "C:/Windows/Fonts/arial.ttf"

font_title = ImageFont.truetype(font_path_bold, 90)
font_subtitle = ImageFont.truetype(font_path_reg, 40)
font_logo = ImageFont.truetype(font_path_bold, 70)
font_name = ImageFont.truetype(font_path_bold, 35)
font_small = ImageFont.truetype(font_path_reg, 25)

def draw_centered(draw, text, font, y_pos, color):
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    x_pos = (width - w) / 2
    draw.text((x_pos, y_pos), text, font=font, fill=color)

# === FRONT ===
img_front = Image.new('RGB', (width, height), color=bg_color)
d_front = ImageDraw.Draw(img_front)

draw_centered(d_front, "Prime Source", font_title, 220, text_white)
draw_centered(d_front, "Lead Generation Redefined", font_subtitle, 320, text_gray)

img_front.save("public/PRINT_READY_FRONT.png")

# === BACK ===
img_back = Image.new('RGB', (width, height), color=bg_color)
d_back = ImageDraw.Draw(img_back)

draw_centered(d_back, "PS", font_logo, 40, text_white)
draw_centered(d_back, "PRIME SOURCE", font_small, 120, text_white)

draw_centered(d_back, "Rishen Gangen | Founder", font_name, 200, text_white)
draw_centered(d_back, "+27 68 292 8882 | info@primesource.tech", font_small, 260, text_gray)
draw_centered(d_back, "www.primesource.tech", font_small, 300, text_gray)

qr = qrcode.QRCode(box_size=5, border=1)
qr.add_data('https://www.primesource.tech')
qr.make(fit=True)
qr_img = qr.make_image(fill_color="black", back_color="white").convert('RGB')

qr_w, qr_h = qr_img.size
qr_x = (width - qr_w) // 2
qr_y = 360
img_back.paste(qr_img, (qr_x, qr_y))

img_back.save("public/PRINT_READY_BACK.png")

print("Print files generated successfully in public folder.")
