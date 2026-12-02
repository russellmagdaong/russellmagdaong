"""Builds the images used by the profile README, drawn in the portfolio's own style.

Everything comes from the portfolio's art and data, so the README and https://russm.vercel.app
look like one place: the street header is the portfolio's street (its layers, shops and pixel-me,
animated as in the game), headings are the shop signs, buttons are the yellow "press me" keys,
and the tools and awards are the pegboard and the display case.

Text is drawn as outlines taken from the Jersey 10 pixel face, so the images look the same on
every machine and need no font loading. Point the script at a checkout of the portfolio repo:

    python assets/build/make_assets.py C:/path/to/Portfolio

Requires: pip install fonttools pillow
"""
import base64
import io
import json
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from PIL import Image

OUT = Path(__file__).resolve().parent.parent.parent  # the repo root
SRC = Path(sys.argv[1] if len(sys.argv) > 1 else "../Portfolio").resolve()
FONT = SRC / "node_modules/@fontsource/jersey-10/files/jersey-10-latin-400-normal.woff"

# ---- The portfolio's palette (DESIGN.md) ------------------------------------------------------
INK = "#0d0b1a"
NIGHT = "#171433"
RULE = "#35354c"
READING = "#b3b6c9"
SOFT = "#8c8fa8"
WHITE = "#ffffff"
PRESS = "#ffe91f"
PLATE = "#1a1926"
PLATE_LINE = "#4b4c64"
PLATE_EDGE = "#686a84"
SODIUM = "#ffcd78"
SIGNS = {
    # place: (sign colour, its darker neon)
    "home": ("#46e6e1", "#19788c"),
    "school": ("#be6eff", "#602c96"),
    "arcade": ("#ff4f9a", "#961e5a"),
    "store": ("#7cf05a", "#28783c"),
    "trophy-shop": ("#ffe24d", "#96781e"),
    "post-office": ("#ff463c", "#8c1c24"),
}

# ---- Words ------------------------------------------------------------------------------------
HANDLE = "RUSSM"
NAME = "Russell Magdaong"
# The same lines the portfolio's hero types out (src/data/site.ts, dialogue).
DIALOGUE = [
    "I build games that teach things.",
    "Godot up front, plain code behind it.",
    "ODIN, my thesis, is defended.",
    "Now building NOVA, a voice assistant.",
    "Open to software engineering and game dev internships.",
]
SECONDS_PER_LINE = 4.5
SECONDS_PER_CHAR = 0.035

TOOLS = [
    ("Games", [("Godot 4", "godot"), ("GDScript", None)]),
    ("Web", [("TypeScript", "typescript"), ("React", "react"), ("Vite", "vitejs"), ("Tailwind CSS", "tailwindcss")]),
    ("Backend + data", [("C#", "csharp"), ("ASP.NET Core", "dotnetcore"), ("PostgreSQL", "postgresql"),
                        ("SQLite", "sqlite"), ("Supabase", "supabase")]),
    ("Also", [("Java", "java"), ("Python", "python"), ("C++", "cplusplus")]),
]

AWARDS = [
    ("1st Runner-Up", "GCash ImaGnation 2026"),
    ("2nd Runner-Up", "ACM TechSprint 2026"),
    ("Dean's Lister", "FEU Tech, 2025 - 2026"),
    ("6th Runner-Up", "ARTwakening 2024"),
    ("PMI Project Management Ready", "Project Management Institute, 2026"),
    ("IT Specialist: Python", "Certiport, 2025"),
    ("Presented the ODIN paper", "FEU Tech Research Colloquium 2026"),
    ("DOST-SEI Scholar", "Department of Science and Technology"),
]

PROJECTS = {
    # name: (screenshot from the portfolio's gallery, stack)
    "odin": (SRC / "src/assets/projects/odin/battle.png", ["Godot 4", "GDScript", "ASP.NET Core 8", "PostgreSQL", "React"]),
    "tako": (SRC / "src/assets/projects/tako/billiard-hall.png", ["Godot 4", "GDScript", "SQLite", "Supabase", "Gemini 2.5 Flash"]),
    "algebrawl": (SRC / "src/assets/projects/algebrawl/title.png", ["React 19", "TypeScript", "Vite", "Tailwind CSS", "KaTeX"]),
    "nova": (SRC / "src/assets/projects/nova/mascots.png",
             ["Python", "PySide6", "Claude Code CLI", "faster-whisper", "Vosk", "Kokoro TTS"]),
}

