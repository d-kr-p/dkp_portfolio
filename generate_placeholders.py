"""One-time helper to generate placeholder images for the portfolio."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

out = Path(__file__).parent / "static" / "images"
projects = out / "projects"
projects.mkdir(parents=True, exist_ok=True)

palettes = [
    ((12, 18, 32), (45, 212, 191), (56, 189, 248)),
    ((10, 20, 28), (52, 211, 153), (45, 212, 191)),
    ((14, 16, 36), (56, 189, 248), (129, 140, 248)),
    ((8, 22, 30), (34, 211, 238), (45, 212, 191)),
    ((16, 14, 32), (94, 234, 212), (56, 189, 248)),
    ((12, 24, 28), (45, 212, 191), (74, 222, 128)),
]


def make_gradient(size, c1, c2):
    w, h = size
    img = Image.new("RGB", size, c1)
    draw = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(h - 1, 1)
        r = int(c1[0] + (c2[0] - c1[0]) * t)
        g = int(c1[1] + (c2[1] - c1[1]) * t)
        b = int(c1[2] + (c2[2] - c1[2]) * t)
        draw.line([(0, y), (w, y)], fill=(r, g, b))
    return img


def draw_label(img, title, subtitle=""):
    draw = ImageDraw.Draw(img)
    w, h = img.size
    try:
        font = ImageFont.truetype("arial.ttf", 28)
        font_s = ImageFont.truetype("arial.ttf", 16)
    except OSError:
        font = ImageFont.load_default()
        font_s = font

    draw.rounded_rectangle(
        [40, h // 2 - 50, w - 40, h // 2 + 60],
        radius=18,
        fill=(18, 26, 43),
    )
    bbox = draw.textbbox((0, 0), title, font=font)
    tw = bbox[2] - bbox[0]
    draw.text(((w - tw) / 2, h // 2 - 30), title, fill=(232, 238, 248), font=font)
    if subtitle:
        bbox2 = draw.textbbox((0, 0), subtitle, font=font_s)
        tw2 = bbox2[2] - bbox2[0]
        draw.text(((w - tw2) / 2, h // 2 + 10), subtitle, fill=(148, 163, 184), font=font_s)

    draw.ellipse([w // 2 - 60, 70, w // 2 - 40, 90], fill=(45, 212, 191))
    draw.ellipse([w // 2 - 20, 65, w // 2 + 10, 95], fill=(56, 189, 248))
    draw.ellipse([w // 2 + 30, 72, w // 2 + 48, 90], fill=(129, 140, 248))
    return img


# Profile image
profile = make_gradient((600, 600), (12, 18, 32), (18, 40, 55))
d = ImageDraw.Draw(profile)
d.ellipse([150, 120, 450, 420], fill=(20, 35, 50), outline=(45, 212, 191), width=4)
d.ellipse([240, 180, 360, 300], fill=(45, 212, 191))
d.ellipse([200, 300, 400, 480], fill=(45, 212, 191))
profile.save(out / "profile.png")
print("Created profile.png")


files = [
    ("ai-gymcoach.png", "AI GymCoach", "AI Fitness Assistant"),
    ("ai-gymcoach-2.png", "AI GymCoach", "Exercise Detection"),

    ("clickclass.png", "ClickClass", "Smart Classroom"),
    ("clickclass-2.png", "ClickClass", "Voice Attendance"),

    ("neural-style-transfer.png", "Neural Style Transfer", "AI Image Stylization"),
    ("neural-style-transfer-2.png", "Neural Style Transfer", "Artistic Output"),

    ("customer-behaviour.png", "Customer Behaviour", "Power BI Dashboard"),
    ("customer-behaviour-2.png", "Customer Behaviour", "Retention View"),

    ("student-performance.jpg", "Student Performance", "Data Analytics"),
    ("student-performance-2.jpg", "Student Performance", "Visual Insights"),
]


for i, (name, title, sub) in enumerate(files):
    c1, accent, c2 = palettes[i % len(palettes)]
    img = make_gradient((800, 500), c1, (c1[0] + 8, c1[1] + 15, c1[2] + 20))
    d = ImageDraw.Draw(img)
    d.ellipse([-80, -80, 220, 220], fill=tuple(max(0, x - 40) for x in accent))
    d.ellipse([550, 250, 900, 600], fill=tuple(max(0, x - 50) for x in c2))
    draw_label(img, title, sub)
    path = projects / name
    img.save(path, quality=90)
    print("Created", name)

print("Done")
