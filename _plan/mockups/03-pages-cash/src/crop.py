"""Cut the two other Cash Flow pages, to set beside consumer debt. Stand-ins only."""
import os
from PIL import Image
R = '/Users/msanchez92/cursorai-repositories/claryo-mobile-flutter-supabase/docs/runs/'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'img') + '/'
jobs = [
 ('fund',     '10-budget-polish/pictures/mock-b14-fund-1-final.png',       (52, 146, 780, 2500)),   # 4.2 months, three accounts
 ('earmarks', '10-budget-polish/pictures/mock-b3-cash-4-earmark-cases.png', (872, 148, 780, 2360)),  # five things
]
for name, f, (x, y, w, h) in jobs:
    im = Image.open(R + f).convert('RGB'); px = im.load(); bg = px[2, 2]
    isbg = lambda c: all(abs(c[i]-bg[i]) <= 6 for i in range(3))
    x0, y0, x1, y1 = max(0, x-12), max(0, y-12), min(im.width-1, x+w+12), min(im.height-1, y+h+12)
    ym, xm = (y0+y1)//2, (x0+x1)//2
    while isbg(px[x0, ym]): x0 += 1
    while isbg(px[x1, ym]): x1 -= 1
    while isbg(px[xm, y0]): y0 += 1
    while isbg(px[xm, y1]): y1 -= 1
    c = im.crop((x0, y0, x1+1, min(y1+1, y0+1688)))
    if c.height < 1688:   # a shorter picture: carry its last row down to a whole screen
        full = Image.new('RGB', (c.width, 1688)); full.paste(c, (0, 0))
        # the plainest of the last rows, so no icon or letter is smeared down the screen
        plain = min(range(c.height-60, c.height-2), key=lambda yy: len(set(c.crop((0, yy, c.width, yy+1)).getdata())))
        row = c.crop((0, plain, c.width, plain+1)).resize((c.width, 1688-plain))
        full.paste(row, (0, plain)); c = full
    c.save(OUT + name + '.webp', quality=86, method=6)
    print(name, c.size, os.path.getsize(OUT + name + '.webp')//1024, 'KB')
