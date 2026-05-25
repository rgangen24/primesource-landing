import os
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

# Reduced font sizes to look elegant and match the reference exactly
font_title = ImageFont.truetype(font_path_bold, 65)
font_subtitle = ImageFont.truetype(font_path_reg, 30)

def draw_centered(draw, text, font, y_pos, color):
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    x_pos = (width - w) / 2
    draw.text((x_pos, y_pos), text, font=font, fill=color)

# === FRONT ===
img_front = Image.new('RGB', (width, height), color=bg_color)
d_front = ImageDraw.Draw(img_front)

# Centered vertically together
draw_centered(d_front, "Prime Source", font_title, 250, text_white)
draw_centered(d_front, "Lead Generation Redefined", font_subtitle, 330, text_gray)

img_front.save("public/PRINT_READY_FRONT.png")
print("Front card updated.")
