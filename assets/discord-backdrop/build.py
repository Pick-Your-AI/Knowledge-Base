"""Build the Pick Your AI Discord video backdrops.

Writes the SVG sources in sources/ and renders every PNG in this folder with
headless Chromium (set CHROMIUM to its path if it is not on PATH as chromium).

    python3 assets/discord-backdrop/build.py

The illustration is drawn here from brand-palette shapes; no image model is
involved. The logo is the brand kit's horizontal lockup, copied unchanged into
sources/ and embedded byte for byte (base64) on top with its clear space (kit imagery.md: "Text and the
logo go on top, never inside").

Each design is rendered twice:
  *.png             reads correctly for the people watching you (use this one)
  *-preflipped.png  the same image flipped left to right, for setups whose
                    outgoing video is mirrored (for example an OBS "Flip
                    horizontal" filter feeding a virtual camera). After that
                    mirroring, viewers see it the right way round.
"""
from __future__ import annotations

import base64
import math
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = HERE / 'sources'
W, H = 1920, 1080

# Brand palette only (kit colours.md and imagery.md). No amber here: the
# logo's dot is the image's single amber accent.
THEMES = {
    'dark': {
        'bg_from': '#080e16', 'bg_to': '#042f2e',
        'grid': '#0f766e', 'grid_opacity': 0.16,
        'top': '#14b8a6', 'left': '#0f766e', 'right': '#115e59',
        'edge': '#5eead4', 'edge_opacity': 0.55,
        'logo': 'lockup-horizontal-on-dark.svg',
    },
    'light': {
        'bg_from': '#f4f8f7', 'bg_to': '#f0fdfa',
        'grid': '#0f766e', 'grid_opacity': 0.10,
        'top': '#5eead4', 'left': '#14b8a6', 'right': '#0f766e',
        'edge': '#f0fdfa', 'edge_opacity': 0.9,
        'logo': 'lockup-horizontal-on-light.svg',
    },
}

COS, SIN = math.cos(math.radians(30)), math.sin(math.radians(30))
LOGO_H = 96          # mark height in px; the lockup is 144.77 x 32 units
LOGO_W = 144.77 * LOGO_H / 32
MARGIN = 72          # well beyond the quarter-mark clear space (16 px)


def iso(ox, oy, s, x, y, z):
    return ox + (x - y) * COS * s, oy + (x + y) * SIN * s - z * s


def poly(points, fill, t, opacity=1.0):
    d = ' '.join(f'{x:.1f},{y:.1f}' for x, y in points)
    return (f'<polygon points="{d}" fill="{fill}" fill-opacity="{opacity}" '
            f'stroke="{t["edge"]}" stroke-opacity="{t["edge_opacity"]}" stroke-width="1.5" stroke-linejoin="round"/>')


def block(ox, oy, s, x, y, z, w, d, h, t, opacity=1.0):
    """An isometric box: top, left and right faces."""
    p = lambda a, b, c: iso(ox, oy, s, a, b, c)
    top = [p(x, y, z + h), p(x + w, y, z + h), p(x + w, y + d, z + h), p(x, y + d, z + h)]
    left = [p(x, y + d, z), p(x + w, y + d, z), p(x + w, y + d, z + h), p(x, y + d, z + h)]
    right = [p(x + w, y, z), p(x + w, y + d, z), p(x + w, y + d, z + h), p(x + w, y, z + h)]
    return poly(left, t['left'], t, opacity) + poly(right, t['right'], t, opacity) + poly(top, t['top'], t, opacity)


def tier_stack(ox, oy, s, t):
    """Seven stacked layers, a nod to the builder's seven tiers."""
    parts, z = [], 0.0
    for i in range(7):
        inset = 0.35 * (i % 2)
        parts.append(block(ox, oy, s, inset, inset, z, 6 - 2 * inset, 6 - 2 * inset, 0.55, t))
        z += 0.85
    return ''.join(parts)


def chips(ox, oy, s, t):
    """A few loose modules floating beside the stack."""
    spots = [(-3.2, 7.5, 2.0, 1.4), (8.4, -1.5, 3.4, 1.0), (2.0, 10.5, 0.0, 1.6), (-4.5, 2.0, 5.6, 0.9)]
    return ''.join(block(ox, oy, s, x, y, z, k, k, k * 0.6, t, 0.85) for x, y, z, k in spots)


