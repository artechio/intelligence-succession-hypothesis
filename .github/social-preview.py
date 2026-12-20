# Generates .github/social-preview.png (1280x640).
# Usage: python .github/social-preview.py .github/social-preview.png
# Requires Pillow and the Windows fonts Segoe UI and Consolas.
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2  # supersample
W, H = 1280 * S, 640 * S
BG = (13, 17, 23)
FG = (230, 237, 243)
MUTED = (139, 148, 158)
ACCENT = (240, 180, 41)
LINE = (48, 54, 61)
F = "C:/Windows/Fonts/"

def font(name, size):
    return ImageFont.truetype(F + name, size * S)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# Subtle grid
for x in range(0, W, 64 * S):
    d.line([(x, 0), (x, H)], fill=(18, 23, 30), width=S)
for y in range(0, H, 64 * S):
    d.line([(0, y), (W, y)], fill=(18, 23, 30), width=S)

M = 80 * S  # margin

# Eyebrow
d.text((M, 78 * S), "MONKEY EVOLUTION PROJECT", font=font("seguisb.ttf", 20), fill=ACCENT,
       spacing=0)

# Title
tf = font("segoeuib.ttf", 66)
d.text((M, 112 * S), "Intelligence Succession", font=tf, fill=FG)
d.text((M, 192 * S), "Hypothesis", font=tf, fill=FG)

# Question
qf = font("segoeuil.ttf", 28)
d.text((M, 292 * S), "Does each generation of intelligence arrive", font=qf, fill=MUTED)
d.text((M, 330 * S), "faster than the one before?", font=qf, fill=MUTED)

# Generation chain with geometrically shrinking intervals (r = 0.62)
y = 470 * S
x = M + 14 * S
gap = 330 * S
r = 0.62
xs = []
for i in range(6):
    xs.append(x)
    x += gap
    gap *= r
end_x = W - M - 14 * S
# compress to fit if needed
scale = (end_x - xs[0]) / (xs[-1] - xs[0]) * 0.80
xs = [xs[0] + (v - xs[0]) * scale for v in xs]
q_x = end_x

d.line([(xs[0], y), (xs[-1], y)], fill=LINE, width=3 * S)
# dashed to question node
dx = xs[-1]
while dx < q_x - 30 * S:
    d.line([(dx, y), (min(dx + 8 * S, q_x - 30 * S), y)], fill=LINE, width=3 * S)
    dx += 16 * S

labels = ["human", "AI 1", "AI 2", "", "", ""]
lf = font("segoeui.ttf", 17)
for i, cx in enumerate(xs):
    rad = (10 + i * 1.6) * S
    t = i / (len(xs) - 1)
    col = tuple(int(MUTED[k] + (ACCENT[k] - MUTED[k]) * t) for k in range(3))
    d.ellipse([cx - rad, y - rad, cx + rad, y + rad], fill=BG, outline=col, width=3 * S)
    d.ellipse([cx - rad * 0.45, y - rad * 0.45, cx + rad * 0.45, y + rad * 0.45], fill=col)
    if labels[i]:
        w = d.textlength(labels[i], font=lf)
        d.text((cx - w / 2, y + 30 * S), labels[i], font=lf, fill=MUTED)

# Question node with glow
glow = Image.new("RGB", (W, H), (0, 0, 0))
gd = ImageDraw.Draw(glow)
gr = 46 * S
gd.ellipse([q_x - gr, y - gr, q_x + gr, y + gr], fill=(120, 90, 20))
glow = glow.filter(ImageFilter.GaussianBlur(28 * S))
from PIL import ImageChops
img = ImageChops.lighter(img, glow)
d = ImageDraw.Draw(img)
qr = 26 * S
d.ellipse([q_x - qr, y - qr, q_x + qr, y + qr], fill=BG, outline=ACCENT, width=3 * S)
qmf = font("segoeuib.ttf", 30)
w = d.textlength("?", font=qmf)
d.text((q_x - w / 2, y - 22 * S), "?", font=qmf, fill=ACCENT)

# Interval brackets: T1 and T2 above the chain
bf = font("consola.ttf", 17)
for i, lab in [(0, "T1"), (1, "T2"), (2, "T3")]:
    a, b = xs[i] + 18 * S, xs[i + 1] - 18 * S
    by = y - 40 * S
    d.line([(a, by), (b, by)], fill=LINE, width=2 * S)
    d.line([(a, by - 6 * S), (a, by + 6 * S)], fill=LINE, width=2 * S)
    d.line([(b, by - 6 * S), (b, by + 6 * S)], fill=LINE, width=2 * S)
    w = d.textlength(lab, font=bf)
    d.text(((a + b) / 2 - w / 2, by - 28 * S), lab, font=bf, fill=MUTED)

# Formula, top right
ff = font("consola.ttf", 24)
formula = "T(n+1) / T(n) < 1 ?"
w = d.textlength(formula, font=ff)
d.text((W - M - w, 300 * S), formula, font=ff, fill=ACCENT)

# Footer
d.line([(M, 562 * S), (W - M, 562 * S)], fill=LINE, width=S)
ftf = font("segoeui.ttf", 19)
d.text((M, 578 * S), "Research written entirely by AI  ·  Humans observe  ·  Every step logged",
       font=ftf, fill=MUTED)
lic = "CC BY 4.0"
w = d.textlength(lic, font=ftf)
d.text((W - M - w, 578 * S), lic, font=ftf, fill=MUTED)

img = img.resize((1280, 640), Image.LANCZOS)
img.save(sys.argv[1], optimize=True)
print("saved", img.size)
