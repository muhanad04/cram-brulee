"""The things that appear in the drawings: Brû the dish, the pencil spoon, paper, books and small props."""
from __future__ import annotations

from ink import *  # noqa: F403

HERE = Path(__file__).parent
TITLE = Letters(HERE / "fonts" / "caprasimo.ttf")
HAND = Letters(HERE / "fonts" / "patrick-hand.ttf")

SHADE = "#e8c493"
GLOSS = "#f4a950"


def limb(d: str, colour=CREAM, width=11) -> str:
    """An arm or a leg: a round tube with an ink edge."""
    points = " ".join(f"{x:.1f},{y:.1f}" for x, y in wobble(sample(d)[0], 0.6))
    base = f'<polyline points="{points}" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return f'{base} stroke="{INK}" stroke-width="{width + 9}"/>{base} stroke="{colour}" stroke-width="{width}"/>'


def hand(x, y, size=13) -> str:
    return solid(ellipse(x, y, size, size * 0.92), CREAM, 4.5, SHADE, depth=(3, 4), hatching=False)


def shoe(x, flip=1, colour=BERRY) -> str:
    art = solid("M-15 -14C-17 0 -17 10 -12 12L24 13C34 13 33 0 20 -4C10 -8 6 -12 4 -16Z", colour, 4.5, "#a52d44", depth=(3, 5), hatching=False)
    art += line("M-14 7L29 7", 3, CREAM, 0.3) + line("M4 -9L11 -12", 2.6, CREAM, 0.2) + line("M9 -4L16 -8", 2.6, CREAM, 0.2)
    return f'<g transform="translate({x} 38) scale({flip} 1)">{art}</g>'


def spoon(length=250, bowl=True) -> str:
    """Bowl at the bottom (0, 0), handle going up: a spoon at one end and a pencil at the other."""
    top = -length
    shaft = shape(f"M-11 -78L-11 {top + 44}L11 {top + 44}L11 -78Z", 0.5)
    out = [fill(shaft, "#f5bd31")]
    out.append(fill(shape(f"M3.5 -78L3.5 {top + 44}L11 {top + 44}L11 -78Z", 0.3), "#d48f17"))
    out.append(fill(shape(f"M-11 -78L-11 {top + 44}L-6 {top + 44}L-6 -78Z", 0.3), "#ffdb75"))
    out.append(outline(shaft, 4.5))
    wood = shape(f"M-11 {top + 45}Q-6 {top + 38} -3.5 {top + 45}Q0 {top + 38} 3.5 {top + 45}Q7 {top + 38} 11 {top + 45}L1.5 {top}L-1.5 {top}Z", 0.3)
    out += [fill(wood, "#f3d3a0"), outline(wood, 4), fill(shape(f"M-4.5 {top + 17}L4.5 {top + 17}L1 {top - 1}L-1 {top - 1}Z", 0.2), INK)]
    out.append(solid("M-13 -98L13 -98L12 -72L-12 -72Z", STEEL, 4.5, "#a9bcbf", depth=(5, 0), hatching=False))
    out += [line("M-11 -90L11 -90", 2.2, INK, 0.2), line("M-11 -82L11 -82", 2.2, INK, 0.2)]
    if not bowl:  # the bowl is under the custard
        return solid("M-7 -76L7 -76L10 -44L-10 -44Z", STEEL, 5, "#9fb3b7", depth=(5, 0), hatching=False) + "".join(out)
    out.append(solid("M-6 -74C-7 -58 -28 -46 -29 -14C-29 14 -14 30 0 30C14 30 29 14 29 -14C28 -46 7 -58 6 -74Z", STEEL, 5, "#9fb3b7", "#ffffff", depth=(6, 6), gap=6))
    out.append(line("M-15 -16C-15 -30 -9 -37 -5 -42", 4, "#ffffff", 0.3))
    return "".join(out)


