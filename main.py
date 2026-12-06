#!/usr/bin/env python3
"""Draw the Cutest Puppy.

A program that draws one cute puppy image with code (Pillow shapes only)
and writes it to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

The puppy is a front-facing cartoon pup with oversized eyes, floppy ears,
a pink tongue and a little red collar, sitting on a grassy hill under a
soft sky with clouds, hearts and flowers. No network, no extra files.
"""

import math
import os

from PIL import Image, ImageDraw

# Supersample, then downscale for smooth edges.
SCALE = 2
W = 900 * SCALE
H = 900 * SCALE
CX = W // 2


def lerp(a, b, t):
    return int(a + (b - a) * t)


def mix(c1, c2, t):
    return (lerp(c1[0], c2[0], t), lerp(c1[1], c2[1], t), lerp(c1[2], c2[2], t))


def rotated_ellipse(base, cx, cy, rx, ry, angle_deg, fill):
    """Paste a rotated ellipse onto base (RGBA image)."""
    layer = Image.new("RGBA", (rx * 2 + 40, ry * 2 + 40), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([20, 20, 20 + rx * 2, 20 + ry * 2], fill=fill + (255,))
    layer = layer.rotate(angle_deg, resample=Image.BICUBIC, expand=False)
    base.alpha_composite(layer, (int(cx - rx - 20), int(cy - ry - 20)))


def heart(draw, cx, cy, size, fill):
    """Draw a small heart centred at (cx, cy)."""
    r = size // 2
    draw.ellipse([cx - r, cy - r // 2, cx, cy + r // 2], fill=fill)
    draw.ellipse([cx, cy - r // 2, cx + r, cy + r // 2], fill=fill)
    draw.polygon(
        [(cx - r, cy), (cx + r, cy), (cx, cy + size)], fill=fill
    )


def flower(draw, cx, cy, size, petal, centre):
    for k in range(5):
        ang = -math.pi / 2 + k * 2 * math.pi / 5
        px = cx + int(math.cos(ang) * size * 0.55)
        py = cy + int(math.sin(ang) * size * 0.55)
        draw.ellipse(
            [px - size // 3, py - size // 3, px + size // 3, py + size // 3],
            fill=petal,
        )
    draw.ellipse(
        [cx - size // 4, cy - size // 4, cx + size // 4, cy + size // 4],
        fill=centre,
    )


def cloud(draw, cx, cy, s, fill):
    draw.ellipse([cx - 2 * s, cy - s // 2, cx, cy + s // 2], fill=fill)
    draw.ellipse([cx - s, cy - s, cx + s, cy + s // 2], fill=fill)
    draw.ellipse([cx, cy - s // 2, cx + 2 * s, cy + s // 2], fill=fill)
    draw.rectangle([cx - 2 * s, cy, cx + 2 * s, cy + s // 2], fill=fill)


def draw_puppy():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # --- Sky: soft vertical gradient, pale blue to warm cream. ---
    top = (178, 226, 250)
    bottom = (255, 244, 224)
    for y in range(0, H, 4):
        t = y / H
        draw.rectangle([0, y, W, y + 4], fill=mix(top, bottom, t))

    # --- Sun with rays in the top-left corner. ---
    sun_x, sun_y, sun_r = 300, 260, 110
    for k in range(12):
        ang = k * math.pi / 6
        x1 = sun_x + int(math.cos(ang) * (sun_r + 18))
        y1 = sun_y + int(math.sin(ang) * (sun_r + 18))
        x2 = sun_x + int(math.cos(ang) * (sun_r + 62))
        y2 = sun_y + int(math.sin(ang) * (sun_r + 62))
        draw.line([x1, y1, x2, y2], fill=(255, 214, 110), width=14)
    draw.ellipse(
        [sun_x - sun_r, sun_y - sun_r, sun_x + sun_r, sun_y + sun_r],
        fill=(255, 224, 130),
    )
    draw.ellipse(
        [sun_x - sun_r + 22, sun_y - sun_r + 22,
         sun_x + sun_r - 22, sun_y + sun_r - 22],
        fill=(255, 236, 170),
    )

    # --- Clouds. ---
    cloud(draw, 1330, 300, 90, (255, 255, 255))
    cloud(draw, 560, 180, 62, (255, 255, 255))
    cloud(draw, 1520, 560, 60, (255, 255, 255))

    # --- Floating pink hearts, kept clear of the ears. ---
    heart(draw, 300, 500, 64, (255, 150, 170))
    heart(draw, 1580, 840, 52, (255, 170, 185))
    heart(draw, 1560, 380, 40, (255, 190, 200))

    # --- Grassy hill. ---
    draw.ellipse([-300, 1330, W + 300, 2150], fill=(139, 205, 110))
    draw.ellipse([-300, 1380, W + 300, 2150], fill=(124, 196, 96))

    # --- Soft shadow under the puppy. ---
    from PIL import ImageFilter
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.ellipse([CX - 430, 1560, CX + 430, 1660], fill=(0, 0, 0, 60))
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    img.alpha_composite(shadow)
    draw = ImageDraw.Draw(img)

    # Colours for the puppy.
    fur = (222, 164, 96)
    fur_dark = (176, 118, 58)
    cream = (255, 241, 214)
    ear = (146, 92, 46)
    ear_inner = (196, 138, 84)
    outline = (122, 74, 38)
    pink = (255, 143, 163)

    # --- Tail, wagging out to the right side of the body. ---
    draw.line([1290, 1440, 1440, 1390, 1520, 1280], fill=fur, width=96)
    draw.ellipse([1470, 1200, 1590, 1330], fill=cream)

    # --- Body: a plump sitting pup. ---
    draw.ellipse([CX - 400, 1150, CX + 400, 1700], fill=fur)
    draw.ellipse([CX - 250, 1230, CX + 250, 1680], fill=cream)

    # --- Back paws peeking out at the sides of the body. ---
    draw.ellipse([CX - 430, 1500, CX - 210, 1660], fill=fur)
    draw.ellipse([CX + 210, 1500, CX + 430, 1660], fill=fur)
    for px in (CX - 350, CX + 350):
        draw.line([px, 1560, px, 1640], fill=outline, width=8)

    # --- Floppy ears behind the head. ---
    rotated_ellipse(img, 500, 700, 150, 310, 24, ear)
    rotated_ellipse(img, 1300, 700, 150, 310, -24, ear)
    rotated_ellipse(img, 520, 730, 95, 230, 24, ear_inner)
    rotated_ellipse(img, 1280, 730, 95, 230, -24, ear_inner)
    draw = ImageDraw.Draw(img)

    # --- Head: one big round circle. ---
    draw.ellipse([CX - 430, 300, CX + 430, 1160], fill=fur)

    # --- Forehead patch: a darker caramel blob on top. ---
    draw.ellipse([CX - 260, 300, CX + 60, 620], fill=fur_dark)
    draw.ellipse([CX - 140, 300, CX + 200, 560], fill=fur_dark)

    # --- One small tuft of hair on top. ---
    draw.polygon(
        [(CX - 30, 330), (CX + 10, 240), (CX + 55, 325)], fill=fur_dark
    )

    # --- Muzzle: two cream cheeks + chin. ---
    draw.ellipse([CX - 300, 880, CX, 1130], fill=cream)
    draw.ellipse([CX, 880, CX + 300, 1130], fill=cream)
    draw.ellipse([CX - 150, 1000, CX + 150, 1160], fill=cream)

    # --- Eyes: huge, glossy, with highlights and lashes. ---
    for ex in (CX - 210, CX + 210):
        ey = 700
        draw.ellipse([ex - 105, ey - 115, ex + 105, ey + 115], fill=(255, 255, 255))
        draw.ellipse([ex - 82, ey - 88, ex + 82, ey + 88], fill=(58, 38, 28))
        draw.ellipse([ex - 50, ey - 55, ex + 50, ey + 55], fill=(24, 16, 12))
        draw.ellipse([ex - 52, ey - 82, ex + 6, ey - 24], fill=(255, 255, 255))
        draw.ellipse([ex + 28, ey + 30, ex + 58, ey + 60], fill=(255, 255, 255))
        # Lashes.
        draw.line([ex - 70, ey - 112, ex - 95, ey - 155], fill=outline, width=10)
        draw.line([ex - 10, ey - 118, ex - 10, ey - 165], fill=outline, width=10)
        draw.line([ex + 55, ey - 108, ex + 85, ey - 150], fill=outline, width=10)
        # Eyebrow.
        draw.arc([ex - 90, ey - 210, ex + 90, ey - 90], 200, 340, fill=outline, width=12)

    # --- Blush. ---
    draw.ellipse([CX - 380, 900, CX - 250, 990], fill=(255, 170, 175))
    draw.ellipse([CX + 250, 900, CX + 380, 990], fill=(255, 170, 175))

    # --- Nose: a soft rounded triangle with a shine. ---
    draw.polygon(
        [(CX - 95, 880), (CX + 95, 880), (CX, 1000)], fill=(58, 38, 32)
    )
    draw.ellipse([CX - 95, 855, CX + 95, 945], fill=(58, 38, 32))
    draw.ellipse([CX - 55, 865, CX - 5, 905], fill=(255, 255, 255))

    # --- Mouth: a gentle "w" smile under the nose. ---
    draw.arc([CX - 130, 960, CX, 1080], 0, 180, fill=outline, width=12)
    draw.arc([CX, 960, CX + 130, 1080], 0, 180, fill=outline, width=12)

    # --- Tongue, sticking out happily. ---
    draw.rounded_rectangle(
        [CX - 75, 1040, CX + 75, 1210], radius=70, fill=pink
    )
    draw.line([CX, 1080, CX, 1190], fill=(214, 96, 120), width=8)

    # --- Red collar with a gold heart tag hanging below the band. ---
    draw.arc([CX - 330, 1080, CX + 330, 1420], 0, 180, fill=(228, 74, 60), width=64)
    heart(draw, CX, 1480, 120, (255, 210, 90))
    draw.ellipse([CX - 18, 1425, CX + 18, 1460], fill=(228, 74, 60))

    # --- Front paws, resting at the bottom. ---
    for px in (CX - 250, CX + 250):
        draw.ellipse([px - 150, 1480, px + 150, 1680], fill=fur)
        draw.ellipse([px - 110, 1520, px + 110, 1660], fill=cream)
        for toe in (-55, 0, 55):
            draw.line([px + toe, 1560, px + toe, 1645], fill=outline, width=8)

    # --- A ball and a bone beside the pup. ---
    ball_x, ball_y, ball_r = 300, 1560, 110
    draw.ellipse(
        [ball_x - ball_r, ball_y - ball_r, ball_x + ball_r, ball_y + ball_r],
        fill=(255, 120, 120),
    )
    draw.ellipse(
        [ball_x - ball_r + 30, ball_y - ball_r + 30,
         ball_x + ball_r - 30, ball_y + ball_r - 30],
        fill=(255, 255, 255),
    )
    draw.ellipse(
        [ball_x - 45, ball_y - 45, ball_x + 45, ball_y + 45],
        fill=(255, 120, 120),
    )
    # Bone on the right.
    bx, by = 1520, 1580
    draw.rounded_rectangle([bx - 90, by - 28, bx + 90, by + 28], radius=28, fill=(255, 250, 235))
    for sx in (-1, 1):
        for sy in (-1, 1):
            draw.ellipse(
                [bx + sx * 95 - 38, by + sy * 28 - 38,
                 bx + sx * 95 + 38, by + sy * 28 + 38],
                fill=(255, 250, 235),
            )

    # --- Flowers on the grass. ---
    flower(draw, 180, 1500, 70, (255, 255, 255), (255, 200, 60))
    flower(draw, 1650, 1420, 60, (255, 190, 210), (255, 200, 60))
    flower(draw, 120, 1700, 60, (200, 220, 255), (255, 200, 60))
    flower(draw, 1700, 1700, 66, (255, 255, 255), (255, 200, 60))

    # --- A tiny butterfly in clear sky on the right. ---
    bfx, bfy = 1600, 470
    draw.polygon([(bfx - 80, bfy - 45), (bfx - 12, bfy), (bfx - 80, bfy + 50)], fill=(180, 140, 255))
    draw.polygon([(bfx + 80, bfy - 45), (bfx + 12, bfy), (bfx + 80, bfy + 50)], fill=(150, 110, 245))
    draw.line([bfx, bfy - 35, bfx, bfy + 45], fill=(60, 40, 60), width=12)
    draw.arc([bfx - 35, bfy - 75, bfx, bfy - 25], 180, 360, fill=(60, 40, 60), width=8)
    draw.arc([bfx, bfy - 75, bfx + 35, bfy - 25], 180, 360, fill=(60, 40, 60), width=8)

    # Downscale to the final size and save.
    final = img.convert("RGB").resize((900, 900), Image.LANCZOS)
    return final


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    image = draw_puppy()
    image.save(out_path, format="PNG", optimize=True)
    # File only, never the output directory: plain 0644 permissions.
    os.chmod(out_path, 0o644)
    print("wrote", out_path)


if __name__ == "__main__":
    main()
