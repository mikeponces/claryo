import sys
from collections import deque
from PIL import Image, ImageFilter
SRC = '/Users/msanchez92/cursorai-repositories/claryo-mobile-flutter-supabase/docs/runs/09-tabs-polish/pictures/item01-home-name-after.png'
OUT = '/Users/msanchez92/cursorai-repositories/claryo/_plan/mockups/02-order/img/family-cut.png'
T = int(sys.argv[1]) if len(sys.argv) > 1 else 4
sheet = Image.open(SRC).convert('RGB')
px = sheet.load(); bg = px[2, 2]
x0, y0 = 30, 30
while all(abs(px[x0, 800][i]-bg[i]) <= 6 for i in range(3)): x0 += 1
while all(abs(px[400, y0][i]-bg[i]) <= 6 for i in range(3)): y0 += 1
im = sheet.crop((x0+20, y0+236, x0+760, y0+806))   # the family, their tags, and sky to spare
W, H = im.size; p = im.load()
def skyish(c): return min(c) >= 140 and max(c) - min(c) <= 78
seen = bytearray(W*H); q = deque()
for x in range(W):
    for y in (0, H-1):
        if not seen[y*W+x]: seen[y*W+x] = 1; q.append((x, y))
for y in range(H):
    for x in (0, W-1):
        if not seen[y*W+x]: seen[y*W+x] = 1; q.append((x, y))
while q:
    x, y = q.popleft(); c = p[x, y]
    for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
        if 0 <= nx < W and 0 <= ny < H and not seen[ny*W+nx]:
            d = p[nx, ny]
            if skyish(d) and max(abs(c[i]-d[i]) for i in range(3)) <= T:
                seen[ny*W+nx] = 1; q.append((nx, ny))
mask = Image.frombytes('L', (W, H), bytes(0 if v else 255 for v in seen))
mask = mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.7))
out = im.convert('RGBA'); out.putalpha(mask)
box = mask.point(lambda v: 255 if v > 8 else 0).getbbox()
out = out.crop(box); out.save(OUT)
kept = sum(1 for v in seen if not v) / (W*H)
print('T', T, 'size', out.size, 'kept %.0f%%' % (kept*100))
# preview on the site's ground
prev = Image.new('RGB', out.size, '#F5F2F8'); prev.paste(out, (0, 0), out)
prev.save('/private/tmp/claude-501/s/893641118364/scratchpad/look/cut-T%d.png' % T)