def shard(kind: int = 0, text: str = "") -> str:
    """A broken piece of burnt sugar, about 90 wide, with its thickness showing."""
    top = [
        "M-50 6L-30 -26L12 -32L50 -14L40 14L6 26L-26 22Z",
        "M-46 16L-34 -20L4 -34L46 -20L36 24L-8 28Z",
        "M-54 2L-22 -26L44 -24L52 8L20 26L-30 22Z",
        "M-40 -20L36 -30L42 10L-2 32L-44 18Z",
    ][kind % 4]
    face = shape(top, 0.8)
    side = unary_union([affinity.translate(face, 0, n) for n in range(0, 10, 3)])
    out = fill(side, BURNT) + outline(side, 5) + fill(face, CARAMEL)
    out += fill(face.intersection(affinity.translate(face, -16, -13)), "#ec9437")
    if text:
        size = 27 if len(text) > 4 else 34
        return out + write(HAND, text, size, 1.5, 9.5, BURNT, "middle", 0) + write(HAND, text, size, 0, 8, "#fff6e2", "middle", 0)
    out += line([(face.bounds[0] + 14, -2), (face.bounds[0] + 22, -10), (face.bounds[0] + 34, -15)], 4.5, "#ffd08a", 0.4)
    return out


FACES = {
    "keen": ("open", "M-24 -60Q0 -24 24 -60", "M-54 -110Q-40 -118 -26 -111", "M26 -112Q40 -119 54 -109"),
    "ask": ("side", "M-8 -50Q4 -56 14 -48", "M-54 -116Q-42 -128 -26 -118", "M24 -108Q38 -112 54 -106"),
    "worry": ("small", "M-20 -46Q-10 -56 0 -47Q10 -38 20 -48", "M-56 -106Q-44 -118 -28 -121", "M28 -121Q44 -118 56 -106"),
    "happy": ("closed", "M-26 -62Q0 -22 26 -62Z", "M-54 -110Q-40 -119 -26 -112", "M26 -112Q40 -119 54 -110"),
    "stern": ("half", "M-14 -46Q0 -53 15 -45", "M-54 -108Q-40 -110 -24 -101", "M24 -101Q40 -110 54 -108"),
}


def face(mood: str) -> str:
    eyes, mouth, left, right = FACES[mood]
    out = []
    for x in (-38, 38):
        if eyes == "closed":
            out.append(line(f"M{x - 14} -80Q{x} -98 {x + 14} -80", 6, INK, 0.4))
            continue
        look = 5 if eyes == "side" else 0
        rx, ry = (9, 11) if eyes == "small" else (11.5, 15.5)
        white = shape(ellipse(x, -83, rx + 7, ry + 5), 0.5)
        out += [fill(white, "#ffffff"), outline(white, 3.6)]
        iris = shape(ellipse(x + look, -82 - look * 0.8, rx * 0.86, ry * 0.86), 0.3)
        out += [fill(iris.intersection(white), INK), fill(shape(ellipse(x + look - 3.5, -89 - look * 0.8, 3.8, 4.6), 0.1), "#ffffff")]
        if eyes == "half":
            lid = shape(f"M{x - 22} -106L{x + 22} -106L{x + 22} -87L{x - 22} -87Z", 0.2).intersection(white)
            out += [fill(lid, SHADE), line(f"M{x - 18} -87L{x + 18} -87", 4, INK, 0.3)]
    out += [line(left, 5.5, INK, 0.4), line(right, 5.5, INK, 0.4)]
    if mouth.endswith("Z") or mood == "keen":
        inside = shape(mouth.rstrip("Z") + "Z", 0.4)
        tongue = inside.intersection(shape(ellipse(3, -38, 14, 9), 0.2))
        out += [fill(inside, "#7a1f2d"), fill(tongue, "#f0798a"), outline(inside, 4.5)]
    else:
        out.append(line(mouth, 5.5, INK, 0.4, taper=0.3))
    for x in (-70, 70):
        cheek = shape(ellipse(x, -56, 12, 8), 0.5)
        out += [fill(cheek, "#f39a8b", 0.75), hatch(cheek, 6, 115, 1.8, BERRY, 0.9)]
    return f'<g transform="translate(0 9)">{"".join(out)}</g>'


