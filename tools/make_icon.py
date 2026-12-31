"""Maakt de app-iconen (achtergrond en voorgrond) in alle formaten. Nodig: pip install pillow"""
import math, os
from PIL import Image, ImageDraw
RES = os.path.join(os.path.dirname(__file__), "../app/src/main/res")
N = 1728
C = ["#d81e6b", "#ff8a1f", "#1f78c8", "#38a01f", "#7a3fd0", "#12a598", "#c9252b", "#f4b400"]
fg = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(fg); m = N / 2
def ring(r, c): d.ellipse((m - r, m - r, m + r, m + r), fill=c)
R = N * .30
ring(R + 44, "#2b1747")
for i, c in enumerate(C): d.pieslice((m - R, m - R, m + R, m + R), i * 45 - 112.5, i * 45 - 67.5, fill=c)
for i in range(8):
    a = math.radians(i * 45 + 22.5); d.line((m, m, m + R * math.cos(a), m + R * math.sin(a)), fill="white", width=14)
ring(R * .34, "#2b1747"); ring(R * .26, "white")
t = m - R - 90
d.polygon([(m - 120, t), (m + 120, t), (m, t + 270)], fill="#2b1747")
d.polygon([(m - 78, t + 28), (m + 78, t + 28), (m, t + 205)], fill="white")
for n, s in dict(mdpi=108, hdpi=162, xhdpi=216, xxhdpi=324, xxxhdpi=432).items():
    p = f"{RES}/mipmap-{n}"; os.makedirs(p, exist_ok=True)
    fg.resize((s, s), Image.LANCZOS).save(p + "/ic_launcher_fg.png")
    Image.new("RGB", (s, s), "#ffd23f").save(p + "/ic_launcher_bg.png")
