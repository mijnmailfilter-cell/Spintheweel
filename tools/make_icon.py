"""Maakt de app-iconen (achtergrond en voorgrond) in alle formaten. Nodig: pip install pillow"""
import math, os
from PIL import Image, ImageDraw, ImageFilter
RES = os.path.join(os.path.dirname(__file__), "../app/src/main/res")
N = 1296; m = N / 2; R = N * .25
C = ["#ff2d86", "#ffc400", "#1490ff", "#35b01c", "#8a45ff", "#00b3a1", "#ff2636", "#ff8400"]
def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
def mix(a, b, t): return tuple(round(x + (y - x) * t) for x, y in zip(a, b))
def disc(d, r, c): d.ellipse((m - r, m - r, m + r, m + r), fill=c)

def radial(stops, r):
    """Cirkelvormig verloop; stops = [(0..1, kleur)]"""
    im = Image.new("RGB", (N, N), rgb(stops[-1][1])); d = ImageDraw.Draw(im)
    for i in range(int(r), 0, -2):
        t = i / r
        for (a, x), (b, y) in zip(stops, stops[1:]):
            if a <= t <= b: disc(d, i, mix(rgb(x), rgb(y), (t - a) / (b - a))); break
    return im

# Achtergrond: stralend licht
bg = radial([(0, "#fffbd6"), (.35, "#ffe873"), (.65, "#ffb52a"), (1, "#ff741a")], N * .72).convert("RGBA")
rays = Image.new("RGBA", (N, N), (255, 250, 210, 0)); d = ImageDraw.Draw(rays)
for i in range(16): d.pieslice((-N, -N, 2 * N, 2 * N), i * 22.5, i * 22.5 + 9, fill=(255, 250, 210, 95))
bg = Image.alpha_composite(bg, rays.filter(ImageFilter.GaussianBlur(10))).convert("RGB")

# Voorgrond: rad met gouden rand, lampjes, glans en pijl
fg = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(fg)
d.ellipse((m - R, m - R + 34, m + R, m + R + 34), fill=(90, 30, 0, 170)); fg = fg.filter(ImageFilter.GaussianBlur(20))
gold = Image.new("RGB", (N, N)); d = ImageDraw.Draw(gold)
G = ["#fffbdc", "#f3b62f", "#8f5206", "#ffe796", "#b8740f", "#fff0b0", "#fff0b0"]
for y in range(N):
    t = min(max((y - m + R) / (2 * R), 0), .999) * 5; d.line((0, y, N, y), fill=mix(rgb(G[int(t)]), rgb(G[int(t) + 1]), t % 1))
def put(im, r):
    k = Image.new("L", (N, N), 0); disc(ImageDraw.Draw(k), r, 255); fg.paste(im, (0, 0), k)
put(gold, R); put(Image.new("RGB", (N, N), "#7a4205"), R * .95); put(gold, R * .80)
w = Image.new("RGB", (N, N)); d = ImageDraw.Draw(w); q = R * .75
for i, c in enumerate(C):
    for s in range(30):
        z = q * (1 - s / 30); d.pieslice((m - z, m - z, m + z, m + z), i * 45 - 112.5, i * 45 - 67.5, fill=mix(rgb(c), (0, 0, 0), .45 * s / 30))
for i in range(8):
    a = math.radians(i * 45 + 22.5); d.line((m, m, m + q * math.cos(a), m + q * math.sin(a)), fill="#ffe9a0", width=8)
put(w, q)
L = Image.new("RGBA", (N, N), (255, 230, 120, 0)); d = ImageDraw.Draw(L)
P = [(m + R * .875 * math.sin(math.radians(i * 22.5)), m - R * .875 * math.cos(math.radians(i * 22.5))) for i in range(16)]
for x, y in P: d.ellipse((x - 30, y - 30, x + 30, y + 30), fill=(255, 225, 100, 210))
fg = Image.alpha_composite(fg, L.filter(ImageFilter.GaussianBlur(9))); d = ImageDraw.Draw(fg)
for x, y in P: d.ellipse((x - 15, y - 15, x + 15, y + 15), fill="#fffbe0")
put(gold, R * .25); put(radial([(0, "#8b63d9"), (1, "#24105c")], R * .19), R * .19)
d = ImageDraw.Draw(fg); t = m - R - 48
d.polygon([(m - 92, t), (m + 92, t), (m, t + 236)], fill="#6b3200"); d.polygon([(m - 66, t + 18), (m + 66, t + 18), (m, t + 190)], fill="#ffd23f")
d.polygon([(m - 66, t + 18), (m, t + 18), (m, t + 190)], fill="#fff0a8")

for n, s in dict(mdpi=108, hdpi=162, xhdpi=216, xxhdpi=324, xxxhdpi=432).items():
    p = f"{RES}/mipmap-{n}"; os.makedirs(p, exist_ok=True)
    fg.resize((s, s), Image.LANCZOS).save(p + "/ic_launcher_fg.png"); bg.resize((s, s), Image.LANCZOS).save(p + "/ic_launcher_bg.png")