def grid(t):
    """A faint isometric floor grid across the lower part of the frame."""
    lines, step = [], 64
    for i in range(-40, 40):
        x0 = i * step * 2
        lines.append(f'<line x1="{x0}" y1="{H}" x2="{x0 + 2 * H}" y2="0"/>')
        lines.append(f'<line x1="{x0}" y1="{H}" x2="{x0 - 2 * H}" y2="0"/>')
    return (f'<g stroke="{t["grid"]}" stroke-opacity="{t["grid_opacity"]}" stroke-width="1" '
            f'mask="url(#floor)">{"".join(lines)}</g>')


def design(theme: str, logo_side: str) -> str:
    t = THEMES[theme]
    # The illustration sits on the side away from the logo; the centre stays
    # calm because that is where the person on camera is.
    art_left = logo_side == 'right'
    ox = 330 if art_left else W - 330
    illustration = tier_stack(ox, 560, 44, t) + chips(ox, 560, 44, t)
    if art_left:
        illustration = f'<g transform="translate({2 * ox} 0) scale(-1 1)">{illustration}</g>'
    lx = MARGIN if logo_side == 'left' else W - MARGIN - LOGO_W
    # The kit's file, byte for byte, as a data URI: an SVG shown as an image
    # cannot load external files, and re-drawing the logo is not allowed.
    logo = 'data:image/svg+xml;base64,' + base64.b64encode((SOURCES / t['logo']).read_bytes()).decode('ascii')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Pick Your AI video backdrop">
<title>Pick Your AI video backdrop ({theme}, logo {logo_side})</title>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg_from']}"/><stop offset="1" stop-color="{t['bg_to']}"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0.45" stop-color="#ffffff" stop-opacity="0"/><stop offset="1" stop-color="#ffffff" stop-opacity="1"/></linearGradient>
<mask id="floor"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
{grid(t)}
<g>{illustration}</g>
<image href="{logo}" x="{lx:.1f}" y="{MARGIN}" width="{LOGO_W:.1f}" height="{LOGO_H}"/>
</svg>
'''


def render(svg: Path, png: Path, flip: bool, chromium: str) -> None:
    style = 'transform:scaleX(-1);' if flip else ''
    page = (f'<!doctype html><html><body style="margin:0;background:#080e16">'
            f'<img src="{svg.name}" width="{W}" height="{H}" style="display:block;{style}"></body></html>')
    with tempfile.TemporaryDirectory() as tmp:
        html = svg.parent / f'.render-{svg.stem}.html'
        html.write_text(page, encoding='utf-8')
        try:
            result = subprocess.run([chromium, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                                     '--force-device-scale-factor=1', f'--window-size={W},{H}',
                                     f'--user-data-dir={tmp}', '--allow-file-access-from-files',
                                     f'--screenshot={png}', html.as_uri()],
                                    capture_output=True, text=True, timeout=120)
            if result.returncode != 0 or not png.exists():
                # Chromium's own message is the useful part (for example a
                # sandbox refusal when run as root in a container).
                raise SystemExit(f'Chromium failed to render {svg.name} '
                                 f'(exit {result.returncode}):\n{result.stderr.strip()}')
        finally:
            html.unlink(missing_ok=True)


def main() -> None:
    chromium = os.environ.get('CHROMIUM') or shutil.which('chromium') or shutil.which('chromium-browser')
    if not chromium:
        raise SystemExit('Set CHROMIUM to a Chromium or Chrome binary')
    SOURCES.mkdir(exist_ok=True)
    for theme in THEMES:
        for side in ('left', 'right'):
            name = f'discord-backdrop-{theme}-{side}'
            svg = SOURCES / f'{name}.svg'
            svg.write_text(design(theme, side), encoding='utf-8')
            render(svg, HERE / f'{name}.png', False, chromium)
            render(svg, HERE / f'{name}-preflipped.png', True, chromium)
            print('built', name)


if __name__ == '__main__':
    main()
