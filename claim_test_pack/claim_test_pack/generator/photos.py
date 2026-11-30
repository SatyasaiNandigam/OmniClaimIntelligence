"""Procedural, stylised SYNTHETIC photos (placeholders for pipeline testing)."""
import math
import random
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont

W, H = 1200, 900


def _noise(im, sigma=22):
    n = Image.effect_noise(im.size, sigma).convert("RGB")
    return ImageChops.add(im, n, 1.0, -128)


def _mark(im):
    d = ImageDraw.Draw(im)
    f = ImageFont.load_default(size=20)
    d.text((W - 330, H - 34), "SYNTHETIC TEST IMAGE", fill=(235, 235, 235), font=f, stroke_width=2, stroke_fill=(40, 40, 40))
    return im


def _grad(color, top=1.08, bottom=0.82):
    im = Image.new("RGB", (W, H), color)
    d = ImageDraw.Draw(im)
    for y in range(H):
        k = top + (bottom - top) * y / H
        d.line([(0, y), (W, y)], fill=tuple(max(0, min(255, int(c * k))) for c in color))
    return im


def wall_photo(path, seed=1, wall=(214, 205, 188), prolonged=True, cabinet=True):
    rnd = random.Random(seed)
    im = _grad(wall).convert("RGBA")
    cx, cy = 560, 330
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for i in range(14):
        r = 340 - i * 21
        d.ellipse([cx - r, cy - r * 0.8, cx + r, cy + r * 1.3], fill=(125, 88, 48, 12 + i * 5))
    layer = layer.filter(ImageFilter.GaussianBlur(20))
    im.alpha_composite(layer)
    if prolonged:
        l2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d2 = ImageDraw.Draw(l2)
        for k in range(3):
            pts = []
            for a in range(0, 360, 10):
                rr = (300 + k * 38) * (1 + 0.09 * math.sin(a / 19 + k)) + rnd.uniform(-9, 9)
                pts.append((cx + rr * math.cos(math.radians(a)), cy + 55 + rr * 0.85 * math.sin(math.radians(a))))
            d2.line(pts + [pts[0]], fill=(105, 72, 36, 170), width=4)
        for _ in range(40):  # peeling paint flakes
            x, y = cx + rnd.uniform(-230, 230), cy + rnd.uniform(-150, 230)
            s = rnd.uniform(8, 22)
            d2.polygon([(x, y), (x + s, y + s * 0.3), (x + s * 0.6, y + s)], fill=(238, 232, 220, 235), outline=(150, 130, 100, 200))
        for _ in range(55):  # efflorescence specks
            x, y = cx + rnd.uniform(-260, 260), cy + rnd.uniform(60, 260)
            d2.ellipse([x, y, x + rnd.uniform(3, 9), y + rnd.uniform(3, 7)], fill=(250, 250, 245, 210))
        l2 = l2.filter(ImageFilter.GaussianBlur(0.8))
        im.alpha_composite(l2)
    else:
        l2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d2 = ImageDraw.Draw(l2)
        d2.ellipse([cx - 220, cy - 60, cx + 220, cy + 260], outline=(120, 95, 70, 120), width=3)
        im.alpha_composite(l2.filter(ImageFilter.GaussianBlur(1.5)))
    im = im.convert("RGB")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 640, W, 668], fill=(120, 90, 60))          # skirting / counter edge
    if cabinet:
        d.rectangle([60, 668, W - 60, H], fill=(150, 106, 62))
        for x0 in (60, 400, 740):
            d.rectangle([x0 + 14, 690, x0 + 320, H - 20], outline=(110, 74, 40), width=5)
        dark = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dd = ImageDraw.Draw(dark)
        dd.polygon([(60, 800), (W - 60, 780), (W - 60, H), (60, H)], fill=(70, 45, 25, 120))
        for _ in range(26 if prolonged else 0):  # mould spots
            x, y = rnd.uniform(70, 460), rnd.uniform(700, 860)
            dd.ellipse([x, y, x + rnd.uniform(8, 26), y + rnd.uniform(6, 20)], fill=(35, 45, 35, 170))
        im = Image.alpha_composite(im.convert("RGBA"), dark.filter(ImageFilter.GaussianBlur(3))).convert("RGB")
    im = _mark(_noise(im.filter(ImageFilter.GaussianBlur(0.7))))
    im.save(path, "JPEG", quality=88)