ICONS = {
    "linkedin": '<path transform="scale(.8333)" d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 0 1-2.063-2.065 2.064 2.064 0 1 1 2.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>',
    "facebook": '<path transform="scale(.8333)" d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/>',
    "email": '<g fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="miter"><rect x="1.5" y="3.5" width="17" height="13"/><path d="M2 5l8 6 8-6"/></g>',
    "play": '<path d="M5 2.5l12 7.5-12 7.5z"/>',
    "source": '<path fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="square" d="M7 5l-5 5 5 5M13 5l5 5-5 5"/>',
    # Three chevrons, as on the portfolio's own Go buttons.
    "go": '<path d="M2 4h4l5 6-5 6H2l5-6zM10 4h4l5 6-5 6h-4l5-6z"/>',
}


# ---- Helpers ----------------------------------------------------------------------------------
def png_uri(img):
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def file_uri(path, kind="image/png"):
    return f"data:{kind};base64," + base64.b64encode(Path(path).read_bytes()).decode()


def esc(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")


def svg(w, h, label, body, css="", defs=""):
    style = f"<style>{css}</style>" if css else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{esc(label)}" shape-rendering="crispEdges">'
        f"<title>{esc(label)}</title>{style}<defs>{defs}</defs>{body}</svg>"
    )


def write(name, text):
    (OUT / name).write_text(text, encoding="utf-8")
    print(f"wrote {name} ({len(text.encode()) // 1024} KB)")


class Type:
    """Collects the glyph outlines one SVG needs and lays text out with them."""

    def __init__(self):
        self.font = TTFont(FONT)
        self.cmap = self.font.getBestCmap()
        self.glyphs = self.font.getGlyphSet()
        self.upm = self.font["head"].unitsPerEm
        self.defs = {}

    def width(self, text, size):
        return sum(self.glyphs[self.cmap[ord(c)]].width for c in text) * size / self.upm

    def cap(self, size):
        """Cap height, for centring a line of capitals in a box."""
        return self.font["OS/2"].sCapHeight * size / self.upm

    def text(self, text, x, y, size, fill, anchor="start", char_attrs=None):
        """Returns <use> elements for `text` with its baseline starting at (x, y)."""
        if anchor == "end":
            x -= self.width(text, size)
        elif anchor == "middle":
            x -= self.width(text, size) / 2
        scale = size / self.upm
        uses, pen_x = [], 0
        for i, ch in enumerate(text):
            name = self.cmap[ord(ch)]
            if ch != " ":
                if name not in self.defs:
                    pen = SVGPathPen(self.glyphs)
                    self.glyphs[name].draw(pen)
                    self.defs[name] = (f"g{ord(ch)}", pen.getCommands())
                extra = f" {char_attrs(i)}" if char_attrs else ""
                uses.append(f'<use href="#{self.defs[name][0]}" x="{pen_x}"{extra}/>')
            pen_x += self.glyphs[name].width
        return (
            f'<g transform="translate({x:.1f} {y:.1f}) scale({scale:.5f} -{scale:.5f})" fill="{fill}" '
            f'shape-rendering="auto">' + "".join(uses) + "</g>"
        )

    def glyph_defs(self):
        return "".join(f'<path id="{i}" d="{d}"/>' for i, d in self.defs.values())


