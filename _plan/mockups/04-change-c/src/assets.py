"""Stand-in pictures for mockup 4's final round, cut from the runs' picture sheets.
The family: a grandparent, dad, mom and two children from the first run's ending, plus the dog from Home's
seven-person portrait (same scale). The built page takes the app's own drawing of exactly this cast."""
import os, sys
from collections import deque
from PIL import Image, ImageFilter
R = '/Users/msanchez92/cursorai-repositories/claryo-mobile-flutter-supabase/docs/runs/'
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'img') + '/'
LOOK = '/private/tmp/claude-501/s/893641118364/scratchpad/look/'
T = int(sys.argv[1]) if len(sys.argv) > 1 else 4

def soft(c): return min(c) >= 140 and max(c) - min(c) <= 78
def lavender(c):
    """The first run's sky: lavender at the rim, a peach glow in the middle. Not the cardigan and the
    striped shirt (bluer than the sky), and not the white of shoes, collar and hair (neutral)."""
    r, g, b = c
    if b - r >= 27: return False
    if max(c) - min(c) <= 8 and min(c) >= 200: return False
    if max(c) - min(c) <= 12 and min(c) >= 234: return False
    return soft(c)
def glow(c):
    """Sky caught between two people, where growing from the rim cannot reach."""
    r, g, b = c
    return min(c) >= 218 and 6 <= r - g <= 16 and max(c) - min(c) <= 30 and b - r < 27

def cut(im, T, skyish=soft, seeds=None, keep_largest=True):
    """Region-grow the soft background away from the picture's edges (and from any seed pixels)."""
    W, H = im.size; p = im.load()
    seen = bytearray(W*H); q = deque()
    for x in range(W):
        for y in (0, H-1): seen[y*W+x] = 1; q.append((x, y))
    for y in range(H):
        for x in (0, W-1): seen[y*W+x] = 1; q.append((x, y))
    if seeds:   # only patches of 150 pixels or more: teeth and collars are glow-coloured too
        mark = bytearray(W*H)
        for s0 in range(W*H):
            if mark[s0] or seen[s0] or not seeds(p[s0 % W, s0 // W]): continue
            mark[s0] = 1; patch = [s0]; i = 0
            while i < len(patch):
                t = patch[i]; i += 1; x, y = t % W, t // W
                for u in (t+1 if x < W-1 else -1, t-1 if x else -1, t+W if y < H-1 else -1, t-W if y else -1):
                    if u >= 0 and not mark[u] and not seen[u] and seeds(p[u % W, u // W]): mark[u] = 1; patch.append(u)
            if len(patch) >= 150:
                for t in patch: seen[t] = 1; q.append((t % W, t // W))
    while q:
        x, y = q.popleft(); c = p[x, y]
        for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
            if 0 <= nx < W and 0 <= ny < H and not seen[ny*W+nx]:
                d = p[nx, ny]
                if skyish(d) and max(abs(c[i]-d[i]) for i in range(3)) <= T:
                    seen[ny*W+nx] = 1; q.append((nx, ny))
    if keep_largest:   # drop anything that is not joined to the main figure
        comp = [0]*(W*H); best, n = (0, 0), 0
        for s in range(W*H):
            if seen[s] or comp[s]: continue
            n += 1; comp[s] = n; size = 0; q = deque([s])
            while q:
                t = q.popleft(); size += 1; x, y = t % W, t // W
                for u in (t+1 if x < W-1 else -1, t-1 if x else -1, t+W if y < H-1 else -1, t-W if y else -1):
                    if u >= 0 and not seen[u] and not comp[u]: comp[u] = n; q.append(u)
            if size > best[0]: best = (size, n)
        for s in range(W*H):
            if comp[s] != best[1]: seen[s] = 1
    mask = Image.frombytes('L', (W, H), bytes(0 if v else 255 for v in seen))
    mask = mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.7))
    out = im.convert('RGBA'); out.putalpha(mask)
    return out.crop(mask.point(lambda v: 255 if v > 8 else 0).getbbox())

who = Image.open(R + '10-budget-polish/pictures/mock-b18-first-6-who-stands.png').convert('RGB')
many = Image.open(R + '08-screen-polish/pictures/19-home-many-light.png').convert('RGB')
five = cut(who.crop((3350, 2580, 4108, 3082)), T, lavender, glow)
dog = cut(many.crop((548, 610, 760, 822)), T)
# the boy beside the dog in that portrait left a shoe and a shin on the dog's cut: rub them out
dp = dog.load()
for y in range(62, 130):
    for x in range(0, 34): dp[x, y] = (0, 0, 0, 0)
print('five', five.size, 'dog', dog.size)
gap = -6
fam = Image.new('RGBA', (five.width + gap + dog.width, max(five.height, dog.height)), (0, 0, 0, 0))
fam.alpha_composite(five, (0, fam.height - five.height))
fam.alpha_composite(dog, (five.width + gap, fam.height - dog.height))
fam.save(OUT + 'family6.png'); print('family6', fam.size)
prev = Image.new('RGB', fam.size, '#CFE2EC'); prev.paste(fam, (0, 0), fam); prev.save(LOOK + 'family6.png')

# P1: a face from the same portrait for each worry (the sky stays behind them)
ox, oy = 3350, 2580
faces = {'dad': (160, 0, 350, 190), 'mom': (290, 20, 480, 210), 'kids': (410, 125, 700, 415), 'nana': (25, 30, 215, 220)}
strip = Image.new('RGB', (4*250, 240), '#fff')
for i, (k, (a, b, c, d)) in enumerate(faces.items()):
    im = who.crop((ox+a, oy+b, ox+c, oy+d)).resize((240, 240), Image.LANCZOS)
    im.save(OUT + k + '.webp', quality=88); strip.paste(im, (i*250, 0))
strip.save(LOOK + 'faces.png')

# P2: one drawn thing from each place
tabs = os.path.join(HERE, '..', '..', '01-opening', 'img') + '/'
fund = Image.open(R + '10-budget-polish/pictures/mock-b14-fund-1-final.png').convert('RGB')
things = {
  'gate': (Image.open(os.path.join(HERE, '..', '..', '03-pages', 'img', 'plan.webp')).convert('RGB'), (185, 440, 595, 850)),
  'pool': (fund, (185, 610, 695, 1120)),
  'house': (Image.open(tabs + 'protect.webp').convert('RGB'), (262, 622, 578, 938)),
  'tree': (Image.open(tabs + 'growth.webp').convert('RGB'), (228, 478, 548, 798)),
}
strip = Image.new('RGB', (4*250, 240), '#fff')
for i, (k, (im, box)) in enumerate(things.items()):
    c = im.crop(box).resize((240, 240), Image.LANCZOS); c.save(OUT + k + '.webp', quality=88); strip.paste(c, (i*250, 0))
strip.save(LOOK + 'things.png')
