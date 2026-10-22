"""Ritar appikonerna icon-192.png och icon-512.png (kör: python scripts/ikoner.py)."""
from PIL import Image, ImageDraw

def rita(storlek):
    s = storlek / 512
    img = Image.new("RGB", (storlek, storlek), "#12141b")
    d = ImageDraw.Draw(img)
    # Sol som går upp
    d.ellipse([136 * s, 120 * s, 376 * s, 360 * s], fill="#f0c04a")
    d.rectangle([0, 300 * s, storlek, storlek], fill="#12141b")
    # Röd linje (tunnelbanan) under horisonten
    d.rounded_rectangle([96 * s, 330 * s, 416 * s, 372 * s], radius=21 * s, fill="#d71d24")
    return img

for n in (192, 512):
    rita(n).save(f"icon-{n}.png")
