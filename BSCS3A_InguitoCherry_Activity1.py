from PIL import Image, ImageDraw, ImageFont
import textwrap


IMAGE_PATH = "guy_floor.jpg"    
OUTPUT_PATH = "BSCS3A_InguitoCherry_Activity1.png"
FONT_PATH = "impact.ttf"

TOP_TEXT = "ME AFTER ONE GAME"
BOTTOM_TEXT = "TEAMMATES: NO REST"

img = Image.open(IMAGE_PATH).convert("RGBA")
W, H = img.size


CROP_TOP = 65
CROP_BOTTOM = 80
img = img.crop((0, CROP_TOP, W, H - CROP_BOTTOM))


W, H = img.size


overlay = Image.new("RGBA", img.size, (0, 0, 0, 120))  
img = Image.alpha_composite(img, overlay)


draw = ImageDraw.Draw(img)


def wrap_text(text, font, max_width):
    lines = []
    for line in text.split("\n"):
        lines.extend(textwrap.wrap(line, width=25))
    return lines


def draw_text(lines, y_pos, font, draw):
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        x = (W - w) / 2
        draw.text(
            (x, y_pos),
            line,
            font=font,
            fill="white",
            stroke_width=3,
            stroke_fill="black"
        )
        y_pos += h


font_top = ImageFont.truetype(FONT_PATH, int(H*0.08))
top_lines = wrap_text(TOP_TEXT.upper(), font_top, W-20)
draw_text(top_lines, 40, font_top, draw)


font_bottom = ImageFont.truetype(FONT_PATH, int(H*0.08))
bottom_lines = wrap_text(BOTTOM_TEXT.upper(), font_bottom, W-20)
bottom_height = sum([draw.textbbox((0,0), line, font=font_bottom)[3] -
draw.textbbox((0,0), line, font=font_bottom)[1] for line in bottom_lines])
draw_text(bottom_lines, H - bottom_height - 40, font_bottom, draw)


img = img.convert("RGB") 
img.save(OUTPUT_PATH)
print(f"✅ Meme saved as {OUTPUT_PATH}")
