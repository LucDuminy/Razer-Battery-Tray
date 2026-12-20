from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache

SIZE = 64   # canvas size in pixels; Windows scales it down

@lru_cache(maxsize=None)          # remembers results: same size in, same font object out
def get_font(size):
    try:
        return ImageFont.truetype("arialbd.ttf", size)
    except OSError:
        return ImageFont.load_default()

def colour_for(percent):
    if percent is None:
        return (150, 150, 150, 255)    # grey: no reading
    if percent > 30:
        return (60, 200, 90, 255)      # green, above 30%
    if percent > 15:
        return (255, 165, 0, 255)      # orange, above 15%
    return (230, 50, 50, 255)          # red, 15% or below


def make_icon(percent):
    text = "?" if percent is None else str(percent)

    img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))   # transparent canvas
    draw = ImageDraw.Draw(img)

    font_size = 34 if len(text) == 3 else 46              # "100" needs to be smaller
    
    font = get_font(font_size)

    # measure the text so we can centre it
    left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
    w, h = right - left, bottom - top
    x = (SIZE - w) / 2 - left
    y = (SIZE - h) / 2 - top

    draw.text((x, y), text, font=font, fill=colour_for(percent))
    return img


if __name__ == "__main__":
    for p in (100, 86, 45, 9, None):
        name = f"test_{p}.png"
        make_icon(p).save(name)
        print("saved", name)