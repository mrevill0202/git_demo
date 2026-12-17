from PIL import Image, ImageDraw

S = 512
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)

# Background rounded square with gradient (dark blue)
bg = Image.new("RGBA", (S, S), (0, 0, 0, 0))
bgd = ImageDraw.Draw(bg)
top = (15, 23, 42)
bot = (30, 58, 138)
for y in range(S):
    t = y / S
    c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)) + (255,)
    bgd.line([(0, y), (S, y)], fill=c)

mask = Image.new("L", (S, S), 0)
md = ImageDraw.Draw(mask)
md.rounded_rectangle([0, 0, S, S], radius=110, fill=255)
img.paste(bg, (0, 0), mask)

cx, cy = S / 2, S / 2
R = 180

# Clock face circle
d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(226, 232, 240, 255))

# Ticks
for i in range(12):
    import math
    a = math.radians(i * 30)
    x1 = cx + (R - 34) * math.sin(a)
    y1 = cy - (R - 34) * math.cos(a)
    x2 = cx + (R - 14) * math.sin(a)
    y2 = cy - (R - 14) * math.cos(a)
    w = 10 if i % 3 == 0 else 5
    d.line([(x1, y1), (x2, y2)], fill=(100, 116, 139, 255), width=w)

# Hour hand (pointing to ~10)
import math
a = math.radians(300)
d.line([(cx, cy + 8), (cx + 60 * math.sin(a), cy - 60 * math.cos(a))],
       fill=(15, 23, 42, 255), width=26)

# Minute hand (pointing to ~2)
a = math.radians(60)
d.line([(cx, cy + 12), (cx + 95 * math.sin(a), cy - 95 * math.cos(a))],
       fill=(15, 23, 42, 255), width=18)

# Second hand
a = math.radians(160)
d.line([(cx, cy + 20), (cx + 110 * math.sin(a), cy - 110 * math.cos(a))],
       fill=(56, 189, 248, 255), width=8)

# Center dot
d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=(56, 189, 248, 255))
d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 255, 255, 255))

img.save("icon.png")
img.save("icon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
print("done")