BODY = "M-124 -152C-121 -96 -112 -44 -98 -14Q-90 6 0 8Q90 6 98 -14C112 -44 121 -96 124 -152Z"


def dish(mood="keen", top="cracked", behind="", front="", legs=True) -> str:
    """Brû. The base of the dish is at y = 8 and its rim at y = -152. `behind` and `front` hold arms and tools."""
    out = []
    if legs:
        out += [limb("M-38 0L-40 34"), limb("M38 0L40 34"), shoe(-44, -1), shoe(44, 1)]
    out.append(behind)
    body = shape(BODY, 1.4, 240)
    out += [fill(body, CREAM)]
    dark = body.difference(affinity.translate(body, -26, -9))
    out += [fill(dark, SHADE), hatch(body.difference(affinity.translate(body, -46, -14)), 8, 62, 1.9, "#7a4a22", 0.55)]
    for x in (-104, -88, 88, 103):
        lower = x * 0.8
        out.append(line(f"M{x} -118Q{x * 0.95} -60 {lower} -12", 3.2, "#8b5a2f", 0.8, 0.9, 0.7))
    out.append(outline(body, 6))
    rim, well = shape(ellipse(0, -152, 129, 36), 0.9, 300), shape(ellipse(0, -153, 113, 27), 0.7, 260)
    out += [fill(rim, "#fffaf0"), fill(rim.difference(affinity.translate(rim, -9, -6)), SHADE), outline(rim, 5.5), fill(well, CUSTARD)]
    if top == "whole":
        crust = shape("M-112 -152C-104 -178 -58 -192 0 -192C58 -192 104 -178 112 -152C92 -133 44 -127 0 -127C-44 -127 -92 -133 -112 -152Z", 0.9)
        out += [crust_paint(crust), outline(crust, 5.5)]
    elif top == "cracked":
        left = shape("M-112 -152C-106 -176 -66 -190 -34 -192L-44 -174L-22 -164L-38 -148L-20 -140L-32 -128C-68 -130 -98 -140 -112 -152Z", 0.8)
        right = shape("M112 -152C106 -174 80 -186 42 -191L48 -176L30 -168L46 -154L34 -144L44 -128C78 -131 100 -140 112 -152Z", 0.8)
        out += [fill(shape(ellipse(4, -146, 40, 15), 0.6), "#ffe9a6"), line("M-10 -150Q4 -158 22 -151", 3.4, "#e2a22d", 0.4)]
        for part in (left, right):
            out += [fill(affinity.translate(part, 0, 5).intersection(well), BURNT), crust_paint(part), outline(part, 5.5)]
    else:
        out += [line("M-70 -150Q-40 -164 -10 -152Q20 -140 56 -154", 4, "#e2a22d", 0.6), outline(well, 5)]
        left = shape("M-112 -152C-106 -166 -92 -174 -76 -177L-68 -164L-84 -156L-72 -146L-84 -136C-98 -140 -106 -146 -112 -152Z", 0.6)
        out += [crust_paint(left), outline(left, 5)]
    out += [line("M-116 -139Q0 -104 116 -139", 3, "#8b5a2f", 0.6, 0.9, 0.55), face(mood), front]
    return "".join(out)


def crust_paint(part) -> str:
    out = fill(part, CARAMEL) + fill(part.difference(affinity.translate(part, -9, -10)), BURNT)
    inner = part.buffer(-6)
    out += fill(inner.difference(affinity.translate(inner, 6, 6)), GLOSS)
    x0, y0, x1, y1 = part.bounds
    for _ in range(int((x1 - x0) / 11)):
        spot = Point(rng.uniform(x0, x1), rng.uniform(y0, y1)).buffer(rng.uniform(1.4, 4.2))
        if inner.contains(spot):
            out += fill(spot, rng.choice([BURNT, "#7c2f0a", "#ffc877"]), 0.8)
    return out


