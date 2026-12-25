"""Wrap the snk output in a padded, rounded card so the snake stays inside a frame."""
import re, sys

PAD = 28
for path, bg, border in [("dist/github-snake.svg", "#ffffff", "#d0d7de"),
                         ("dist/github-snake-dark.svg", "#0d1117", "#30363d")]:
    s = open(path).read()
    x, y, w, h = map(float, re.search(r'viewBox="([^"]+)"', s).group(1).split())
    nx, ny, nw, nh = x - PAD, y - PAD, w + 2 * PAD, h + 2 * PAD
    s = re.sub(r'<svg viewBox="[^"]+" width="[^"]+" height="[^"]+"',
               f'<svg viewBox="{nx:g} {ny:g} {nw:g} {nh:g}" width="{nw:g}" height="{nh:g}"', s, count=1)
    card = (f'<rect x="{nx+1:g}" y="{ny+1:g}" width="{nw-2:g}" height="{nh-2:g}" rx="16" '
            f'fill="{bg}" stroke="{border}" stroke-width="1.5"/>')
    s = re.sub(r'(<desc>.*?</desc>)', r'\1' + card, s, count=1)
    open(path, "w").write(s)
    print("framed", path)