# ---- The street header ------------------------------------------------------------------------
class Sprites:
    """Animated strips for the header: each one a clipped viewport whose image steps sideways."""

    def __init__(self, scale):
        self.scale = scale
        self.css = []
        self.n = 0

    def place(self, img, x, y, w, h, frames=1, durations=None, row=0, cols=None):
        s = self.scale
        cols = cols or frames
        rows = img.height // h
        body = (
            f'<svg x="{x * s}" y="{y * s}" width="{w * s}" height="{h * s}" viewBox="0 0 {w} {h}">'
            f'<g{{cls}}><image href="{png_uri(img)}" x="0" y="{-row * h}" width="{cols * w}" '
            f'height="{rows * h}" style="image-rendering:pixelated" preserveAspectRatio="none"/></g></svg>'
        )
        if frames <= 1:
            return body.replace("{cls}", "")
        self.n += 1
        name = f"a{self.n}"
        times = [(durations or [100])[i] if i < len(durations or []) else 100 for i in range(frames)]
        total = sum(times)
        stops, t = [], 0
        for i, d in enumerate(times):
            stops.append(f"{t / total * 100:.3f}%{{transform:translate({-i * w}px,0)}}")
            t += d
        self.css.append(f"@keyframes {name}{{{''.join(stops)}100%{{transform:translate({-(frames - 1) * w}px,0)}}}}")
        self.css.append(f".{name}{{animation:{name} {total}ms steps(1,end) infinite}}")
        return body.replace("{cls}", f' class="{name} an"')


