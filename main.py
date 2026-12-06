
import os, struct, zlib

W, H = 512, 512

def _chunk(typ, data):
    c = struct.pack(">I", len(data)) + typ + data
    return c + struct.pack(">I", zlib.crc32(typ + data) & 0xffffffff)

def save_png(path, px):
    raw = b"".join(b"\x00" + b"".join(bytes(p) for p in row) for row in px)
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    data = (b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr) +
            _chunk(b"IDAT", zlib.compress(raw, 9)) + _chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(data)

def disc(px, cx, cy, r, col):
    for y in range(max(0, cy - r), min(H, cy + r + 1)):
        for x in range(max(0, cx - r), min(W, cx + r + 1)):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                px[y][x] = col

def ell(px, cx, cy, rx, ry, col):
    for y in range(max(0, cy - ry), min(H, cy + ry + 1)):
        for x in range(max(0, cx - rx), min(W, cx + rx + 1)):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                px[y][x] = col

def tri(px, p1, p2, p3, col):
    xs = [p1[0], p2[0], p3[0]]
    ys = [p1[1], p2[1], p3[1]]
    for y in range(max(0, min(ys)), min(H, max(ys) + 1)):
        for x in range(max(0, min(xs)), min(W, max(xs) + 1)):
            d1 = (x - p2[0]) * (p1[1] - p2[1]) - (p1[0] - p2[0]) * (y - p2[1])
            d2 = (x - p3[0]) * (p2[1] - p3[1]) - (p2[0] - p3[0]) * (y - p3[1])
            d3 = (x - p1[0]) * (p3[1] - p1[1]) - (p3[0] - p1[0]) * (y - p1[1])
            neg = (d1 < 0) or (d2 < 0) or (d3 < 0)
            pos = (d1 > 0) or (d2 > 0) or (d3 > 0)
            if not (neg and pos):
                px[y][x] = col

def line(px, x1, y1, x2, y2, col, w=2):
    steps = max(abs(x2 - x1), abs(y2 - y1), 1) * 2
    for i in range(steps + 1):
        t = i / steps
        x = round(x1 + (x2 - x1) * t)
        y = round(y1 + (y2 - y1) * t)
        for dy in range(-w // 2, w // 2 + 1):
            for dx in range(-w // 2, w // 2 + 1):
                if 0 <= x + dx < W and 0 <= y + dy < H:
                    px[y + dy][x + dx] = col

# Cute puppy, drawn with code: floppy ears, big eyes, pink tongue.
px = [[(250, 240, 220) for _ in range(W)] for _ in range(H)]
ell(px, 256, 470, 150, 70, (190, 150, 100))   # body
ell(px, 125, 240, 42, 95, (150, 100, 60))    # left ear
ell(px, 387, 240, 42, 95, (150, 100, 60))    # right ear
disc(px, 256, 260, 152, (120, 80, 45))       # head outline
disc(px, 256, 260, 145, (222, 184, 135))     # face
ell(px, 256, 305, 58, 40, (240, 220, 190))   # muzzle
disc(px, 200, 235, 17, (40, 26, 18))         # left eye
disc(px, 312, 235, 17, (40, 26, 18))         # right eye
disc(px, 205, 230, 6, (255, 255, 255))       # eye highlights
disc(px, 317, 230, 6, (255, 255, 255))
ell(px, 256, 288, 22, 15, (60, 40, 30))      # nose
line(px, 256, 303, 256, 318, (90, 60, 40), 3)  # mouth
ell(px, 256, 335, 16, 22, (235, 130, 145))   # tongue
disc(px, 168, 300, 14, (240, 170, 160))      # blush
disc(px, 344, 300, 14, (240, 170, 160))
ell(px, 190, 470, 45, 25, (222, 184, 135))   # paws
ell(px, 322, 470, 45, 25, (222, 184, 135))

os.makedirs("/output", exist_ok=True)
save_png("/output/entry.png", px)
