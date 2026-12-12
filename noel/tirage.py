import sys
from PIL import Image, ImageDraw, ImageFont

name = sys.argv[1]
out = sys.argv[2]
im = Image.open('/home/claude/noel/out/soa-story-tirage-base.png').convert('RGB')
d = ImageDraw.Draw(im)
box = (101, 716, 979, 937)  # zone sombre vide du visuel
size = 78
while True:
    f = ImageFont.truetype('/home/claude/noel/fonts/serif.ttf', size)
    if d.textlength(name, font=f) <= 800 or size <= 40:
        break
    size -= 2
cx = (box[0] + box[2]) / 2
cy = (box[1] + box[3]) / 2
d.text((cx, cy), name, font=f, fill=(243, 235, 221), anchor='mm')
im.save(out, quality=94)
print(size)