def floor_photo(path, seed=2):
    rnd = random.Random(seed)
    im = Image.new("RGB", (W, H), (176, 134, 88))
    d = ImageDraw.Draw(im)
    pw = 120
    for i, x in enumerate(range(0, W, pw)):
        base = rnd.randint(-14, 14)
        d.rectangle([x, 0, x + pw, H], fill=(176 + base, 134 + base, 88 + base))
        for _ in range(70):
            y = rnd.randint(0, H)
            d.line([(x + rnd.randint(6, pw - 6), y), (x + rnd.randint(6, pw - 6), y + rnd.randint(30, 120))],
                   fill=(150 + base, 108 + base, 66 + base), width=1)
        d.line([(x, 0), (x, H)], fill=(96, 66, 38), width=3)
    for y0 in (210, 520, 760):  # staggered butt joints
        for i, x in enumerate(range(0, W, pw)):
            yy = y0 + (i % 3) * 55
            d.line([(x, yy), (x + pw, yy)], fill=(96, 66, 38), width=3)
    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(over)
    od.ellipse([140, 200, 880, 800], fill=(70, 45, 22, 110))
    for x in range(120, 900, pw):  # cupped plank edges catch light
        od.line([(x + 4, 230), (x + 4, 770)], fill=(235, 205, 160, 170), width=5)
        od.line([(x + pw - 6, 230), (x + pw - 6, 770)], fill=(60, 38, 20, 150), width=6)
    over = over.filter(ImageFilter.GaussianBlur(9))
    im = Image.alpha_composite(im.convert("RGBA"), over).convert("RGB")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 70], fill=(226, 220, 205))                 # skirting
    d.polygon([(0, 70), (W, 70), (W, 96), (0, 96)], fill=(130, 100, 70))
    im = _mark(_noise(im.filter(ImageFilter.GaussianBlur(0.8))))
    im.save(path, "JPEG", quality=88)


def tile_photo(path, seed=3):
    rnd = random.Random(seed)
    im = Image.new("RGB", (W, H), (205, 208, 206))
    d = ImageDraw.Draw(im)
    t = 200
    for x in range(0, W, t):
        for y in range(0, H, t):
            b = rnd.randint(-6, 6)
            d.rectangle([x + 4, y + 4, x + t - 4, y + t - 4], fill=(208 + b, 211 + b, 209 + b))
    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(over).ellipse([200, 250, 900, 800], fill=(60, 70, 80, 70))
    im = Image.alpha_composite(im.convert("RGBA"), over.filter(ImageFilter.GaussianBlur(25))).convert("RGB")
    im = _mark(_noise(im))
    im.save(path, "JPEG", quality=88)


def pipe_photo(path, seed=4):
    rnd = random.Random(seed)
    im = Image.new("RGB", (W, H), (96, 90, 84))
    im = _noise(im, 40)
    d = ImageDraw.Draw(im)
    for _ in range(300):  # cavity texture
        x, y = rnd.randint(0, W), rnd.randint(0, H)
        d.ellipse([x, y, x + rnd.randint(6, 30), y + rnd.randint(6, 20)], fill=(rnd.randint(70, 120),) * 3)
    d.rectangle([0, 395, 520, 480], fill=(152, 156, 160))
    d.rectangle([660, 395, W, 480], fill=(152, 156, 160))
    d.rectangle([0, 395, 520, 415], fill=(190, 194, 198))
    d.rectangle([660, 395, W, 415], fill=(190, 194, 198))
    d.polygon([(520, 395), (575, 410), (545, 440), (585, 470), (520, 480)], fill=(70, 60, 55))   # jagged break
    d.polygon([(660, 395), (610, 415), (640, 445), (600, 470), (660, 480)], fill=(70, 60, 55))
    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(over)
    for _ in range(900):  # corrosion crust around the joint
        x = rnd.gauss(580, 120)
        y = rnd.gauss(438, 28)
        r = rnd.uniform(3, 12)
        od.ellipse([x, y, x + r, y + r], fill=(rnd.randint(140, 185), rnd.randint(70, 95), rnd.randint(25, 45), 210))
    for x in range(430, 520, 9):  # threads
        od.line([(x, 398), (x - 8, 478)], fill=(60, 35, 20, 200), width=3)
    for x in range(660, 760, 9):
        od.line([(x, 398), (x + 8, 478)], fill=(60, 35, 20, 200), width=3)
    for _ in range(14):  # water droplets
        x, y = rnd.randint(480, 700), rnd.randint(480, 560)
        od.ellipse([x, y, x + 14, y + 24], fill=(170, 200, 230, 150), outline=(240, 250, 255, 200))
    im = Image.alpha_composite(im.convert("RGBA"), over.filter(ImageFilter.GaussianBlur(0.8))).convert("RGB")
    im = _mark(im.filter(ImageFilter.GaussianBlur(0.6)))
    im.save(path, "JPEG", quality=88)


def unrelated_photo(path):
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(90 + y // 8, 150 + y // 10, 230 - y // 14))
    d.ellipse([850, 90, 990, 230], fill=(255, 235, 150))
    d.polygon([(0, 620), (250, 380), (520, 600), (760, 360), (1200, 640), (1200, H), (0, H)], fill=(70, 120, 80))
    d.polygon([(0, 760), (1200, 700), (1200, H), (0, H)], fill=(50, 95, 60))
    for x in (160, 420, 900):
        d.rectangle([x, 640, x + 18, 720], fill=(90, 60, 40))
        d.ellipse([x - 40, 560, x + 58, 660], fill=(30, 90, 40))
    _mark(_noise(im, 14)).save(path, "JPEG", quality=88)


def blurry(src, dst):
    Image.open(src).filter(ImageFilter.GaussianBlur(16)).save(dst, "JPEG", quality=80)
