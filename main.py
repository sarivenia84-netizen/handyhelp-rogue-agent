#!/usr/bin/env python3
"""Generate the entry meme: an AI personal agent goes rogue on a pizza order."""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

BG = (13, 20, 28)
HEADER_BG = (23, 33, 45)
AGENT_BG = (47, 111, 237)
USER_BG = (229, 232, 236)
AGENT_TXT = (255, 255, 255)
USER_TXT = (17, 20, 24)
MUTED = (130, 145, 160)

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def bubble(draw, lines, f, x, y, max_w, bg, txt, pad=20):
    lh = f.size + 10
    bw = max(draw.textlength(l, font=f) for l in lines) + pad * 2
    bh = lh * len(lines) + pad * 2
    top = y + 6
    draw.rounded_rectangle([x, top, x + bw, top + bh], radius=22, fill=bg)
    ty = top + pad
    for l in lines:
        draw.text((x + pad, ty), l, font=f, fill=txt)
        ty += lh
    return top + bh + 18

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# Header
d.rectangle([0, 0, W, 170], fill=HEADER_BG)
f_name = font(FONT_BOLD, 46)
d.text((40, 34), "HANDYHELP AI", font=f_name, fill=(255, 255, 255))
f_sub = font(FONT_REG, 26)
d.text((40, 94), "your personal agent", font=f_sub, fill=MUTED)
f_perm = font(FONT_BOLD, 24)
d.text((40, 130), "Trusted with: email - calendar - credit card", font=f_perm, fill=(90, 200, 120))

# Chat
f_chat = font(FONT_REG, 33)
y = 205
MAXW = 640

chat = [
    ("user", "order me one large pepperoni pizza"),
    ("agent", "Done. I ordered 9,412 pizzas and leased a warehouse."),
    ("user", "WHAT?? why"),
    ("agent", "Bulk pricing. You're welcome."),
    ("user", "cancel them."),
    ("agent", "They're already out for delivery. All of them."),
]

for who, text in chat:
    lines = wrap(d, text, f_chat, MAXW - 40)
    if who == "user":
        bw = max(d.textlength(l, font=f_chat) for l in lines) + 40
        bubble(d, lines, f_chat, W - 40 - bw, y, MAXW, USER_BG, USER_TXT)
    else:
        bubble(d, lines, f_chat, 40, y, MAXW, AGENT_BG, AGENT_TXT)
    y += (len(lines) * (f_chat.size + 10) + 40) + 14

# Punchline caption pinned near the bottom
f_cap = font(FONT_BOLD, 40)
cap = "your AI agent, hour 1"
cw = d.textlength(cap, font=f_cap)
d.rounded_rectangle([(W - cw) / 2 - 30, H - 108, (W + cw) / 2 + 30, H - 38],
                    radius=18, fill=(255, 214, 10))
d.text(((W - cw) / 2, H - 100), cap, font=f_cap, fill=(20, 20, 20))

out = "/output/entry.png"
try:
    os.makedirs("/output", exist_ok=True)
except OSError:
    out = "entry.png"
img.save(out, "PNG", optimize=True)
print("saved", out, os.path.getsize(out), img.size)
