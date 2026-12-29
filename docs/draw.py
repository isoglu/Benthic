"""Draws the pictures of the README: python3 docs/draw.py. Each one has a day and a night version.

Everything is plain SVG, so it stays sharp and small, and moves without a video. All movement shares one clock of 14 seconds,
which is why `python3 docs/draw.py 6.5 FOLDER` can write the pictures as they look after 6.5 seconds.
"""
import math
import random
import sys
from pathlib import Path

LOOP = 14
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
AT = float(sys.argv[1]) if len(sys.argv) > 1 else None


def n(value):
    return f"{value:.1f}".removesuffix(".0")


def tag(name, inside="", **attributes):
    text = "".join(f' {key.rstrip("_").replace("_", "-")}="{n(value) if isinstance(value, float) and abs(value) >= 2 else value}"' for key, value in attributes.items() if value is not None)
    return f"<{name}{text}>{inside}</{name}>" if inside else f"<{name}{text}/>"


def group(*parts, **attributes):
    return tag("g", "".join(parts), **attributes)


def put(x, y, *parts, turn=0, size=1, class_=None, style=None):
    """Parts at a place. The class sits on a group of its own, so that a movement starts from that place."""
    inside = "".join(parts)
    where = f"translate({n(x)} {n(y)})" + (f" rotate({n(turn)})" if turn else "") + (f" scale({size})" if size != 1 else "")
    return group(group(inside, class_=class_, style=style) if class_ else inside, transform=where)


def line(d, colour, width, **more):
    return tag("path", d=d, fill="none", stroke=colour, stroke_width=width, stroke_linecap=more.pop("cap", "round"), stroke_linejoin="round", **more)


def text(words, x, y, size, colour, weight=600, width=None, **more):
    return tag("text", words, x=n(x), y=n(y), font_size=size, font_weight=weight, fill=colour, textLength=n(width) if width else None, lengthAdjust="spacingAndGlyphs" if width else None, **more)


def fade(name, *stops, kind="linearGradient", **where):
    return tag(kind, "".join(tag("stop", offset=at, stop_color=colour, stop_opacity=o if o != 1 else None) for at, colour, o in stops), id=name, **where)


def act(name, frames, ease="linear", delay=""):
    """A movement on the shared clock. Frames: percent of the loop, or several with commas, to CSS."""
    start = f"calc(var(--t,0s) + {delay})" if delay else "var(--t,0s)"
    return f".{name}{{animation:{name} {LOOP}s {start} {ease} infinite}}@keyframes {name}{{" + "".join(",".join(f"{p}%" for p in str(at).split(",")) + f"{{{css}}}" for at, css in frames.items()) + "}\n"


def show(name, start, end, move="translateY(8px)", ease="linear"):
    """Appears at `start` percent and goes away at `end`."""
    return act(name, {f"0,{start}": f"opacity:0;transform:{move}", f"{start + 4},{end}": "opacity:1;transform:none", f"{end + 3},100": "opacity:0;transform:none"}, ease)


# The title: centre lines on a height of 98 for small letters.
LETTERS = {
    "B": (92, "M4-146V0H52C76 0 92-16 92-38C92-62 76-76 50-76H4M50-76C72-76 84-92 84-110C84-132 70-146 48-146H4"),
    "E": (82, "M82-146H4V0H82M4-76H72"),
    "T": (100, "M0-146H100M50-146V0"),
    "c": (84, "M84-76C76-90 62-98 46-98C20-98 0-78 0-49C0-20 20 0 46 0C62 0 76-8 84-22"),
    "d": (92, "M92-49C92-78 72-98 46-98C20-98 0-78 0-49C0-20 20 0 46 0C72 0 92-20 92-49M92-154V0"),
    "e": (90, "M3-51H90C90-80 70-98 46-98C20-98 0-78 0-49C0-18 20 0 48 0C66 0 80-8 88-23"),
    "h": (86, "M4-154V0M4-52C4-82 22-98 46-98C72-98 86-82 86-54V0"),
    "i": (8, "M4-98V0M4-137v.1"),
    "k": (74, "M4-154V0M68-98L6-40M28-60L74 0"),
    "n": (86, "M4-98V0M4-52C4-82 22-98 46-98C72-98 86-82 86-54V0"),
    "o": (92, "M46-98C72-98 92-78 92-49C92-20 72 0 46 0C20 0 0-20 0-49C0-78 20-98 46-98Z"),
    "r": (46, "M4-98V0M4-56C6-84 22-98 46-97"),
    "t": (54, "M24-138V-32C24-8 36 0 54-1M0-98H52"),
    "u": (86, "M4-98V-44C4-16 20 0 43 0C68 0 82-18 82-46M82-98V0"),
    "w": (124, "M0-98L30 0L62-92L94 0L124-98"),
}
WRITE = ".pen path{stroke-dasharray:1.02 1.02;" + ("" if AT is not None else "animation:write .55s calc(.25s + var(--n)*.2s) ease-in-out backwards") + "}@keyframes write{from{stroke-dashoffset:1.03;opacity:0}5%{opacity:1}to{stroke-dashoffset:0}}\n"


def title(word, x, y, scale, layers, gap=38, pen=36):
    """The word in layers of (dx, dy, width, colour, more). It appears as if somebody wrote it."""
    at, plain, pens = 0, "", ""
    for i, letter in enumerate(word):
        width, path = LETTERS[letter]
        plain += f'<path d="{path}" transform="translate({at} 0)"/>'
        pens += f'<path d="{path}" pathLength="1" transform="translate({at} 0)" style="--n:{i}"/>'
        at += width + gap
    ink = "".join(tag("use", href="#word", transform=f"translate({dx} {dy})", stroke=colour, stroke_width=width, **more) for dx, dy, width, colour, more in layers)
    mask = tag("mask", group(pens, class_="pen", stroke="#fff", stroke_width=pen, fill="none", stroke_linecap="round", stroke_linejoin="round"), id="pen", maskUnits="userSpaceOnUse", x=-90, y=-250, width=at + 150, height=350)
    return tag("defs", group(plain, id="word") + mask) + group(group(ink, mask="url(#pen)"), transform=f"translate({x} {y}) scale({scale})", fill="none", stroke_linecap="round", stroke_linejoin="round")


def stamp(words, width, colour="#d9482b", ink="#fff"):
    return tag("rect", x=n(-width / 2 - 22), y=-20, width=width + 44, height=40, rx=20, fill=colour) + text(words, -width / 2, 7, 20, ink, 700, width)


