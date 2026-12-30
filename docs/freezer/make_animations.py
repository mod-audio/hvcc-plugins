"""Animations for the Freezer manual, drawn (not recorded) with Jacube's own pedal art. WebP only.

What they show follows Jacube's patch (plugins/BatteryNotIncluded-Freezer/plugin.pd):
- Latch: a press shorter than 1000 ms starts a one-second recording when released; at 1000 ms it stops and erases all.
- Moment: the press starts the recording; the release fades the sound out over DECAY.
- the loop's own soft start is about half a second (raised cosine over the one-second loop).
- layers ("pd volmanager"): newest 1; then VOL; then each one the previous to the power 2.2 (3 layers); past the number, 0.
- infinite: one loop; each recording takes in the previous one times VOL.

usage: uv run --with pillow python make_animations.py <the zip's modgui folder> <modes|layers> [still seconds out.png]
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import make_images as art

FPS = 20
W, H = 1200, 540
BG, PANEL, LINE = (14, 34, 51), (9, 22, 35), (37, 67, 90)
INK, MUTED, REC = (234, 246, 255), (157, 184, 204), (255, 138, 107)
FREEZES = [(143, 208, 255), (120, 150, 255), (190, 150, 255), (110, 225, 205), (255, 205, 120)]
FONT = "/System/Library/Fonts/Avenir Next.ttc"
CACHE = {}
PX, PY, PH = 34, 62, 440        # the pedal, on the left
PW = round(PH * 258 / 482)


def font(size, bold=False):
    if (size, bold) not in CACHE:
        CACHE[size, bold] = ImageFont.truetype(FONT, size, index=2 if bold else 0)
    return CACHE[size, bold]


def ease(x):
    x = min(max(x, 0.), 1.)
    return x * x * (3 - 2 * x)


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def pedal(key, **kw):
    if key not in CACHE:
        p = art.pedal(jacks=False, **kw)
        m = art.MARGIN * art.S
        CACHE[key] = p.crop((m, 0, m + 258 * art.S, 482 * art.S)).resize((PW, PH), Image.LANCZOS)
    return CACHE[key]


def sheet(title, sub, image, ring, foot):
    """foot: 0..1, how far the finger is on the footswitch; ring: (cx, cy, rx, ry) in the stylesheet's pixels"""
    im = Image.new("RGBA", (W, H), BG + (255,))
    im.alpha_composite(image, (PX, PY))
    k = PH / 482
    over = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
    o = ImageDraw.Draw(over)
    cx, cy, rx, ry = ring
    o.ellipse([2 * (PX + (cx - rx) * k), 2 * (PY + (cy - ry) * k), 2 * (PX + (cx + rx) * k), 2 * (PY + (cy + ry) * k)], outline=art.ORANGE, width=6)
    if foot > 0:
        fx, fy, r = PX + 132 * k, PY + (397 + 50 * (1 - foot)) * k, 25 - 4 * (foot >= 1)
        o.ellipse([2 * (fx - r), 2 * (fy - r), 2 * (fx + r), 2 * (fy + r)], fill=(255, 255, 255, int(200 * min(foot * 2, 1))), outline=(20, 20, 20, int(255 * foot)), width=4)
    im.alpha_composite(over.resize((W, H), Image.LANCZOS))
    d = ImageDraw.Draw(im)
    d.text((320, 44), title, font=font(30, True), fill=INK, anchor="lm")
    d.text((320, 88), sub, font=font(21), fill=MUTED, anchor="lm")
    d.text((W - 20, H - 14), "illustration", font=font(14), fill=(100, 128, 148), anchor="rm")
    return im, d


def finger(t, presses):
    """0..1: down while pressed, coming and going around it"""
    best = 0.
    for a, b in presses:
        if a <= t <= b:
            return 1.
        near = a - t if t < a else t - b
        best = max(best, .99 * (1 - ease(near / .35)))
    return best


# ---- Latch and Moment ------------------------------------------------------------------------------------------------

FADE_IN = .5
# sounds: (colour, start, end of full level, silent at)
SCENES = [
    {"name": "Latch", "mode": "LATCH", "length": 11.5, "press": [(1., 1.25), (5., 5.25), (8.4, 10.1)],
     "rec": [(1.25, 2.25), (5.25, 6.25)], "sound": [(0, 1.25, 5.25, 6.0), (1, 5.25, 9.4, 10.1)],
     "say": [(0, "Play a chord, then tap the footswitch and let it ring."), (1.25, "Tap: it records the next second and holds it."),
             (4.4, "Tap again: the new sound replaces the old one."), (7.9, "Hold for more than 1 second: it stops.")]},
    {"name": "Moment", "mode": "MOMENT", "length": 11., "press": [(1., 5.), (7.4, 9.)],
     "rec": [(1., 2.), (7.4, 8.4)], "sound": [(0, 1., 5., 6.5), (1, 7.4, 9., 10.5)],
     "say": [(0, "Play a chord, then press the footswitch and keep it down."), (1., "Press: it records the next second and plays it as it comes in."),
             (2.6, "Keep holding: the sound stays."), (5., "Release: it fades out over the DECAY time."), (7., "Press again for a new sound.")]}]
LX0, LX1 = 480, 1170


