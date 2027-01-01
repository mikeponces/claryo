"""The landing page's pictures of the app (index.html), by day or at night: the phone's five screens,
the five pages, and the household's two scenes, each a still and an eight-second film.

    python3 -I _plan/pictures/landing_pictures.py [--night] <screens folder> <learn folder> <mocks folder>
    python3 -I _plan/pictures/landing_pictures.py [--night] --ipad=<ipad folder>

The three folders are what the app's picture tests wrote: website_screens_test, website_learn_test and
website_mocks_test (README.md here says how to run them, and how to draw them at night). By day the
pictures go to assets/scene/; with --night to the same names under assets/scene/night/, where
assets/js/theme.js looks for them. --only=<name> writes that one picture or film, so its folder needs
only its own. --ipad=<folder> writes the six iPad pictures from what website_ipad_test wrote, and
with no other folder given writes only those. Needs Pillow, and ffmpeg for the films.
"""
import os, subprocess, sys, tempfile
from PIL import Image

NIGHT = '--night' in sys.argv
ONLY = [a[7:] for a in sys.argv if a.startswith('--only=')]
IPAD = next((a[7:] for a in sys.argv if a.startswith('--ipad=')), None)
FOLDERS = [a for a in sys.argv[1:] if not a.startswith('--')][:3]
if not FOLDERS and IPAD: FOLDERS = [None] * 3   # the iPad set alone
SCREENS, LEARN, MOCKS = FOLDERS
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
OUT = os.path.join(ROOT, 'assets', 'scene', *(['night'] if NIGHT else []))
PHONE = (0, 0, 780, 1688)   # a bare phone at 2x

# name on the site: (folder, the test's picture). A page taller than a phone is cut at the phone's foot.
STILLS = {
    'home': (LEARN, 'home-site'),
    'budget': (SCREENS, 'budget'),
    'cash-flow': (SCREENS, 'cash-flow'),
    'protection': (SCREENS, 'protection'),
    'growth': (SCREENS, 'growth'),
    'page-plan': (SCREENS, 'page-plan'),
    'page-life-coverage': (SCREENS, 'page-life-coverage'),
    'page-emergency-fund': (MOCKS, 'fund-site'),
    'page-projected-wealth': (MOCKS, 'wealth-1-2'),   # 15% of income invested, 30 years
    'page-portfolio': (MOCKS, 'portfolio-0'),         # the core picked
}
# name on the site: (the test's folder of 96 whole-phone frames, the scene's rows in a frame, frames
# at the end that ease back into the first, columns of sky added at each side). The walk loops by
# itself: eight seconds is a whole number of everyone's paces. The couch has no fixed beat. Its rows run
# from under Home's own line to over the name tags, so nobody's hair is cut, and its sides are widened
# because the lamp and the dog's tail reach the picture's edge, where the page fades it (2026-12-31).
FILMS = {
    'walking': ('film-walking', (250, 724), 0, 0),
    'at-home': ('film-at-home', (246, 724), 16, 30),
}

# name on the site: (the test's picture, its width on the site in pixels). An iPad is drawn at 2x
# (1640x2360 upright, 2360x1640 on its side) and shown up to 435 wide upright and 625 on its side, so
# each is kept at its own points, about twice that. index.html states these sizes, so change both
# together.
IPADS = {
    'ipad-cash-flow-up': ('ipad-cash-flow-up', 820),
    'ipad-protection-up': ('ipad-protection-up', 820),
    'ipad-growth-up': ('ipad-growth-up', 820),
    'ipad-expenses': ('ipad-expenses', 1180),
    'ipad-life': ('ipad-life', 1180),
    'ipad-portfolio': ('ipad-portfolio', 1180),
}

def widen(im, side):
    """[im] with [side] columns more at each side: its own edge column, which is sky, carried out."""
    if not side: return im
    out = Image.new('RGB', (im.width + 2 * side, im.height))
    out.paste(im.crop((0, 0, 1, im.height)).resize((side, im.height)), (0, 0))
    out.paste(im.crop((im.width - 1, 0, im.width, im.height)).resize((side, im.height)), (im.width + side, 0))
    out.paste(im, (side, 0))
    return out

os.makedirs(OUT, exist_ok=True)
for name, (src, width) in IPADS.items():
    if not IPAD or (ONLY and name not in ONLY): continue
    im = Image.open(os.path.join(IPAD, src + '.png')).convert('RGB')
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(os.path.join(OUT, name + '.webp'), quality=84, method=6)

for name, (folder, src) in STILLS.items():
    if folder is None or (ONLY and name not in ONLY): continue
    im = Image.open(os.path.join(folder, src + '.png')).convert('RGB').crop(PHONE)
    im.save(os.path.join(OUT, name + '.webp'), quality=86, method=6)

for name, (folder, (top, foot), ease, side) in FILMS.items():
    if SCREENS is None or (ONLY and name not in ONLY): continue
    frames = sorted(f for f in os.listdir(os.path.join(SCREENS, folder)) if f.endswith('.png'))
    scene = lambda f: widen(Image.open(os.path.join(SCREENS, folder, f)).convert('RGB').crop((0, top, 780, foot)), side)
    first = scene(frames[0])
    first.save(os.path.join(OUT, name + '.webp'), quality=86, method=6)
    with tempfile.TemporaryDirectory() as cut:
        for i, f in enumerate(frames):
            left = len(frames) - i   # frames to go, this one counted
            im = scene(f) if left > ease else Image.blend(scene(f), first, 1 - left / (ease + 1))
            im.save(os.path.join(cut, f'f{i:04d}.png'))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '12', '-i', os.path.join(cut, 'f%04d.png'),
                        '-c:v', 'libx264', '-preset', 'slow', '-tune', 'animation', '-crf', '27',
                        '-pix_fmt', 'yuv420p', '-movflags', '+faststart', os.path.join(OUT, name + '.mp4')], check=True)

for f in sorted(os.listdir(OUT)):
    if os.path.isfile(os.path.join(OUT, f)): print(f'{f:28} {os.path.getsize(os.path.join(OUT, f)) // 1024:4} KB')