def note(words, c, dot=None, size=17):
    """A small card with a line of text, from its left end."""
    long, edge = len(words) * size * .6, 33 if dot else 17
    out = tag("rect", x=2.5, y=4, width=n(long + edge + 15), height=36, rx=18, fill=c["shadow"], opacity=round(c["shade"] * .7, 2)) + tag("rect", width=n(long + edge + 15), height=36, rx=18, fill=c["card"])
    return group(out, tag("circle", cx=19, cy=18, r=5.5, fill=dot) if dot else "", text(words, edge, 24, size, c["cardink"], 600, long), font_family=MONO)


def cursor(size=1.0):
    d = "M0 0V25L6.4 19.2L10.8 29L15.4 27L11.1 17.4H19.4Z"
    return group(tag("path", d=d, fill="#000", opacity=.28, transform="translate(2.5 3.5)"), tag("path", d=d, fill="#111", stroke="#fff", stroke_width=2, stroke_linejoin="round"), transform=f"scale({size})")


STILL = "@media (prefers-reduced-motion:reduce){*{animation-play-state:paused!important;animation-delay:-9s!important}}"


def svg(width, height, about, moves, defs, *parts):
    clock = f"svg{{--t:-{AT}s}} *{{animation-play-state:paused!important}}" if AT is not None else STILL
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" font-family="{SANS}"><title>{about}</title><style>{moves}{clock}</style><defs>{defs}'
            f'<clipPath id="frame"><rect width="{width}" height="{height}" rx="22"/></clipPath></defs>' + group(*parts, clip_path="url(#frame)") + "</svg>\n")


def main(pictures, day, night, start):
    """`start`: scenes that begin with an empty stage, and the second at which something is already going on."""
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).parent
    for draw in pictures:
        for end, colours in {"": day, "-night": night}.items():
            begin = f"<style>svg{{--t:-{start.get(draw.__name__, 0) if AT is None else 0}s}}"
            (out / f"{draw.__name__}{end}.svg").write_text(draw(colours).replace("<style>", begin, 1))


DAY = dict(water=("#8be6ef", "#36b3da", "#1274b4", "#0a4480", "#062a57"), ray="#eaffff", rays=.30, hill=("#0d4f8b", "#0a3c70", "#072b55"), sand="#c8a878", sand2="#7f6a5c", sandline="#e9cf9f", ink="#ffffff", glow="#7ff0ff", title="#ffffff", title2="#bdf3fb", ring="#ffffff", rings=.085,
           card="#ffffff", cardink="#0d2a45", cardsoft="#6c8299", shadow="#02152c", shade=.34, body="#4b3a63", body2="#2c2140", weed=("#1f9c86", "#2f7f5f", "#157a7a"), coral=("#ff8a6b", "#f4628a", "#ffc45e", "#a986f0"), plankton=.35, night=0)
NIGHT = dict(water=("#1d5480", "#113a63", "#0a2447", "#061630", "#030a1a"), ray="#bfe6ff", rays=.11, hill=("#0a2547", "#071b37", "#051228"), sand="#3a4a63", sand2="#1a2539", sandline="#6d84a5", ink="#eaf8ff", glow="#6ff3ff", title="#eafdff", title2="#6ff3ff", ring="#6ff3ff", rings=.055,
             card="#0c1c33", cardink="#e8f5ff", cardsoft="#8ba5c2", shadow="#000511", shade=.55, body="#3d3157", body2="#1f1834", weed=("#1b6f68", "#1f584d", "#14555f"), coral=("#d96a52", "#c94a78", "#d9a04a", "#8a6be0"), plankton=.95, night=1)
GREEN, AMBER, RED, BLUE, YELLOW = "#1f9d63", "#c9851b", "#dc4a37", "#0f6cd8", "#ffc83d"


def swell(seed, y, swing, width, step=40, long=180):
    rnd = random.Random(seed)
    a, b, p, q = rnd.uniform(0, 6), rnd.uniform(0, 6), rnd.uniform(.8, 1.2), rnd.uniform(.8, 1.2)
    points = [(x, y + swing * (math.sin(x / long * p + a) + .45 * math.sin(x / long * 2.3 * q + b))) for x in range(-120, width + 161, step)]
    out = f"M{n(points[0][0])} {n(points[0][1])}"
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        out += f"C{n((x0 + x1) / 2)} {n(y0)} {n((x0 + x1) / 2)} {n(y1)} {n(x1)} {n(y1)}"
    return out


def weed(c, x, y, high, colour, i):
    d = f"M0 0C{high * .18:.0f} {-high * .3:.0f} {-high * .2:.0f} {-high * .6:.0f} {high * .06:.0f} {-high:.0f}"
    leaves = "".join(f"M{(-1) ** k * 2} {-high * (.16 + k * .13):.0f}q{(-1) ** k * high * .15:.0f} {-high * .05:.0f} {(-1) ** k * high * .19:.0f} {-high * .15:.0f}" for k in range(6))
    return put(x, y, line(d, colour, n(high * .055)) + line(leaves, colour, n(high * .075)), class_="sway", style=f"--n:{i}")


def coral(x, y, size, colour, kind):
    if kind == 0:  # a branching one
        return put(x, y, line("M0 0V-40M0-18C-18-24-24-40-24-60M0-30C16-36 22-50 24-70M-22-44C-34-48-38-60-38-70M22-52C34-56 36-68 40-82M0-40C-6-56 2-70-4-92", colour, 11) + line("M-2-8V-40M-24-50V-58M22-60V-68", "#fff", 3, opacity=.3), size=size)
    if kind == 1:  # tubes
        return put(x, y, "".join(tag("path", d=f"M{a} 0C{a + 2} {-h * .5:.0f} {a - 3} {-h * .7:.0f} {a} {-h}H{a + 17}C{a + 20} {-h * .6:.0f} {a + 14} {-h * .4:.0f} {a + 16} 0Z", fill=colour) + tag("ellipse", cx=a + 8.5, cy=-h, rx=8.5, ry=4, fill="#1b0f2a", opacity=.55) + line(f"M{a + 4} {-h + 8}V-8", "#fff", 2.6, opacity=.28) for a, h in ((-30, 46), (12, 58), (-9, 78))), size=size)
    return put(x, y, tag("path", d="M-44 2C-50-34-24-56 0-56S50-34 44 2Z", fill=colour) + line("M-30-6C-34-26-18-40-8-42M-10-4C-14-22 0-34 6-40M14-4C8-22 22-30 26-36M32-6C30-18 34-24 34-26", "#fff", 3, opacity=.32), size=size)


