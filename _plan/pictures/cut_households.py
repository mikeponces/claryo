"""Cut the household out of the app's own Home pictures (written by the app repo's
`test/report_pictures/website_screens_test.dart`) for the landing page: the four, drawn in the phone's Home and on the link preview. Home's sky is grown away from the picture's edges; what is left is the people.

    python3 -I _plan/pictures/cut_households.py <folder with home.png and home-six.png>
"""
import os, sys
from collections import deque
from PIL import Image, ImageFilter
SRC = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'scene')

def kept(c):
    """Never sky: the lilac of a dress (bluer than the sky is, and not green enough), pink, and the whites."""
    r, g, b = c
    if b - g >= 20 and r >= g - 2: return True
    if r - g >= 25: return True                                 # the pink of a dress
    if max(c) - min(c) <= 12 and min(c) >= 238: return True   # brighter than the glow behind them gets
    return False
def sky(c): return min(c) >= 140 and max(c) - min(c) <= 78 and not kept(c)
def cut(im, T=4):
    W, H = im.size; p = im.load()
    seen = bytearray(W * H); q = deque()
    for x in range(W):
        for y in (0, H - 1): seen[y * W + x] = 1; q.append((x, y))
    for y in range(H):
        for x in (0, W - 1): seen[y * W + x] = 1; q.append((x, y))
    while q:
        x, y = q.popleft(); c = p[x, y]
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < W and 0 <= ny < H and not seen[ny * W + nx]:
                d = p[nx, ny]
                if sky(d) and max(abs(c[i] - d[i]) for i in range(3)) <= T:
                    seen[ny * W + nx] = 1; q.append((nx, ny))
    mask = Image.frombytes('L', (W, H), bytes(0 if v else 255 for v in seen))
    mask = mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.7))
    out = im.convert('RGBA'); out.putalpha(mask)
    return out.crop(mask.point(lambda v: 255 if v > 8 else 0).getbbox())

# Each is cut from the band the people stand in; the sky runs to that band's edges, where the growing starts.
for name, src in (('family', 'home.png'),):   # the six are shown at home now, not as a portrait
    im = Image.open(os.path.join(SRC, src)).convert('RGB').crop((0, 242, 780, 714))   # under Home's line of words, over the name tags
    out = cut(im)
    out.save(os.path.join(OUT, name + '.webp'), quality=90, method=6)
    prev = Image.new('RGB', out.size, '#F5F2F8'); prev.paste(out, (0, 0), out)
    prev.save('/private/tmp/claude-501/s/893641118364/scratchpad/look/' + name + '-cut.png')
    print(name, out.size, os.path.getsize(os.path.join(OUT, name + '.webp')) // 1024, 'KB')
