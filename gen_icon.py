from PIL import Image, ImageDraw

SIZE = 512
BG = (46, 125, 50)        # 健康绿
FG = (255, 255, 255)
ACCENT = (200, 230, 201)

def make(size):
    img = Image.new("RGB", (size, size), BG)
    d = ImageDraw.Draw(img)
    s = size / 512.0
    # 哑铃：两端圆头 + 横杆
    cy = 256 * s
    # 横杆
    bar_w = 230 * s
    bar_h = 26 * s
    d.rectangle([(256 - bar_w/2)*s, (cy - bar_h/2), (256 + bar_w/2)*s, (cy + bar_h/2)], fill=FG)
    # 两端配重（外大内小两截）
    for cx in (256 - bar_w/2, 256 + bar_w/2):
        r_out = 70 * s
        r_in = 46 * s
        d.ellipse([cx - r_out, cy - r_out, cx + r_out, cy + r_out], fill=FG)
        d.ellipse([cx - r_in, cy - r_in, cx + r_in, cy + r_in], fill=BG)
    # 中心小环点缀
    d.ellipse([256*s - 16*s, cy - 16*s, 256*s + 16*s, cy + 16*s], fill=ACCENT)
    return img

for nm, sz in (("icon-192.png", 192), ("icon-512.png", 512), ("apple-touch-icon.png", 512)):
    make(sz).save(nm)
    print("saved", nm)