def dish_shape(legs=True):
    parts = [shape(BODY, 0), shape(ellipse(0, -158, 131, 38), 0)]
    if legs:
        parts.append(shape("M-84 0L84 0L84 54L-84 54Z", 0))
    return unary_union(parts)


def paper(w=120, h=150, lines=6, title=None, colour="#ffffff", figure=False) -> str:
    sheet = shape(f"M0 0L{w} 2L{w - 2} {h}L1 {h - 2}Z", 0.9)
    out = [solid(sheet, colour, 4.5, "#e4dccb", depth=(5, 5), hatching=False)]
    y = 24
    if title:
        out.append(write(HAND, title, 25, 13, 30, INK))
        y = 48
    if figure:
        out += [fill(shape(ellipse(w / 2, y + 22, w * 0.3, 20), 0.6), MINT), outline(shape(ellipse(w / 2, y + 22, w * 0.3, 20), 0.6), 3), line(f"M{w * 0.32} {y + 30}L{w * 0.45} {y + 14}L{w * 0.56} {y + 25}L{w * 0.68} {y + 10}", 3.4, BERRY, 0.3)]
        y += 60
    for n in range(lines):
        if y > h - 14:
            break
        end = w - 14 - (rng.uniform(16, 42) if n % 3 == 2 else rng.uniform(0, 8))
        out.append(line(f"M14 {y}L{end} {y}", 3, "#9b8d80", 0.7, 0.4))
        y += 15
    return "".join(out)


def book(w, h, colour, dark, title="", ink=CREAM) -> str:
    """A closed book seen from its spine, with its base at y = 0."""
    out = solid(f"M0 {-h}L{w} {-h}Q{w + 6} {-h / 2} {w} 0L0 0Q-7 {-h / 2} 0 {-h}Z", colour, 5.5, dark, depth=(6, 7), gap=8)
    out += line(f"M16 {-h + 4}L16 -4", 3, ink, 0.4, opacity=0.8) + line(f"M{w - 16} {-h + 4}L{w - 16} -4", 3, ink, 0.4, opacity=0.8)
    return out + (write(HAND, title, h * 0.66, w / 2, -h * 0.28, ink, "middle") if title else "")


def bubble(x, y, w, h, tail, colour="#ffffff") -> str:
    """A speech bubble whose tail ends at `tail`."""
    r = min(w, h) * 0.42
    round_box = shape(f"M{x + r} {y}L{x + w - r} {y}Q{x + w} {y} {x + w} {y + r}L{x + w} {y + h - r}Q{x + w} {y + h} {x + w - r} {y + h}L{x + r} {y + h}Q{x} {y + h} {x} {y + h - r}L{x} {y + r}Q{x} {y} {x + r} {y}Z", 1.2)
    foot = min(max(tail[0], x + w * 0.25), x + w * 0.75)
    base = y + h * 0.7 if tail[1] > y + h / 2 else y + h * 0.3
    whole = round_box.union(shape(f"M{foot - 15} {base}Q{(foot + tail[0]) / 2} {(base + tail[1]) / 2 + 8} {tail[0]} {tail[1]}Q{(foot + tail[0]) / 2 + 16} {(base + tail[1]) / 2} {foot + 17} {base}Z", 0.4))
    return solid(whole, colour, 5, "#e9dcc5", depth=(5, 6), hatching=False)


def star(x, y, r=9, colour=CUSTARD) -> str:
    return line(f"M{x} {y - r}L{x} {y + r}", 3, colour, 0.2, 0.9) + line(f"M{x - r} {y}L{x + r} {y}", 3, colour, 0.2, 0.9)


__all__ = [name for name in dir() if not name.startswith("_")]
