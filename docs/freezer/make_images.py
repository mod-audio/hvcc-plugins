"""Draws the manual's pictures of the Freezer pedal at 3x, from Jacube's high-resolution art (freezer_modgui_hires.zip,
2026-12-23). Positions and sizes are those of modgui/stylesheet.css, times 3; the jacks are MOD UI's own.

    python make_images.py <the zip's modgui folder>
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ART = Path(sys.argv[1])
S = 3
MARGIN = 22     # room for the jacks, left and right
FRAMES = 130    # in each knob strip
ORANGE = (245, 158, 11, 255)

bg = Image.open(ART / "bg.png").convert("RGBA").resize((258 * S, 482 * S), Image.LANCZOS)
strips = {"big": (Image.open(ART / "knob.png").convert("RGBA"), 60, 59),
          "small": (Image.open(ART / "knob_small.png").convert("RGBA"), 43, 42)}
switch = Image.open(ART / "switch.png").convert("RGBA")
KNOBS = {"attack": ("big", 36, 35), "decay": ("big", 153, 35), "dry": ("big", 36, 127), "wet": ("big", 153, 127),
         "layers": ("small", 105, 185), "vol": ("small", 104, 87)}
START = {"attack": 100 / 2000, "decay": 100 / 2000, "dry": 1, "wet": 1, "layers": 0, "vol": .8}


def pedal(jacks=True, mode="LATCH", **values):
    canvas = Image.new("RGBA", ((258 + 2 * MARGIN) * S, 482 * S), (0, 0, 0, 0))

    def put(image, x, y, w, h):
        canvas.alpha_composite(image.resize((w * S, h * S), Image.LANCZOS), ((x + MARGIN) * S, y * S))

    canvas.alpha_composite(bg, (MARGIN * S, 0))
    for name, value in {**START, **values}.items():
        kind, x, y = KNOBS[name]
        strip, w, h = strips[kind]
        fw, i = strip.width / FRAMES, round(value * (FRAMES - 1))
        put(strip.crop((round(i * fw), 0, round((i + 1) * fw), strip.height)), x, y, w, h)
    half = switch.width // 2
    left = half if mode == "MOMENT" else 0      # LATCH: the lever points right
    put(switch.crop((left, 0, left + half, switch.height)), 44, 225, 53, 35)
    if jacks:
        for name, x in (("audio-input", -65), ("audio-output", 235)):
            jack = Image.open(HERE / "art" / f"{name}.png").convert("RGBA")
            big = jack.resize((jack.width * S, jack.height * S), Image.LANCZOS)
            layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
            layer.paste(big, ((x + MARGIN) * S, 106 * S))
            canvas = Image.alpha_composite(canvas, layer)
    return canvas


def ring(image, cx, cy, rx, ry=None):
    ry = ry or rx
    big = Image.new("RGBA", (image.width * 2, image.height * 2), (0, 0, 0, 0))
    box = [(cx + MARGIN - rx) * S * 2, (cy - ry) * S * 2, (cx + MARGIN + rx) * S * 2, (cy + ry) * S * 2]
    ImageDraw.Draw(big).ellipse(box, outline=ORANGE, width=int(2.2 * S * 2))
    image.alpha_composite(big.resize(image.size, Image.LANCZOS))


def finger(image, cx, cy, r=13):
    big = Image.new("RGBA", (image.width * 2, image.height * 2), (0, 0, 0, 0))
    box = [(cx + MARGIN - r) * S * 2, (cy - r) * S * 2, (cx + MARGIN + r) * S * 2, (cy + r) * S * 2]
    ImageDraw.Draw(big).ellipse(box, fill=(255, 255, 255, 190), outline=(20, 20, 20, 255), width=S * 2)
    image.alpha_composite(big.resize(image.size, Image.LANCZOS))


def save(image, name, top=0, bottom=482):
    out = HERE / "images" / f"{name}.webp"
    image.crop((0, top * S, image.width, bottom * S)).save(out, "WEBP", quality=90, method=6)
    print(out.name, Image.open(out).size, out.stat().st_size // 1024, "KB")


def main():
    hero = pedal(jacks=False)
    save(hero.crop((MARGIN * S, 0, (MARGIN + 258) * S, 482 * S)), "freezer-cover")
    save(pedal(), "freezer-pedal")
    for mode in ("LATCH", "MOMENT"):
        p = pedal(mode=mode)
        ring(p, 70, 243, 32, 20)
        save(p, f"switch-{mode.lower()}", 176, 321)
    p = pedal()
    ring(p, 132, 395, 30)
    finger(p, 145, 409)
    save(p, "tap", 340, 450)
    p = pedal(wet=.72)
    ring(p, 66, 156, 33)
    ring(p, 183, 156, 33)
    save(p, "dry-wet", 18, 216)
    p = pedal(layers=2 / 5)
    ring(p, 126, 107, 23)
    ring(p, 127, 201, 46, 33)
    save(p, "layers-3", 76, 263)
    p = pedal(layers=1)
    ring(p, 127, 201, 46, 33)
    save(p, "layers-infinite", 76, 263)


if __name__ == "__main__":
    main()