def modes(t):
    s = SCENES[0]
    if t >= s["length"]:
        t -= s["length"]
        s = SCENES[1]
    say = [text for at, text in s["say"] if at <= t][-1]
    im, d = sheet(s["name"], say, pedal(s["mode"], mode=s["mode"]), (70, 243, 34, 23), finger(t, s["press"]))
    x = lambda v: LX0 + v / 11.5 * (LX1 - LX0)
    rows = [("Footswitch", 130, 54), ("Records", 204, 54), ("You hear", 278, 200)]
    for label, y, h in rows:
        d.text((320, y + h / 2), label, font=font(20, True), fill=MUTED, anchor="lm")
        d.rounded_rectangle((LX0 - 8, y, LX1 + 8, y + h), 8, fill=PANEL)
    for sec in range(1, 12):
        for _, y, h in rows:
            d.line((x(sec), y + 4, x(sec), y + h - 4), fill=(20, 42, 60), width=1)

    def bar(a, b, y, h, color):
        if t > a:
            d.rounded_rectangle((x(a), y + 10, max(x(min(b, t)), x(a) + 3), y + h - 10), 5, fill=color)
    for a, b in s["press"]:
        bar(a, b, 130, 54, INK)
    for a, b in s["rec"]:
        bar(a, b, 204, 54, REC)
        if a <= t <= b:
            d.ellipse((430, 221, 450, 241), fill=REC)
    top, base = 296, 466
    for c, a, full, end in s["sound"]:
        if t <= a:
            continue
        pts = []
        for i in range(161):
            v = a + (min(t, end) - a) * i / 160
            g = ease((v - a) / FADE_IN) * (1 - ease((v - full) / (end - full)) if v > full else 1)
            pts.append((x(v), base - g * (base - top)))
        color = FREEZES[c]
        layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(layer).polygon(pts + [(pts[-1][0], base), (pts[0][0], base)], fill=color + (150,))
        im.alpha_composite(layer)
        d = ImageDraw.Draw(im)
        d.line(pts, fill=color, width=3)
        if t > a + 2.1:
            d.text((x(a + .75), base - 24), f"sound {c + 1}", font=font(18, True), fill=INK, anchor="lm")
    d.line((x(t), 126, x(t), 482), fill=INK, width=2)
    return im.convert("RGB")


# ---- layers ----------------------------------------------------------------------------------------------------------

VOL, GAP = .8, 1.35
SETS = [("1", 1, 3, "LAYERS at 1", "Each new freeze replaces the one before."),
        ("3", 3, 5, "LAYERS at 3", "The three newest play together. The fourth freeze pushes out the first."),
        ("∞", 6, 5, "LAYERS at ∞", "Every freeze stays in the sound, a little quieter each time.")]
L_LEN = [.5 + n * GAP + .9 for _, _, n, _, _ in SETS]


def gain(setting, age):
    if age < 0:
        return 0.
    if setting == 6:
        return VOL ** age
    if age >= setting:
        return 0.
    return 1. if age == 0 else VOL if age == 1 else VOL ** 2.2


def layers(t):
    k = 0
    while k < len(SETS) - 1 and t >= L_LEN[k]:
        t -= L_LEN[k]
        k += 1
    shown, setting, count, title, sub = SETS[k]
    taps = [.5 + i * GAP for i in range(count)]
    im, d = sheet(title, sub, pedal("layers" + shown, layers=(setting - 1) / 5), (127, 201, 46, 33), finger(t, [(a, a + .12) for a in taps]))
    x0, cw, top, base = 350, 164, 190, 440
    d.rounded_rectangle((320, 126, 1170, 496), 12, fill=PANEL)
    d.text((340, 152), "WHAT YOU HEAR" + (": one loop, with every freeze in it" if setting == 6 else ""), font=font(17, True), fill=MUTED, anchor="lm")
    d.text((1150, 152), "VOL at 80 %", font=font(17, True), fill=MUTED, anchor="rm")
    d.line((340, base, 1150, base), fill=LINE, width=2)
    done = [a + .12 for a in taps if t >= a + .12]
    n = len(done)
    levels = []
    for i in range(count):
        before, after = gain(setting, n - 2 - i), gain(setting, n - 1 - i)
        m = ease((t - done[-1]) / .5) if n else 0
        levels.append(before + (after - before) * m if n else 0.)
    if setting == 6 and n:
        d.rounded_rectangle((x0 - 14, top - 14, x0 + (n - 1) * cw + 128 + 14, base + 42), 12, outline=INK, width=2)
    for i in range(count):
        x, color = x0 + i * cw, FREEZES[i]
        if i < n:
            d.rounded_rectangle((x, top, x + 128, base), 8, outline=LINE, width=2)
            h = levels[i] * (base - top)
            if h > 2:
                d.rounded_rectangle((x, base - h, x + 128, base), min(8, h / 2), fill=mix(PANEL, color, .85))
            final = gain(setting, n - 1 - i)
            text = f"{round(final * 100)} %" if final > 0 else "gone"
            d.text((x + 64, max(base - h - 16, top + 18) if h < 200 else base - h + 22), text, font=font(19, True), fill=PANEL if h >= 200 else INK, anchor="mm")
            d.text((x + 64, base + 24), f"freeze {i + 1}", font=font(18, True), fill=color if final > 0 else (100, 128, 148), anchor="mm")
    return im.convert("RGB")


ANIMATIONS = {"modes": (modes, sum(s["length"] for s in SCENES)), "layers": (layers, sum(L_LEN))}


def main():
    which = sys.argv[2]
    draw, total = ANIMATIONS[which]
    if "still" in sys.argv:
        draw(float(sys.argv[4])).save(sys.argv[5])
        return
    out = Path(__file__).resolve().parent / "images" / f"freezer-{which}.webp"
    frames = [draw(i / FPS).resize((960, H * 960 // W), Image.LANCZOS) for i in range(round(total * FPS))]
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=1000 // FPS, loop=0, quality=72, method=4)
    print(f"{out.name}: {total:.1f} s, {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
