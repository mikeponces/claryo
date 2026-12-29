"""Build the mockups. MOCKUP TOOLING ONLY, not site code.

    python3 -I _plan/mockups/build.py 01-opening [02-order ...]

For each folder: every src/*.html becomes ONE self-contained file beside src/ (stylesheet,
fonts and pictures inlined), so it opens whole from the file pane, a browser or a server.
Then Chrome takes a picture of each way at 1280x800 and 390x844 and they are laid out on
sheet.jpg, the decision sheet.

Only src/, img/ and each sheet.jpg are kept in git (see .gitignore): the built pages and the pictures
the sheets are laid out from are made again by running this.
"""
import base64, json, mimetypes, os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, '..', '..', 'assets', 'fonts')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'


def data_uri(path):
    mime = mimetypes.guess_type(path)[0] or {'.webp': 'image/webp', '.woff2': 'font/woff2'}[os.path.splitext(path)[1]]
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(path, 'rb').read()).decode())


def inline(src):
    base = os.path.dirname(src)
    html = open(src).read()

    def css(m):
        path = os.path.normpath(os.path.join(base, m.group(1)))
        text = open(path).read()
        text = re.sub(r'url\(([^)]+)\)', lambda u: 'url(%s)' % data_uri(os.path.normpath(os.path.join(os.path.dirname(path), u.group(1)))), text)
        return '<style>\n%s</style>' % text

    html = re.sub(r'<link rel="stylesheet" href="([^"]+)">', css, html)
    html = re.sub(r'src="(?!data:|https?:)([^"]+)"', lambda m: 'src="%s"' % data_uri(os.path.normpath(os.path.join(base, m.group(1)))), html)
    return html


def shoot(url, w, h, out):
    # Chrome will not open a window under 500 wide, so a narrow page is framed and cropped.
    with tempfile.TemporaryDirectory() as tmp:
        target, win = url, w
        if w < 500:
            frame = os.path.join(tmp, 'frame.html')
            open(frame, 'w').write('<body style="margin:0;background:#fff"><iframe src="%s" style="border:0;display:block;width:%dpx;height:%dpx"></iframe>' % (url, w, h))
            target, win = 'file://' + frame, 600
        raw = os.path.join(tmp, 'raw.png')
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                        '--force-device-scale-factor=2', '--virtual-time-budget=6000', '--user-data-dir=' + os.path.join(tmp, 'p'),
                        '--window-size=%d,%d' % (win, h), '--screenshot=' + raw, target],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
        Image.open(raw).convert('RGB').crop((0, 0, w * 2, h * 2)).save(out)


def font(weight, size):
    return ImageFont.truetype(os.path.join(FONTS, 'Figtree-%s.ttf' % weight), size)


def wrap(draw, text, f, width):
    lines, line = [], ''
    for word in text.split():
        trial = (line + ' ' + word).strip()
        if draw.textlength(trial, font=f) <= width: line = trial
        else: lines.append(line); line = word
    return lines + [line]


def sheet(folder, spec):
    pad, dw, k = 56, 1100, 1100 / 2560
    # A sheet may ask for taller windows ("desktop_h", "phone_h") so a whole section shows.
    H, P = spec.get('desktop_h', 800), spec.get('phone_h', 844)
    dh, pw, ph = round(H * 2 * k), round(780 * k), round(P * 2 * k)
    width = pad * 2 + dw + 40 + pw
    ways = spec['ways']
    img = Image.new('RGB', (width, 4000 + 1200 * len(ways)), '#DDE2E7')
    d = ImageDraw.Draw(img)
    ink, quiet = '#1B1830', '#5E5A70'
    y = pad
    d.text((pad, y), spec['title'], font=font('ExtraBold', 40), fill=ink); y += 60
    for line in wrap(d, spec['note'], font('Medium', 22), width - pad * 2):
        d.text((pad, y), line, font=font('Medium', 22), fill=quiet); y += 31
    for way in ways:
        y += 34
        d.text((pad, y), way['label'], font=font('ExtraBold', 30), fill=ink)
        if way.get('tag'):
            x = pad + d.textlength(way['label'], font=font('ExtraBold', 30)) + 16
            tw = d.textlength(way['tag'], font=font('Bold', 19))
            d.rounded_rectangle((x, y + 4, x + tw + 22, y + 36), 8, fill='#14202B')
            d.text((x + 11, y + 8), way['tag'], font=font('Bold', 19), fill='#fff')
        y += 46
        for line in wrap(d, way['says'], font('Medium', 22), width - pad * 2):
            d.text((pad, y), line, font=font('Medium', 22), fill=ink); y += 31
        y += 14
        for name, w, h, x, tw, th in (('desktop', 1280, H, pad, dw, dh), ('phone', 390, P, pad + dw + 40, pw, ph)):
            shot = os.path.join(folder, 'pictures', '%s-%s.png' % (way['key'], name))
            os.makedirs(os.path.dirname(shot), exist_ok=True)
            shoot('file://' + os.path.join(folder, way['key'] + '.html') + way.get(name, ''), w, h, shot)
            img.paste(Image.open(shot).resize((tw, th), Image.LANCZOS), (x, y))
        y += max(dh, ph) + 8
    img.crop((0, 0, width, y + pad - 8)).save(os.path.join(folder, 'sheet.jpg'), quality=86, optimize=True)


for name in sys.argv[1:]:
    folder = os.path.join(HERE, name)
    for f in sorted(os.listdir(os.path.join(folder, 'src'))):
        if f.endswith('.html'):
            out = inline(os.path.join(folder, 'src', f))
            open(os.path.join(folder, f), 'w').write(out)
            print('%s/%s  %d KB' % (name, f, len(out) // 1024))
    spec = os.path.join(folder, 'src', 'sheet.json')
    if os.path.exists(spec):
        sheet(folder, json.load(open(spec)))
        print('%s/sheet.jpg' % name)