def header(t):
    hub_dir = SRC / "src/assets/hub"
    hub = json.loads((hub_dir / "hub.json").read_text())
    slices = {s["name"]: s for s in hub["slices"]}
    S = 2
    W, H = hub["width"] * S, hub["height"] * S
    sp = Sprites(S)
    layers = {l["name"]: l for l in hub["layers"]}

    def layer(name):
        l = layers[name]
        img = Image.open(hub_dir / l["image"]).convert("RGBA")
        return sp.place(img, l["x"], l["y"], l["width"], l["height"], l["frames"], l.get("durations"))

    # The still layers go into one image; the moving ones are strips over it.
    still = Image.new("RGBA", (hub["width"], hub["height"]))
    for name in ("sky", "far", "skyway", "buildings", "rail", "street"):
        l = layers[name]
        still.alpha_composite(Image.open(hub_dir / l["image"]).convert("RGBA").crop((0, 0, l["width"], l["height"])),
                              (l["x"], l["y"]))
    body = [f'<image href="{png_uri(still)}" width="{W}" height="{H}" style="image-rendering:pixelated"/>',
            layer("reflections")]

    # The six shops, standing where the game puts them (bottom-centre of their slice).
    for place in SIGNS:
        meta = json.loads((SRC / f"src/assets/hub-objects/{place}.json").read_text())
        img = Image.open(SRC / f"src/assets/hub-objects/{place}.png").convert("RGBA")
        s = slices[f"building:{place}"]
        o = meta.get("origin") or {"x": meta["width"] // 2, "y": meta["height"]}
        idle = meta["tags"]["idle"]
        x = round(s["x"] + s["width"] / 2 - o["x"])
        y = round(s["y"] + s["height"] - o["y"])
        body.append(sp.place(img, x, y, meta["width"], meta["height"], idle["frames"], idle["durations"],
                             idle["row"], meta["columns"]))

    # Pixel-me, idling at the spawn by the jeepney he arrives on.
    meta = json.loads((SRC / "src/assets/sprites/russell.json").read_text())
    img = Image.open(SRC / "src/assets/sprites/russell.png").convert("RGBA")
    spawn = slices["spawn"]
    idle = meta["tags"]["idle"]
    fx, fy = spawn["x"] + spawn["width"] // 2, spawn["y"] + spawn["height"]
    body.append(sp.place(img, fx - meta["origin"]["x"], fy - meta["origin"]["y"], meta["width"], meta["height"],
                         idle["frames"], idle["durations"], idle["row"], meta["columns"]))
    for name in ("jeepney", "front", "rain"):
        body.append(layer(name))

    # The steel plate over the wet street: the wordmark, the name, and the lines it types.
    pad, big, small = 22, 64, 24
    mark_w = t.width(HANDLE, big)
    text_w = max([t.width(NAME, small)] + [t.width(line, small) for line in DIALOGUE])
    px, ph = 24, 92
    py = H - ph - 18
    pw = round(pad + mark_w + pad + 2 + pad + text_w + pad)
    divider = px + pad + mark_w + pad
    tx = divider + 2 + pad
    body += [
        f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="{PLATE}"/>',
        f'<rect x="{px + 1}" y="{py + 1}" width="{pw - 2}" height="{ph - 2}" fill="none" stroke="{PLATE_LINE}" stroke-width="2"/>',
        f'<rect x="{px}" y="{py}" width="{pw}" height="2" fill="{PLATE_EDGE}"/>',
        f'<rect x="{divider:.0f}" y="{py + 16}" width="2" height="{ph - 32}" fill="{PLATE_LINE}"/>',
        t.text(HANDLE, px + pad, py + ph / 2 + t.cap(big) / 2, big, WHITE),
        t.text(NAME, tx, py + 38, small, SODIUM),
    ]
    cycle = SECONDS_PER_LINE * len(DIALOGUE)
    line_pct = SECONDS_PER_LINE / cycle * 100
    for n, line in enumerate(DIALOGUE):
        start = n * SECONDS_PER_LINE

        def delay(i, start=start):
            return f'class="c" style="animation-delay:{start + 0.2 + i * SECONDS_PER_CHAR:.2f}s"'

        body.append(f'<g class="m m{n}" style="animation-delay:{start}s">'
                    + t.text(line, tx, py + 70, small, READING, char_attrs=delay) + "</g>")

    css = "".join(sp.css) + (
        f".m{{opacity:0;animation:m {cycle}s steps(1,end) infinite}}"
        f".c{{opacity:0;animation:m {cycle}s steps(1,end) infinite}}"
        f"@keyframes m{{0%{{opacity:1}}{line_pct - 0.4:.2f}%{{opacity:0}}100%{{opacity:0}}}}"
        "@media (prefers-reduced-motion:reduce){.an,.m,.c{animation:none}.m0,.m0 .c{opacity:1}}"
    )
    label = f"{NAME} ({HANDLE}): a pixel-art street in a made-up Manila at night, with six neon shop signs " \
            f"(Home, About me, Tools, Projects, Awards, Contact) and pixel-me standing by a jeepney. " + " ".join(DIALOGUE)
    write("assets/header.svg", svg(W, H, label, "".join(body), css, t.glyph_defs()))


# ---- Shop-sign headings -----------------------------------------------------------------------
def sign(t, place, word):
    """The shop's sign, as it heads each panel on the portfolio: icon at 4x and word, double neon border."""
    colour, dark = SIGNS[place]
    logo = Image.open(SRC / f"src/assets/sign-logos/{place}.png").convert("RGBA")
    lw, lh = logo.width * 4, logo.height * 4
    size, h, pad, gap = 32, 56, 20, 14
    w = round(6 + pad + lw + gap + t.width(word, size) + pad + 6)
    body = [
        f'<rect width="{w}" height="{h}" fill="{INK}"/>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="none" stroke="{colour}" stroke-width="2"/>',
        f'<rect x="3" y="3" width="{w - 6}" height="{h - 6}" fill="none" stroke="{dark}" stroke-width="2"/>',
        f'<image href="{png_uri(logo)}" x="{6 + pad}" y="{(h - lh) / 2}" width="{lw}" height="{lh}" style="image-rendering:pixelated"/>',
        t.text(word, 6 + pad + lw + gap, h / 2 + t.cap(size) / 2, size, colour),
    ]
    write(f"assets/sign-{place}.svg", svg(w, h, word.title(), "".join(body), defs=t.glyph_defs()))


# ---- Buttons: keys with a lip -----------------------------------------------------------------
def button(t, filename, label, icon, primary=False):
    size, h, lip, pad = 22, 44, 4, 16
    fill, ink, edge = (PRESS, INK, INK) if primary else (NIGHT, WHITE, RULE)
    w = round(pad + 20 + 10 + t.width(label, size) + pad)
    body = [
        f'<rect y="{lip}" width="{w}" height="{h}" fill="#000"/>',
        f'<rect width="{w}" height="{h}" fill="{fill}"/>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="none" stroke="{edge}" stroke-width="2"/>',
        f'<g transform="translate({pad} {(h - 20) / 2})" fill="{ink}" color="{ink}" shape-rendering="auto">{ICONS[icon]}</g>',
        t.text(label, pad + 30, h / 2 + t.cap(size) / 2, size, ink),
    ]
    write(f"assets/{filename}", svg(w, h + lip, label, "".join(body), defs=t.glyph_defs()))


# ---- A project's stack on a steel plate -------------------------------------------------------
def stack_plate(t, name, items):
    size, h, pad = 20, 36, 14
    text = "  /  ".join(items)
    w = round(pad + t.width(text, size) + pad)
    body = [
        f'<rect width="{w}" height="{h}" fill="{PLATE}"/>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="none" stroke="{PLATE_LINE}" stroke-width="2"/>',
        f'<rect width="{w}" height="2" fill="{PLATE_EDGE}"/>',
        t.text(text, pad, h / 2 + t.cap(size) / 2, size, SODIUM),
    ]
    write(f"assets/stack-{name}.svg", svg(w, h, "Built with " + ", ".join(items), "".join(body), defs=t.glyph_defs()))


# ---- A project's screenshot in an arcade cabinet's screen -------------------------------------
def cabinet_shot(name, path):
    """The screenshot on a CRT with stepped corners, in the arcade cabinet's violet bezel and bulbs."""
    shot = Image.open(path).convert("RGBA")
    target = 576
    if shot.width >= 1000 and shot.width % 2 == 0 and shot.height % 2 == 0:  # pixel art: halve it, crisp
        shot = shot.resize((shot.width // 2, shot.height // 2), Image.NEAREST)
    else:
        shot = shot.resize((target, round(shot.height * target / shot.width)), Image.LANCZOS)
    u = 2  # one art pixel
    side, top, bottom, screen = 6 * u, 13 * u, 7 * u, 5 * u
    w = shot.width + 2 * (side + screen)
    h = shot.height + top + bottom + 2 * screen
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    px = img.load()

    def rect(x, y, rw, rh, colour):
        c = tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
        for yy in range(max(0, y), min(h, y + rh)):
            for xx in range(max(0, x), min(w, x + rw)):
                px[xx, yy] = c

    # cabinet body: lit on top and left, dark on the right
    rect(0, 0, w, h, "#602c96")
    rect(0, 0, w, 2 * u, "#be6eff")
    rect(0, 0, 2 * u, h, "#be6eff")
    rect(w - 2 * u, 0, 2 * u, h, "#3c1e50")
    rect(0, h - 2 * u, w, 2 * u, "#3c1e50")
    # a row of square bulbs, the way the portfolio's cabinet wears them
    for x in range(4 * u, w - 6 * u, 8 * u):
        rect(x, 5 * u, 4 * u, 4 * u, "#ffe24d")
        rect(x + 4 * u, 5 * u, u, 4 * u, "#96781e")
    # the screen, its corners stepped in whole art pixels
    sx, sy, sw, sh = side, top, shot.width + 2 * screen, shot.height + 2 * screen
    rect(sx, sy, sw, sh, "#000000")
    for (cx, cy, dx, dy) in ((sx, sy, 1, 1), (sx + sw - 1, sy, -1, 1), (sx, sy + sh - 1, 1, -1), (sx + sw - 1, sy + sh - 1, -1, -1)):
        # two-step corner: a 2u x u and a u x 2u notch in the cabinet colour
        for yy in range(2 * u):
            for xx in range(2 * u):
                if (yy < u and xx < 2 * u) or (xx < u and yy < 2 * u):
                    px[cx + dx * xx, cy + dy * yy] = (0x60, 0x2c, 0x96, 255)
    img.alpha_composite(shot, (sx + screen, sy + screen))
    img.convert("RGB").save(OUT / f"assets/screen-{name}.png", optimize=True)
    print(f"wrote assets/screen-{name}.png ({w}x{h})")


# ---- Tools: the pegboard ----------------------------------------------------------------------
def pegboard(t):
    w, frame = 860, 8
    row_h, tag_h, tag_size = 64, 36, 20
    h = frame * 2 + 24 + row_h * len(TOOLS) - 8
    hole = (
        '<pattern id="holes" width="20" height="20" patternUnits="userSpaceOnUse">'
        '<rect width="20" height="20" fill="#ba8c70"/><rect x="8" y="8" width="4" height="4" fill="#5c4042"/>'
        '<rect x="8" y="12" width="4" height="2" fill="#dcbb85"/></pattern>'
    )
    body = [
        f'<rect width="{w}" height="{h}" fill="{PLATE_LINE}"/>',
        f'<rect width="{w}" height="4" fill="{PLATE_EDGE}"/>',
        f'<rect y="{h - 4}" width="{w}" height="4" fill="#262538"/>',
        f'<rect x="{frame}" y="{frame}" width="{w - 2 * frame}" height="{h - 2 * frame}" fill="url(#holes)"/>',
        f'<rect x="{frame + 1}" y="{frame + 1}" width="{w - 2 * frame - 2}" height="{h - 2 * frame - 2}" fill="none" stroke="#8c6256" stroke-width="2"/>',
    ]
    tape_w = 170
    label = []
    for r, (group, items) in enumerate(TOOLS):
        y = frame + 20 + r * row_h
        # the group's name on label-maker tape, with notched ends
        tw = round(t.width(group.upper(), 20) + 24)
        assert tw <= tape_w, f"{group} is too long for its tape"
        ty = y + (tag_h - 28) / 2
        body.append(f'<path d="M{frame + 16} {ty}h{tw}l-4 14 4 14h-{tw}l4-14z" fill="#1c1a23"/>')
        body.append(t.text(group.upper(), frame + 28, ty + 14 + t.cap(20) / 2, 20, WHITE))
        x = frame + 16 + tape_w + 12
        for name, icon in items:
            iw = 20
            cw = round(10 + iw + 8 + t.width(name, tag_size) + 12)
            # peg, then the cream tag with its ink edge and darker foot
            body.append(f'<rect x="{x + cw // 2 - 1}" y="{y - 8}" width="2" height="10" fill="{PLATE_LINE}"/>')
            body.append(f'<rect x="{x + cw // 2 - 3}" y="{y - 10}" width="6" height="4" fill="#5c4042"/>')
            body.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{tag_h}" fill="#ffeebe"/>')
            body.append(f'<rect x="{x + 2}" y="{y + tag_h - 6}" width="{cw - 4}" height="4" fill="#dcbb85"/>')
            body.append(f'<rect x="{x + 1}" y="{y + 1}" width="{cw - 2}" height="{tag_h - 2}" fill="none" stroke="#2c1c16" stroke-width="2"/>')
            if icon:
                body.append(f'<image href="{file_uri(SRC / f"public/icons/{icon}.svg", "image/svg+xml")}" '
                            f'x="{x + 10}" y="{y + (tag_h - 4 - iw) / 2}" width="{iw}" height="{iw}"/>')
            else:
                initials = "".join(p[0] for p in name.replace("Script", " Script").split())[:2].upper()
                body.append(t.text(initials, x + 10 + iw / 2, y + (tag_h - 4) / 2 + t.cap(16) / 2, 16, "#2c1c16", anchor="middle"))
            body.append(t.text(name, x + 10 + iw + 8, y + (tag_h - 4) / 2 + t.cap(tag_size) / 2, tag_size, "#2c1c16"))
            x += cw + 10
        label.append(f"{group}: " + ", ".join(n for n, _ in items))
    write("assets/tools.svg", svg(w, h, "Tools. " + ". ".join(label) + ".", "".join(body), defs=hole + t.glyph_defs()))


# ---- Awards: the display case -----------------------------------------------------------------
def display_case(t):
    w, cols = 860, 2
    border, inner_pad, gap = 12, 18, 12
    plaque_h = 62
    rows = (len(AWARDS) + cols - 1) // cols
    h = border * 2 + inner_pad * 2 + rows * plaque_h + (rows - 1) * gap
    body = [
        # gilt frame, lit top-left, dark bottom-right
        f'<rect width="{w}" height="{h}" fill="#b29460"/>',
        f'<path d="M0 0h{w}v4H4v{h - 4}H0z" fill="#dcb55a"/>',
        f'<path d="M{w} {h}H0v-4h{w - 4}V0h4z" fill="#96781e"/>',
        # navy velvet, its top-left in shadow under the frame
        f'<rect x="{border}" y="{border}" width="{w - 2 * border}" height="{h - 2 * border}" fill="#263f6c"/>',
        f'<path d="M{border} {border}h{w - 2 * border}v6H{border + 6}v{h - 2 * border - 6}h-6z" fill="{PLATE}"/>',
        f'<rect x="{border + 1}" y="{border + 1}" width="{w - 2 * border - 2}" height="{h - 2 * border - 2}" fill="none" stroke="#96781e" stroke-width="2"/>',
    ]
    pw = (w - 2 * border - 2 * inner_pad - (cols - 1) * gap) / cols
    for i, (title, detail) in enumerate(AWARDS):
        x = border + inner_pad + (i % cols) * (pw + gap)
        y = border + inner_pad + (i // cols) * (plaque_h + gap)
        body += [
            f'<rect x="{x}" y="{y}" width="{pw}" height="{plaque_h}" fill="#b29460"/>',
            f'<path d="M{x} {y}h{pw}v2H{x + 2}v{plaque_h - 2}h-2z" fill="#dcb55a"/>',
            f'<path d="M{x + pw} {y + plaque_h}H{x}v-2h{pw - 2}V{y}h2z" fill="#96781e"/>',
            # screws
            f'<rect x="{x + 8}" y="{y + plaque_h / 2 - 2}" width="4" height="4" fill="#96781e"/>',
            f'<rect x="{x + pw - 12}" y="{y + plaque_h / 2 - 2}" width="4" height="4" fill="#96781e"/>',
            t.text(title, x + 22, y + 28, 24, "#2c1c16"),
            t.text(detail, x + 22, y + 50, 18, "#46281c"),
        ]
    label = "Awards: " + "; ".join(f"{a}, {b}" for a, b in AWARDS) + "."
    write("assets/awards.svg", svg(w, h, label, "".join(body), defs=t.glyph_defs()))


# ---- The postmark at the foot -----------------------------------------------------------------
def postmark(t):
    colour = SIGNS["home"][0]
    text = "Sent from a made-up Manila"
    size, h, pad = 20, 34, 10
    w = round(pad + t.width(text, size) + pad)
    body = [
        f'<rect width="{w}" height="{h}" fill="{INK}"/>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="none" stroke="{colour}" stroke-width="2"/>',
        t.text(text, pad, h / 2 + t.cap(size) / 2, size, colour),
    ]
    write("assets/postmark.svg", svg(w, h, text, "".join(body), defs=t.glyph_defs()))


if __name__ == "__main__":
    if not FONT.exists():
        sys.exit(f"Can't find the portfolio at {SRC} (looked for {FONT}). Pass its path, and run npm install there.")
    header(Type())
    for place, word in [("school", "ABOUT ME"), ("arcade", "PROJECTS"), ("store", "TOOLS"),
                        ("trophy-shop", "AWARDS"), ("post-office", "CONTACT")]:
        sign(Type(), place, word)
    button(Type(), "btn-portfolio.svg", "Walk the street", "go", primary=True)
    button(Type(), "btn-email.svg", "Email", "email")
    button(Type(), "btn-linkedin.svg", "LinkedIn", "linkedin")
    button(Type(), "btn-facebook.svg", "Facebook", "facebook")
    button(Type(), "btn-play.svg", "Play it", "play", primary=True)
    button(Type(), "btn-source.svg", "Source", "source")
    for name, (shot, stack) in PROJECTS.items():
        stack_plate(Type(), name, stack)
        cabinet_shot(name, shot)
    pegboard(Type())
    display_case(Type())
    postmark(Type())