def star(x, y, size, colour):
    d = "".join(f"{'L' if k else 'M'}{n((26 if k % 2 == 0 else 11) * math.sin(k * math.pi / 5))} {n(-(26 if k % 2 == 0 else 11) * math.cos(k * math.pi / 5))}" for k in range(10)) + "Z"
    return put(x, y, tag("path", d=d, fill=colour, stroke=colour, stroke_width=9, stroke_linejoin="round") + "".join(tag("circle", cx=n(11 * math.sin(k * 1.2566)), cy=n(-11 * math.cos(k * 1.2566)), r=2.2, fill="#fff", opacity=.55) for k in range(5)), size=size, turn=18)


def ocean(c, width, height, floor, seed, *parts, moves="", about="", surface=True, ground=None, top=""):
    """Water from the surface to the ground, with rays of light, bubbles and plankton."""
    rnd, w = random.Random(seed), c["water"]
    defs = fade("water", *((at, colour, 1) for at, colour in zip((0, .22, .52, .8, 1), w)), x1=0, y1=0, x2=0, y2=1) + fade("ray", (0, c["ray"], c["rays"]), (1, c["ray"], 0), x1=0, y1=0, x2=0, y2=1) + fade("sand", (0, c["sand"], 1), (1, c["sand2"], 1), x1=0, y1=0, x2=0, y2=1)
    defs += fade("beam", (0, "#fffbe0", .85), (.5, "#fff6c4", .36), (1, "#fff6c4", 0), x1=0, y1=0, x2=1, y2=0) + fade("lamp", (0, "#f4ffd8", .95), (.25, "#d9ff9e", .5), (1, "#b8ff7a", 0), kind="radialGradient") + fade("soft", (0, c["glow"], .8), (1, c["glow"], 0), kind="radialGradient")
    css = act("sway", {"0,50,100": "transform:skewX(-5deg)", "25,75": "transform:skewX(6deg)"}, "ease-in-out", "var(--n)*-1.3s") + act("ray", {"0,100": "opacity:.55;transform:none", "35": "opacity:1;transform:translateX(16px)", "70": "opacity:.4;transform:translateX(-12px)"}, "ease-in-out", "var(--n)*-2.3s")
    css += act("up", {"0": f"transform:translate(0,30px);opacity:0", "6": "opacity:.8", "50": f"transform:translate(16px,{-height * .45:.0f}px)", "92": "opacity:.7", "100": f"transform:translate(-6px,{-height * .93:.0f}px);opacity:0"}, "linear", "var(--n)*-1.37s") + act("lap", {"0,100": "transform:none", "50": "transform:translateX(-46px)"}, "ease-in-out") + act("drift", {"0,100": "transform:none", "50": "transform:translate(18px,-14px)"}, "ease-in-out")
    out = tag("rect", width=width, height=height, fill="url(#water)")
    out += "".join(tag("path", d=f"M{x} -10H{x + a}L{x + a * 2.1 - 150:.0f} {height * .8:.0f}H{x - 240}Z", fill="url(#ray)", class_="ray", style=f"--n:{i}") for i, (x, a) in enumerate((width * p, width * q) for p, q in ((.16, .05), (.33, .10), (.55, .05), (.72, .12), (.95, .06))) for x, a in [(int(x), int(a))])
    dots = "".join(f"M{rnd.randrange(width)} {rnd.randrange(int(height * .3), height)}h.1" for _ in range(width * height // 9000))
    out += group(line(dots, c["glow"], 2.6, opacity=c["plankton"]), class_="drift")
    if surface:
        for k, (o, y) in enumerate(((.38, 15), (.7, 7))):
            out += tag("path", d=swell(seed + k, y, 4, width + 120, 40, 60) + f"V-20H-120Z", fill="#eafcff" if not c["night"] else "#3b7fae", opacity=o, class_="lap" if k else None)
    out += tag("path", d=swell(seed + 5, floor - height * .10, height * .035, width) + f"V{height + 20}H-120Z", fill=c["hill"][0], opacity=.75) + tag("path", d=swell(seed + 6, floor - height * .035, height * .03, width, 40, 120) + f"V{height + 20}H-120Z", fill=c["hill"][1], opacity=.9)
    bubbles = "".join(put(rnd.randrange(20, width - 20), height - 10, tag("circle", r=r, fill="#fff", opacity=.12) + tag("circle", r=r, fill="none", stroke="#fff", stroke_width=1.6, opacity=.7) + line(f"M{-r * .5:.1f}{-r * .3:.1f}A{r * .6:.1f} {r * .6:.1f} 0 0 1 {-r * .1:.1f}{-r * .6:.1f}", "#fff", 1.6), class_="up", style=f"--n:{i}") for i, r in enumerate(rnd.choice((3.5, 5, 7, 9)) for _ in range(width // 110)))
    bed = tag("path", d=swell(seed + 7, floor, height * .014, width, 40, 150) + f"V{height + 20}H-120Z", fill="url(#sand)") + line(swell(seed + 7, floor, height * .014, width, 40, 150), c["sandline"], 3, opacity=.6)
    bed += line("".join(f"M{rnd.randrange(width)} {rnd.randrange(int(floor) + 14, height)}h{rnd.choice((.1, .1, 9, 22))}" for _ in range(width // 13)), c["sandline"], 2.6, opacity=.5)
    return svg(width, height, about, css + moves, defs, out, *(ground or ()), bed, *parts, bubbles, top)


def sheet(c, author, title_, w=168, link=False, h=104):
    """A paper, floating."""
    ink, soft = "#10304f", "#7b90a6"
    out = tag("rect", x=n(-w / 2 + 5), y=n(-h / 2 + 8), width=w, height=h, rx=7, fill=c["shadow"], opacity=c["shade"]) + tag("path", d=f"M{n(-w / 2)} {n(-h / 2 + 7)}q0-7 7-7H{n(w / 2 - 20)}l20 20V{n(h / 2 - 7)}q0 7-7 7H{n(-w / 2 + 7)}q-7 0-7-7Z", fill="#fdfefe") + tag("path", d=f"M{n(w / 2 - 20)} {n(-h / 2)}v14q0 6 6 6h14Z", fill="#c9d9e6")
    out += text(author, -w / 2 + 13, -h / 2 + 25, 14.5, soft, 600, min(len(author) * 7.6, w - 46)) + "".join(text(row, -w / 2 + 13, -h / 2 + 46 + 19 * i, 16.5, ink, 750, min(len(row) * 8.6, w - 26)) for i, row in enumerate(title_))
    return out + line(f"M{n(-w / 2 + 14)} {n(h / 2 - 14)}H{n(w / 2 - 50)}", "#cddae6", 5)


def verdict(sign, words, width, colour):
    signs = {"ok": "M-6 0L-1.5 5L7-6", "no": "M-5-5L5 5M5-5L-5 5", "fix": "M0-7V2M0 7v.1", "stop": "M-6 0H6"}
    return tag("rect", x=n(-width / 2 - 26), y=-19, width=width + 46, height=38, rx=19, fill=colour, stroke="#fff", stroke_width=2.4) + put(-width / 2 - 6, 0, line(signs[sign], "#fff", 3.4)) + text(words, -width / 2 + 9, 6, 18, "#fff", 750, width)


def submarine(c, beam=True):
    glass = "#bff1fb" if not c["night"] else "#9be4f5"
    out = tag("path", d="M84-10L470-108V128L84 22Z", fill="url(#beam)", class_="beam") if beam else ""
    out += put(-92, 4, group(tag("path", d="M0-3C-10-34 10-34 0-3ZM0 3C-10 34 10 34 0 3Z", fill="#d9e2ea") + tag("circle", r=6, fill="#8795a3"), class_="screw"))
    out += tag("path", d="M-92-16L-62-30V38L-92 24Z", fill="#e09a1d") + tag("path", d="M-34-42L-26-70H22L32-42Z", fill="#f2b32c") + line("M6-70V-92H24", "#d9e2ea", 7) + tag("rect", x=20, y=-97, width=12, height=11, rx=3, fill="#8795a3")
    out += tag("rect", x=-80, y=-44, width=166, height=92, rx=46, fill=YELLOW) + tag("path", d="M-80 8C-66 40-50 48-34 48H40C62 48 80 34 86 8C60 24-50 26-80 8Z", fill="#e09a1d") + line("M-52-32C-40-38-20-38 20-38", "#fff", 5, opacity=.6)
    out += tag("circle", cx=40, cy=-2, r=31, fill="#8795a3") + tag("circle", cx=40, cy=-2, r=25, fill=glass) + tag("path", d="M22-14A25 25 0 0 1 44-26", fill="none", stroke="#fff", stroke_width=5, stroke_linecap="round", opacity=.8)
    out += "".join(tag("circle", cx=x, cy=-2, r=11, fill="#8795a3") + tag("circle", cx=x, cy=-2, r=7.6, fill=glass) for x in (-20, -50)) + tag("rect", x=78, y=-12, width=16, height=26, rx=6, fill="#6b7a89") + tag("rect", x=90, y=-9, width=6, height=20, rx=3, fill="#fffbe0") + line("M-50 60H46M-34 48V60M30 48V60", "#6b7a89", 6)
    # the pilot, a small octopus
    return out + group(tag("path", d="M27 15C25-2 28-14 40-14S55-2 53 15C50 11 47 11 46 16C43 11 38 11 36 16C34 11 30 11 27 15Z", fill="#f4628a") + tag("circle", cx=36, cy=-2, r=3.4, fill="#fff") + tag("circle", cx=46, cy=-2, r=3.4, fill="#fff") + tag("circle", cx=37.4, cy=-1.6, r=1.7, fill="#1b0f2a") + tag("circle", cx=47.4, cy=-1.6, r=1.7, fill="#1b0f2a"))


def angler(c, bait):
    """It holds out what everybody hopes to find."""
    a, b = c["body"], c["body2"]
    teeth = lambda points, up: "".join(tag("path", d=f"M{x - w} {y}L{x + lean} {y + (-h if up else h)}L{x + w} {y + slope}Z", fill="#f6f1dc") for x, y, w, h, lean, slope in points)
    body = tag("path", d="M150-22C186-60 214-66 232-58C214-30 214 24 234 56C212 62 184 50 150 20Z", fill=b) + line("M168-10L216-44M170 0H214M168 10L216 42", a, 4, opacity=.8)
    body += tag("path", d="M10-104C30-140 56-146 72-140C70-128 84-122 98-120C98-108 110-100 122-92C112-80 40-84 10-104Z", fill=b) + tag("path", d="M-122-4C-124-74-44-122 46-110C128-98 166-44 168 0C168 44 118 104 28 106C-54 108-118 84-134 40C-138 24-130 6-122-4Z", fill=a)
    body += tag("path", d="M-134 40C-118 84-54 108 28 106C118 104 168 44 168 0C150 46 90 74 26 76C-40 78-104 66-134 40Z", fill=b, opacity=.7) + "".join(tag("circle", cx=x, cy=y, r=r, fill=b, opacity=.55) for x, y, r in ((60, -70, 9), (92, -46, 6), (40, -44, 5), (118, -22, 8), (76, -16, 5), (106, 14, 6)))
    body += tag("path", d="M-126-6C-88 14-40 22 16 8C10 52-28 82-78 78C-108 76-130 60-136 38C-140 22-134 4-126-6Z", fill="#170a20") + tag("path", d="M-104 62C-80 44-40 40-8 52C-26 72-52 80-78 78C-90 77-98 70-104 62Z", fill="#8a3450")
    body += teeth(((-116, 0, 5, 30, 2, 3), (-96, 7, 6, 24, 0, 2), (-74, 12, 6, 34, -2, 1), (-50, 15, 6, 22, 0, 0), (-28, 15, 5, 28, -1, -1), (-6, 12, 5, 17, 0, -2)), False) + teeth(((-126, 50, 5, 26, 2, 6), (-106, 66, 6, 30, 1, 5), (-82, 75, 6, 24, 2, 2), (-56, 75, 6, 30, 2, -2), (-32, 68, 5, 22, 2, -5)), True)
    body += tag("circle", cx=-46, cy=-46, r=22, fill=b) + tag("circle", cx=-46, cy=-46, r=18, fill="#f4f7e2") + group(tag("circle", cx=-52, cy=-44, r=8.5, fill="#170a20") + tag("circle", cx=-55, cy=-47, r=2.8, fill="#fff"), class_="pupil") + tag("path", d="M-70-54C-60-76-34-76-22-56C-36-62-56-62-70-54Z", fill=b, class_="lid")
    body += group(tag("path", d="M44 22C70 14 92 26 104 48C88 46 84 54 78 62C68 52 54 58 46 60C54 46 50 34 44 22Z", fill=b) + line("M54 30L94 46M54 36L78 54", a, 3, opacity=.8), class_="sway", style="--n:2")
    rod = line("M-8-104C-20-190-150-214-196-140", c["body"], 8) + line("M-8-104C-20-190-150-214-196-140", "#8b78ad", 2.4, opacity=.7)
    lure = put(-198, -128, tag("circle", r=150, fill="url(#lamp)", class_="pulse") + line("M0 6V34", "#cfe7a0", 2.4) + put(0, 82, bait) + tag("circle", r=13, fill="#efffc4") + tag("circle", r=7, fill="#fff"))
    return group(group(rod, body), class_="seen") + lure


def jelly(c, colour):
    arms = "".join(f"M{x} 4C{x + 9} 22 {x - 9} 40 {x + 4} {h}" for x, h in ((-22, 62), (-11, 84), (0, 72), (11, 90), (22, 58)))
    return group(line(arms, colour, 3.4, opacity=.6), class_="sway", style="--n:1") + group(tag("path", d="M-34 6C-38-30-18-46 0-46S38-30 34 6C26 0 20 12 12 6C6 0-4 12-12 6C-18 0-28 12-34 6Z", fill=colour, opacity=.82) + tag("path", d="M-24-8C-24-28-12-38-2-39", fill="none", stroke="#fff", stroke_width=4, stroke_linecap="round", opacity=.6), class_="swim")


def fish(colour, size=1.0, mark=""):
    return group(tag("path", d="M16 0C8-13-10-14-20-1L-34-12C-31-4-31 4-34 12L-20 1C-10 14 8 13 16 0Z", fill=colour) + tag("circle", cx=5, cy=-3, r=2.6, fill="#fff") + tag("circle", cx=5.8, cy=-3, r=1.4, fill="#10243a") + mark, transform=f"scale({size})")


def hero(c):
    moves = WRITE + act("sub", {"0": "transform:translate(-150px,8px);animation-timing-function:cubic-bezier(.4,0,.3,1)", "8,23": "transform:none;animation-timing-function:cubic-bezier(.5,0,.3,1)", "38,72": "transform:translate(312px,-18px);animation-timing-function:cubic-bezier(.5,0,.3,1)", "90": "transform:translate(-150px,8px)", "100": "transform:translate(-150px,8px)"})
    moves += act("bob", {"0,25,50,75,100": "transform:none", "12.5,37.5,62.5,87.5": "transform:translateY(-9px) rotate(-1deg)"}, "ease-in-out") + act("beam", {"0,74": "opacity:1", "78,94": "opacity:.0", "100": "opacity:1"}) + ".screw{animation:screw .5s infinite linear}@keyframes screw{50%{transform:scaleY(-1)}}"
    moves += act("real", {"0,17": "opacity:1;transform:none;animation-timing-function:cubic-bezier(.5,0,.8,.5)", "23": "opacity:1;transform:translate(-206px,16px) scale(.12)", "23.2,92": "opacity:0;transform:translate(-206px,16px) scale(.12)", "92.1": "opacity:0;transform:none", "98,100": "opacity:1;transform:none"}) + show("yes", 8, 17, "scale(.6)", "cubic-bezier(.2,1.6,.4,1)")
    moves += act("seen", {"0,31": "opacity:.10", "38,74": "opacity:1", "84,100": "opacity:.10"}) + show("fake", 42, 72, "scale(.6)", "cubic-bezier(.2,1.6,.4,1)") + act("pulse", {"0,20,40,60,80,100": "opacity:.75;transform:scale(.94)", "10,30,50,70,90": "opacity:1;transform:scale(1.06)"}, "ease-in-out")
    moves += act("shy", {"0,50": "transform:none", "56,72": "transform:translate(16px,10px) rotate(1.6deg)", "84,100": "transform:none"}, "ease-in-out") + act("pupil", {"0,38": "transform:none", "44,49": "transform:translate(-3px,3px)", "54,72": "transform:translate(12px,-5px)", "82,100": "transform:none"}, "ease-in-out") + act("lid", {"0,50": "transform:none", "55,72": "transform:translateY(9px)", "80,100": "transform:none"}, "ease-in-out")
    moves += act("swim", {"0,20,40,60,80,100": "transform:none", "10,30,50,70,90": "transform:scale(.88,1.1)"}, "ease-in-out") + act("rise", {"0,100": "transform:none", "50": "transform:translate(-22px,-34px)"}, "ease-in-out") + act("school", {"0": "transform:translateX(0)", "100": "transform:translateX(-1500px)"})
    w = c["coral"]
    ground = [weed(c, 40, 640, 150, c["weed"][0], 0), weed(c, 84, 650, 104, c["weed"][1], 1), weed(c, 1238, 640, 170, c["weed"][2], 2), weed(c, 1200, 650, 112, c["weed"][0], 3), coral(600, 652, .9, w[3], 1), coral(1140, 640, .8, w[1], 0)]
    front = [coral(148, 676, 1.0, w[0], 0), coral(214, 690, .82, w[2], 2), coral(420, 694, .62, w[1], 1), star(330, 690, .7, w[2]), coral(748, 704, .8, w[0], 2), star(880, 688, .62, w[1]), weed(c, 690, 716, 70, c["weed"][0], 4), coral(1080, 708, .7, w[2], 1), coral(1228, 706, 1.0, w[0], 0)]
    rings = [(0, 0, k, c["ring"], dict(opacity=c["rings"])) for k in (150, 122, 96, 72, 50)]
    letters = rings + [(4, 6, 22, c["shadow"], dict(opacity=.35)), (0, 0, 22, c["title2"], {}), (0, -1.5, 17, c["title"], {})] + ([(0, 0, 34, c["glow"], dict(opacity=.16))] if c["night"] else [])
    school = "".join(put(x, y, fish(colour, s)) for x, y, colour, s in ((0, 0, w[2], .9), (46, -20, w[2], .8), (54, 18, w[2], .75), (98, -4, w[2], .85), (140, 16, w[2], .7), (128, -30, w[2], .7)))
    parts = [put(1130, 176, group(jelly(c, w[3]), class_="rise")), put(1010, 118, group(jelly(c, w[1]), class_="rise"), size=.6), put(1390, 88, group(group(school, transform="scale(-1 1)"), class_="school")),
             title("Benthic", 88, 258, 1.0, letters, 38, 154), *(text(words, 86, y, 36, c["ink"], 650, letter_spacing=-.4) for words, y in (("Checks every reference,", 336), ("before you cite it.", 380))),
             *front, put(238, 540, group(group(submarine(c), class_="bob"), class_="sub")), put(1052, 512, group(angler(c, sheet(c, "Angler, A. (2024)", ["Exactly the source", "you needed"], 176)), class_="shy")),
             put(498, 528, group(sheet(c, "Watson & Crick (1953)".replace("&", "&amp;"), ["Molecular structure", "of nucleic acids"], 184), class_="real")), put(498, 604, verdict("ok", "Verified", 70, GREEN), class_="yes"),
             put(806, 572, verdict("no", "Not found, probably invented", 246, RED), class_="fake")]
    return ocean(c, 1280, 720, 652, 7, *parts, moves=moves, ground=ground, about="A yellow submarine dives. Its light falls on a real paper: verified, and it comes on board. Further on something glows in the dark: a paper that looks just right. The light shows what holds it out, an anglerfish with long teeth. Not found, probably invented.")


def scene(c, about, moves, *parts, seed=3, floor=292, **more):
    return ocean(c, 620, 340, floor, seed, *parts, moves=moves, about=about, **more)


def verdicts(c):
    """Four references, four answers."""
    rows = [("Watson & Crick, 1953", "ok", "Verified", 70, GREEN), ("Shannon, 1948", "fix", "DOI corrected", 118, AMBER), ("Angler, 2024", "no", "Not found", 80, RED), ("Wakefield et al., 1998", "stop", "Retracted", 78, "#7a3fb8")]
    moves, parts = act("scan", {"0,4": "opacity:0;transform:translateY(-34px)", "7": "opacity:1;transform:translateY(-34px)", "55": "opacity:1;transform:translateY(222px)", "59,100": "opacity:0;transform:translateY(222px)"}), ""
    for i, (who, sign, words, w, colour) in enumerate(rows):
        y, at = 58 + 62 * i, 15 + 11.5 * i
        moves += show(f"v{i}", at, 92, "scale(.5)", "cubic-bezier(.2,1.6,.4,1)")
        strip = tag("rect", x=5, y=8, width=300, height=48, rx=9, fill=c["shadow"], opacity=c["shade"]) + tag("rect", width=300, height=48, rx=9, fill="#fdfefe") + text(who.replace("&", "&amp;"), 18, 30.5, 19, "#10304f", 700, len(who) * 9.6) + tag("circle", cx=278, cy=24, r=5, fill="#c3d2df")
        parts += put(44, y - 24, group(strip, class_="drift", style=f"animation-delay:calc(var(--t,0s) - {i * .25:.2f}s)")) + put(462, y, verdict(sign, words, w, colour), class_=f"v{i}")
    beam = put(0, 34, tag("rect", x=24, y=-24, width=572, height=48, rx=12, fill="#fff6c4", opacity=.34) + line("M28 0H592", "#fffbe0", 3, opacity=.9), class_="scan")
    return scene(c, "A light passes over four references, one after another. Verified, DOI corrected, not found, retracted.", moves, parts, beam, star(590, 322, .5, c["coral"][2]), seed=12, floor=306)


def dive(c):
    """Each source goes only as deep as it has to."""
    stops = [(88, 104, "your library", 6, None), (226, 168, "arXiv", 14, None), (366, 208, "Unpaywall", 22, None), (520, 246, "library proxy link", 30, None)]
    moves, parts = "", ""
    for i, (x, y, words, at, _) in enumerate(stops):
        ease = "animation-timing-function:cubic-bezier(.4,0,.2,1)"
        moves += act(f"d{i}", {f"0,{at}": f"transform:translateY({-y - 40}px);{ease}", f"{at + 6 + y / 24:.0f},88": f"transform:none;{ease}", "96,100": f"transform:translateY({-y - 40}px)"}) + show(f"t{i}", at + 7 + y // 24, 86)
        w = len(words) * 8.6
        drop = line(f"M0 {-y - 60}V0", "#fff", 2.2, stroke_dasharray="2 7", opacity=.75) + tag("circle", r=30, fill="url(#soft)") + tag("path", d="M-15-20H8L15-13V20H-15Z", fill="#fdfefe") + line("M-8-8H6M-8 0H8M-8 8H4", "#8ba0b5", 2.6)
        parts += put(x, y, drop, class_=f"d{i}") + put(min(x, 512), y + 44, tag("rect", x=n(-w / 2 - 14), y=-15, width=n(w + 28), height=30, rx=15, fill=c["card"]) + text(words, -w / 2, 5.5, 16, c["cardink"], 700, w), class_=f"t{i}")
    return scene(c, "Four papers sink on lines from the surface. One stops at your library, one at arXiv, one at Unpaywall, and the last goes all the way to the library's proxy link.", moves, parts, seed=31, floor=318)


def thesis(c):
    """A whole thesis is a big animal."""
    w = c["coral"]
    skin, belly = ("#4c86b8", "#e6f1f8") if not c["night"] else ("#3b6690", "#b9cfe0")
    whale = tag("path", d="M-168-6C-206-34-236-34-250-52C-226-58-204-52-190-36C-188-58-172-72-150-78C-152-54-158-36-140-24C-96-66 0-92 92-74C156-60 182-20 178 14C174 58 104 84 30 80C-54 76-122 40-168-6Z", fill=skin) + tag("path", d="M178 14C174 58 104 84 30 80C-20 78-64 64-100 42C-30 46 40 40 96 24C126 16 156 12 178 14Z", fill=belly) + line("M-50 56C0 62 70 54 130 32M-20 68C30 72 84 64 134 48", "#9dbbd0", 3, opacity=.8)
    whale += tag("circle", cx=126, cy=-4, r=6.5, fill="#10243a") + tag("circle", cx=128, cy=-6, r=2, fill="#fff") + line("M112-20q12-8 24-2", "#10243a", 3, opacity=.6) + group(tag("path", d="M20 34C40 58 34 92 8 108C2 84-10 62-12 44Z", fill=skin) + line("M10 48C20 64 20 82 12 96", "#fff", 3, opacity=.25), class_="fin")
    whale += put(6, -26, tag("rect", x=-76, y=-19, width=152, height=38, rx=19, fill="#fff", opacity=.95) + text("thesis.pdf", -58, 7, 20, "#10304f", 750, 116))
    moves = act("whale", {"0": "transform:translateX(-560px)", "26": "transform:translate(0,0);animation-timing-function:ease-in-out", "52": "transform:translate(14px,-8px);animation-timing-function:ease-in-out", "78": "transform:translate(0,0);animation-timing-function:ease-in", "100": "transform:translateX(640px)"}, "cubic-bezier(.2,.6,.3,1)") + act("fin", {"0,40,80,100": "transform:none", "20,60": "transform:rotate(-12deg)"}, "ease-in-out")
    marks, small = [("ok", GREEN), ("ok", GREEN), ("no", RED), ("ok", GREEN), ("fix", AMBER), ("ok", GREEN)], ""
    signs = {"ok": "M-6 0L-1.5 5L7-6", "no": "M-5-5L5 5M5-5L-5 5", "fix": "M0-7V2M0 7v.1"}
    for i, (sign, colour) in enumerate(marks):
        x, y, at = 84 + 90 * i, 262 + 14 * math.sin(i * 1.9), 32 + 5 * i
        moves += act(f"f{i}", {f"0,{at}": f"opacity:0;transform:translate({300 - x}px,{-120:.0f}px) scale(.2);animation-timing-function:cubic-bezier(.2,.7,.3,1)", f"{at + 8},88": "opacity:1;transform:none", "93,100": "opacity:0;transform:translate(40px,0)"})
        small += put(x, y, fish(w[i % 4], 1.25) + put(6, -30, tag("circle", r=13, fill=colour, stroke="#fff", stroke_width=2.2) + line(signs[sign], "#fff", 3.2)), class_=f"f{i}")
    return scene(c, "A whale with the name thesis.pdf swims in. Its references come out as small fish, each with a sign: found, wrong or not found.", moves, put(300, 128, whale, class_="whale"), small, seed=44, floor=312)


def watch(c):
    """Sonar that looks once a day."""
    moves = f".sweep{{animation:sweep {LOOP / 2}s var(--t,0s) linear infinite}}@keyframes sweep{{to{{transform:rotate(360deg)}}}}" + act("found", {"0,53": "opacity:0;transform:scale(.4)", "56,94": "opacity:1;transform:none", "97,100": "opacity:0;transform:scale(.4)"}, "cubic-bezier(.2,1.6,.4,1)") + act("ping", {"0,53": "opacity:0;transform:scale(.3)", "55": "opacity:.9", "66": "opacity:0;transform:scale(3.4)", "68": "opacity:0;transform:scale(.3)", "69": "opacity:.9", "80,100": "opacity:0;transform:scale(3.4)"}) + show("bell", 58, 94, "translateX(-16px)", "cubic-bezier(.2,1.3,.4,1)")
    r = 128
    face = tag("circle", r=r + 14, fill=c["shadow"], opacity=c["shade"], transform="translate(6 9)") + tag("circle", r=r + 14, fill="#d9e2ea" if not c["night"] else "#5b708a") + tag("circle", r=r + 5, fill="#8795a3" if not c["night"] else "#33465e") + tag("circle", r=r, fill="#052a3a") + "".join(tag("circle", r=k, fill="none", stroke="#35d0a5", stroke_width=1.6, opacity=.4) for k in (34, 66, 98)) + line(f"M{-r} 0H{r}M0 {-r}V{r}", "#35d0a5", 1.6, opacity=.4)
    a = math.radians(-64)
    sweep = group(tag("path", d=f"M0 0L{r * math.cos(a):.1f} {r * math.sin(a):.1f}A{r} {r} 0 0 1 {r} 0Z", fill="#35d0a5", opacity=.26) + line(f"M0 0H{r}", "#9dffe0", 3), class_="sweep")
    dots = "".join(tag("circle", cx=x, cy=y, r=6, fill="#4fe3b2") for x, y in ((-60, -44), (40, -78), (-28, 70), (-86, 26), (76, 62), (18, 34), (-12, -100), (92, -30)))
    bad = put(56, -10, tag("circle", r=12, fill="none", stroke="#ff7a68", stroke_width=3, class_="ping") + tag("circle", r=6, fill="#4fe3b2") + tag("circle", r=9, fill="#ff5a46", class_="found"))
    return scene(c, "A sonar looks around in circles. All dots are green, then one turns red: retracted.", moves, put(172, 160, face, sweep, dots, bad), put(446, 128, group(sheet(c, "in your project", ["A paper you", "cited last year"], 190), class_="drift")), put(446, 204, verdict("stop", "Retracted today", 134, RED), class_="bell"), coral(560, 326, .7, c["coral"][0], 0), coral(410, 332, .6, c["coral"][2], 2), seed=52, floor=300)


def assistant(c):
    """An octopus has arms for this."""
    pink, dark = "#f4628a", "#c93f68"
    moves = "".join(act(f"a{i}", {"0,33,66,100": "transform:none", "16,50,83": f"transform:rotate({(-1) ** i * 5}deg)"}, "ease-in-out", f"{-i * .6:.1f}s") for i in range(4)) + act("float", {"0,50,100": "transform:none", "25,75": "transform:translateY(-8px)"}, "ease-in-out") + act("blink", {"0,30,32,70,72,100": "transform:none", "31,71": "transform:scaleY(.1)"})
    moves += show("ask", 5, 90, "translateY(10px) scale(.9)", "cubic-bezier(.2,1.3,.4,1)") + show("say", 34, 90, "translateY(10px) scale(.9)", "cubic-bezier(.2,1.3,.4,1)")
    arm = lambda d, i: group(line(d, dark, 25) + line(d, pink, 20) + line(d, "#ffc2d2", 6, stroke_dasharray=".1 13", opacity=.8), class_=f"a{i}")
    arms = arm("M-30 40C-70 60-100 40-122 62S-150 104-128 112", 0) + arm("M30 40C70 60 100 40 122 62S150 104 128 112", 1) + arm("M-16 48C-34 84-66 82-70 108S-46 134-34 118", 2) + arm("M16 48C34 84 66 82 70 108S46 134 34 118", 3)
    head = tag("path", d="M-62 34C-84-10-72-76 0-76S84-10 62 34C50 62-50 62-62 34Z", fill=pink) + tag("path", d="M-46-22C-44-46-26-60-8-62", fill="none", stroke="#fff", stroke_width=7, stroke_linecap="round", opacity=.5) + group("".join(tag("circle", cx=x, cy=6, r=13, fill="#fff") + tag("circle", cx=x + 2, cy=8, r=6.5, fill="#1b0f2a") for x in (-23, 23)), class_="blink") + line("M-9 28q9 8 18 0", "#8d2446", 4)
    def bubble(x, y, rows, colour, ink, w, tail):
        h = 22 + 24 * len(rows)
        d = f"M{x + 16} {y}H{x + w - 16}q16 0 16 16V{y + h - 16}q0 16-16 16H{x + 16}q-16 0-16-16V{y + 16}q0-16 16-16Z" + tail
        return tag("path", d=d, fill=c["shadow"], opacity=round(c["shade"] * .7, 2), transform="translate(4 7)") + tag("path", d=d, fill=colour) + "".join(text(row, x + 18, y + 29 + 24 * i, 18, ink, 650, k) for i, (row, k) in enumerate(rows))
    names = "".join(put(x, y, tag("rect", x=n(-len(name) * 4.6 - 13), y=-14, width=n(len(name) * 9.2 + 26), height=28, rx=14, fill="#fff", opacity=.2) + text(name, -len(name) * 4.6, 5.5, 15.5, "#fff", 700, len(name) * 9.2), turn=0) for x, y, name in ((378, 262, "Claude"), (474, 262, "ChatGPT"), (570, 262, "Gemini")))
    return scene(c, "Somebody asks an octopus to check twelve sources. It answers: ten verified, one corrected, one not found.", moves, put(176, 176, group(arms, head, class_="float")), group(bubble(330, 44, [("Check these 12 sources.", 200)], "#0f6cd8", "#fff", 238, ""), class_="ask"), group(bubble(312, 122, [("10 verified, 1 corrected.", 208), ("1 not found, leave it out.", 212)], c["card"], c["cardink"], 250, "M312 150L288 166L314 172Z"), class_="say"), names, seed=66, floor=322)


def private(c):
    """The clam closes, the pearl stays inside."""
    moves = act("lid", {"0,14": "transform:none;animation-timing-function:cubic-bezier(.6,0,.3,1)", "24,78": "transform:scaleY(.5) translateY(-8px);animation-timing-function:cubic-bezier(.4,0,.3,1)", "88,100": "transform:none"}) + act("pearl", {"0,17": "opacity:1", "22,80": "opacity:0", "86,100": "opacity:1"}) + show("shut", 28, 76, "scale(.6)", "cubic-bezier(.2,1.5,.4,1)") + act("nosy", {"0,24": "transform:translateX(-420px);animation-timing-function:cubic-bezier(.2,.7,.3,1)", "42,58": "transform:none;animation-timing-function:ease-in", "74,100": "transform:translateX(-420px)"})
    ribs = lambda up: "".join(f"M0 0Q{x * .8:.0f} {-up * .55:.0f} {x} {-up * (1 - (x / 150) ** 2 * .42):.0f}" for x in range(-104, 105, 26))
    edge = lambda up: "M-128-6" + "".join(f"Q{x + 13:.0f} {-up * (1 - ((x + 13) / 150) ** 2 * .42) - 16:.0f} {x + 26:.0f} {-up * (1 - ((x + 26) / 150) ** 2 * .42) if x < 100 else -6:.0f}" for x in range(-128, 128, 26)) + "C96 26 40 34 0 34S-96 26-128-6Z"
    a, b, inside = ("#ff9d8a", "#d9634f", "#ffe3d8") if not c["night"] else ("#c96f64", "#8c3f3a", "#d9b9b4")
    top = group(tag("path", d=edge(122), fill=a) + line(ribs(114), b, 4, opacity=.55) + tag("path", d="M-104-10C-84-64-40-92 0-92S84-64 104-10C60 16-60 16-104-10Z", fill=inside, class_="pearl"), class_="lid")
    low = tag("path", d="M-130-8C-120 44-66 66 0 66S120 44 130-8C80 18-80 18-130-8Z", fill=a) + line("M-92 12Q-70 40-48 52M-46 18Q-36 44-24 60M0 20V64M46 18Q36 44 24 60M92 12Q70 40 48 52", b, 4, opacity=.55)
    pearl = group(tag("ellipse", cy=0, rx=112, ry=20, fill=inside) + tag("circle", r=66, cy=-34, fill="url(#soft)") + tag("path", d="M-24-72H12L26-58V4H-24Z", fill="#fdfefe") + tag("path", d="M12-72V-58H26Z", fill="#c9d9e6") + line("M-14-46H14M-14-34H16M-14-22H10M-14-10H14", "#8ba0b5", 3.6), class_="pearl")
    shark = group(tag("path", d="M96 4C60-26 10-34-34-22C-60-14-80-8-96-2L-126-30C-124-10-122 8-130 28L-94 10C-60 24-10 34 40 26C64 22 84 14 96 4Z", fill="#7d93a8") + tag("path", d="M4-29L-14-62C6-58 26-44 34-28Z", fill="#667c91") + tag("path", d="M96 4C84 14 64 22 40 26C-10 34-60 24-94 10C-40 14 40 16 96 4Z", fill="#dfe8ef") + tag("circle", cx=58, cy=-8, r=4.6, fill="#10243a") + line("M62 10L74 4M20-6V8M10-7V7M0-7V6", "#53687c", 3), class_="nosy")
    return scene(c, "A page lies in an open clam like a pearl. A shark comes to look, and the clam is shut.", moves, put(150, 104, shark), put(430, 236, top, pearl, low), put(430, 96, verdict("ok", "stays on your Mac", 148, GREEN), class_="shut"), coral(64, 330, .8, c["coral"][3], 1), star(250, 318, .55, c["coral"][2]), weed(c, 594, 334, 110, c["weed"][0], 1), seed=77, floor=286)


PICTURES = [hero, verdicts, dive, thesis, watch, assistant, private]
START = {'verdicts': 1.6, 'dive': 4, 'thesis': 2.6, 'assistant': 0.8}

if __name__ == "__main__":
    main(PICTURES, DAY, NIGHT, START)
