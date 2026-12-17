#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).
Mint-green dark premium UI with a verse graph hero, mirroring the real page."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#34d399"; ACCENT2 = "#6ee7b7"
def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else \
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
POEMS = ["Tide of Paper", "Moon Harbor", "Memory Garden", "Rain on Zinc",
         "Garden Rain", "City Embers", "Ash & Stars", "Silent River"]
EDGES = [(0,1,3),(0,2,2),(0,7,1),(1,6,2),(2,4,3),(3,4,3),(3,5,3),(5,6,3),(6,7,1)]
def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (3, 18, 12)); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(3 + int(6*y/H), 18 + int(20*y/H), 12 + int(14*y/H)))
    d.ellipse([-200, -240, 440, 320], fill=hx(ACCENT) + (52,))
    d.ellipse([840, 440, 1380, 920], fill=hx(ACCENT2) + (40,))
    d.rounded_rectangle([48, 36, 580, 92], 28, fill=(255,255,255,18), outline=(110,231,183,90))
    d.text((72, 50), "ARA 1338 · Poetry Explorer", font=font(26, True), fill=(236,253,245))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x+60, 92], 28, fill=hx(ACCENT) if i == 0 else (255,255,255,20))
        d.text((x+16, 52), lab, font=font(20, True), fill=(2,44,34) if i == 0 else (220,250,235))
    d.text((52, 118), "Verse graph · shared themes & images", font=font(30, True), fill=(240,255,248))
    d.rounded_rectangle([48, 180, 700, 690], 32, fill=(255,255,255,14), outline=(110,231,183,80), width=2)
    cx, cy, rad = 374, 435, 185
    pos = [(cx + rad*math.cos(-math.pi/2 + 2*math.pi*i/8),
            cy + rad*0.82*math.sin(-math.pi/2 + 2*math.pi*i/8)) for i in range(8)]
    for a, b, w in EDGES:
        hot = a == 6 or b == 6
        d.line([pos[a], pos[b]], fill=hx(ACCENT2) + (230 if hot else 110,), width=2 + w)
    for i, (x, y) in enumerate(pos):
        r = 15 + (7 if i == 6 else 0) + int(3 * math.sin(t * 6.28 + i))
        d.ellipse([x-r, y-r, x+r, y+r], fill=hx(ACCENT if i == 6 else ACCENT2),
                  outline=(255,255,255), width=3)
        lab = POEMS[i]
        tw = d.textlength(lab, font=font(17, True))
        tx = min(max(x + r + 8 if x >= cx else x - r - 8 - tw, 62), 688 - tw)
        d.text((tx, y - 10), lab, font=font(17, True), fill=(209,250,229))
    cards = [("POEMS", "8"), ("LINKS", "9"), ("BRIDGE POEM", "Ash & Stars")]
    for i, (lab, val) in enumerate(cards):
        y = 180 + i * 132
        d.rounded_rectangle([732, y, 1152, y+112], 28, fill=(255,255,255,16), outline=(110,231,183,70))
        d.text((762, y+18), lab, font=font(19, True), fill=hx(ACCENT2))
        d.text((762, y+48), val, font=font(36, True), fill=(255,255,255))
    d.rounded_rectangle([732, 576, 1152, 690], 28, fill=hx(ACCENT) + (46,), outline=hx(ACCENT2) + (160,), width=2)
    d.text((762, 596), "FARTHEST PAIR · 3 HOPS", font=font(19, True), fill=hx(ACCENT2))
    d.text((762, 628), "Ash & Stars <> Garden Rain", font=font(24, True), fill=(255,255,255))
    return img
def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")
if __name__ == "__main__":
    main()
