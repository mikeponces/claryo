"""Copies of the app's five Figtree files with a peso sign (U+20B1) added, for taking the website's
pictures. Figtree has none, and a Flutter test has no system font to fall back on, so "₱" draws as a
blank box there. A phone draws it from its own system font. The glyph here is the font's own P with
two bars as thick as its hyphen, so it sits with the figures beside it.

    python3 -m venv /tmp/fv && /tmp/fv/bin/pip install fonttools
    /tmp/fv/bin/python _plan/pictures/peso_fonts.py <app repo>/assets/google_fonts <out folder>

Then, in the app repo:
    flutter test --dart-define=REPORT_PICTURES=<pictures folder> --dart-define=WEBSITE_FONTS=<out folder> \\
        test/report_pictures/website_screens_test.dart
"""
import os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
for name in ('Regular', 'Medium', 'SemiBold', 'Bold', 'ExtraBold'):
    f = TTFont(os.path.join(SRC, f'Figtree-{name}.ttf'))
    cmap = f.getBestCmap(); gs = f.getGlyphSet(); glyf = f['glyf']
    P, hyphen = cmap[ord('P')], cmap[ord('-')]
    cap = f['OS/2'].sCapHeight
    bar = round((glyf[hyphen].yMax - glyf[hyphen].yMin) * 0.78)
    adv, lsb = f['hmtx'][P]
    pad = round(adv * 0.085)
    x0, x1 = glyf[P].xMin - pad, glyf[P].xMax + round(pad * 0.6)
    pen = TTGlyphPen(gs)
    rec = DecomposingRecordingPen(gs); gs[P].draw(rec); rec.replay(pen)
    for yc in (cap * 0.775, cap * 0.565):
        y0, y1 = round(yc - bar / 2), round(yc + bar / 2)
        pen.moveTo((x0, y0)); pen.lineTo((x0, y1)); pen.lineTo((x1, y1)); pen.lineTo((x1, y0)); pen.closePath()
    g = pen.glyph(); g.flags[0] |= 0x40   # the bars overlap the P
    if 'uni20B1' not in f.getGlyphOrder(): f.setGlyphOrder(f.getGlyphOrder() + ['uni20B1'])
    glyf['uni20B1'] = g
    f['hmtx']['uni20B1'] = (adv + pad, lsb - pad)
    for table in f['cmap'].tables:
        if table.isUnicode(): table.cmap[0x20B1] = 'uni20B1'
    f.save(os.path.join(OUT, f'Figtree-{name}.ttf'))
    print(name, 'bar', bar)
