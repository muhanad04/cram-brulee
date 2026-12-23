"""Draw all the artwork of the repository.

    python -m pip install -r docs/art/requirements.txt
    python docs/art/draw.py            # everything
    python docs/art/draw.py banner     # one picture

The pictures are drawn by code, so a changed colour or word only needs another run.
"""
from __future__ import annotations

import sys

from cast import *  # noqa: F403

OUT = HERE.parent / "images"
REPO = HERE.parent.parent


def save(image: Image.Image, name: str, quality: int = 90) -> None:
    OUT.mkdir(exist_ok=True)
    options = {"quality": quality, "method": 6} if name.endswith(".webp") else {"optimize": True}
    image = image.convert("RGB") if name.endswith(".jpg") else image
    image.save(OUT / name, **({"quality": quality} if name.endswith(".jpg") else options))
    print(f"{name:24} {image.width} x {image.height}  {(OUT / name).stat().st_size // 1024} KB")


# ------------------------------------------------------------------ the name


def flame(x, y, size=1.0) -> str:
    art = solid("M-4 24C-26 18 -24 -8 -10 -20C-8 -10 -2 -10 -2 -18C-3 -34 8 -44 16 -50C14 -34 30 -24 30 -2C30 16 14 26 -4 24Z", "#f0672a", 6, "#c93b1c", depth=(5, 5), hatching=False)
    art += fill(shape("M0 18C-12 14 -10 0 0 -8C2 -2 6 -4 8 -12C18 0 18 16 0 18Z", 0.4), "#ffd55c")
    return group(art, x, y, size, 24)


def name(text: str, size: float, x: float, y: float, bend=10.0, ink_width=8) -> str:
    """The name as custard letters with a crust of burnt sugar on top."""
    letters, _ = TITLE.word(text, size, x, y, jitter=1.6, tight=size * 0.012, bend=bend)
    marks, bodies = [], []
    for char, letter in zip(text.replace(" ", ""), letters):
        parts = sorted(polygons(letter), key=lambda part: part.centroid.y)
        if char in "ûé":
            marks.append((char, parts[0]))
            letter = unary_union(parts[1:])
        bodies.append(letter.buffer(size * 0.006))
    out, accents = [], []
    for char, mark in marks:
        if char == "û":
            accents.append(mark.buffer(size * 0.012))
    depth = unary_union([affinity.translate(part.buffer(ink_width * 0.62), n * 0.7, n) for part in [*bodies, *accents] for n in range(0, int(size * 0.075), 3)])
    out.append(fill(depth, INK))
    for body in bodies:
        x0, y0, x1, y1 = body.bounds
        out.append(fill(body, "#ffe08a"))
        out.append(fill(body.difference(affinity.translate(body, -size * 0.022, -size * 0.022)), "#eeb040"))
        # the crust ends in a wavy edge with a few drips
        level, wave = y1 - (y1 - y0) * 0.5, [(x0 - 9, y0 - 9)]
        steps = max(6, int((x1 - x0) / (size * 0.018)))
        phase = rng.uniform(0, 6)
        for i in range(steps + 1):
            px = x0 + (x1 - x0) * i / steps
            wave.append((px, level + size * (0.03 * math.sin(i * 0.44 + phase) + 0.034 * math.sin(i * 0.19 + phase * 2))))
        wave.append((x1 + 9, y0 - 9))
        crust = body.intersection(Polygon(wave).buffer(size * 0.012).buffer(-size * 0.012))
        out += [fill(body.intersection(affinity.translate(crust, 0, size * 0.016)), BURNT), fill(crust, CARAMEL)]
        inner = crust.buffer(-size * 0.022)
        out.append(fill(inner.difference(affinity.translate(inner, size * 0.018, size * 0.02)), "#ffb45e"))
        for _ in range(int(size / 22)):
            spot = Point(rng.uniform(x0, x1), rng.uniform(y0, level)).buffer(rng.uniform(0.008, 0.02) * size)
            if inner.contains(spot):
                out.append(fill(spot, rng.choice([BURNT, "#842f0a", "#ffcf87"]), 0.85))
        out.append(outline(body, ink_width))
    for char, mark in marks:
        cx, cy = mark.centroid.x, mark.centroid.y
        if char == "é":
            out.append(flame(cx - size * 0.02, cy + size * 0.05, size / 235))
        else:
            part = mark.buffer(size * 0.012)
            out += [crust_paint(part), outline(part, ink_width * 0.85)]
    return "".join(out)


# ------------------------------------------------------------------ the scene


def chalk(items) -> str:
    out = []
    for kind, x, y, size, turn in items:
        if kind == "cell":
            art = line(ellipse(0, 0, 40, 30), 3, "#fff") + line(ellipse(8, -2, 12, 10), 3, "#fff") + line("M-22 -8L-12 -2M-20 10L-10 8M10 18L18 20", 3, "#fff")
        elif kind == "curve":
            art = line("M-60 30C-20 30 -20 -34 0 -34C20 -34 20 30 60 30", 3.4, "#fff") + line("M-66 32L66 32", 3, "#fff")
        elif kind == "tree":
            art = line("M0 -30L-30 0M0 -30L30 0M-30 0L-46 28M-30 0L-14 28M30 0L16 28M30 0L46 28", 3.4, "#fff")
        elif kind == "axes":
            art = line("M-40 -36L-40 34L46 34", 3.4, "#fff") + line("M-32 -26L34 24", 3.2, "#fff") + line("M-32 24L34 -26", 3.2, "#fff")
        else:
            art = write(HAND, kind, 40, 0, 12, "#fff", "middle")
        out.append(group(art, x, y, size, turn))
    return f'<g opacity=".13">{"".join(out)}</g>'


def glow(x, y, radius) -> str:
    out = ""
    for share, colour in ((1, "#1b4a52"), (0.8, "#2a626a"), (0.6, "#417e80"), (0.42, "#6ea398")):
        out += fill(shape(ellipse(x, y, radius * share, radius * share * 0.92), radius * 0.02), colour)
    return out


def rays(x, y, inner, outer, count, colour, opacity=0.5) -> str:
    out = ""
    for n in range(count):
        angle = math.tau * n / count + rng.uniform(-0.05, 0.05)
        a, b = inner * rng.uniform(0.94, 1.08), outer * rng.uniform(0.86, 1.1)
        out += line([(x + r * math.cos(angle), y + r * math.sin(angle) * 0.92) for r in (a, a * 0.7 + b * 0.3, a * 0.3 + b * 0.7, b)], 4, colour, 0.5, 0.95)
    return f'<g opacity="{opacity}">{out}</g>'


def counter(width, y, height) -> str:
    top = shape(f"M-20 {y}L{width + 20} {y}L{width + 20} {y + height + 20}L-20 {y + height + 20}Z", 1.4, 500)
    out = [fill(top, "#8c4522"), fill(top.intersection(shape(f"M-20 {y - 5}L{width + 20} {y - 5}L{width + 20} {y + 12}L-20 {y + 12}Z", 1)), "#b8632f")]
    for n in range(int(width * height / 9000)):
        lx, ly = rng.uniform(0, width), rng.uniform(y + 24, y + height)
        out.append(line(f"M{lx} {ly}q{rng.uniform(40, 110)} {rng.uniform(-5, 5)} {rng.uniform(120, 260)} 0", 2.6, "#5f2a13", 0.8, 0.95, 0.6))
    return "".join(out) + line(f"M-10 {y}L{width + 10} {y}", 6, INK, 1.2, 0)


def cast_shadow(x, y, rx, ry=11) -> str:
    return fill(shape(ellipse(x, y, rx, ry), 1), "#3f180b", 0.55)


def term(kind, text, x, y, scale, turn) -> str:
    return group(shard(kind, text), x, y, scale, turn)


def mug(x, y, scale=1) -> str:
    art = solid("M34 -62C62 -66 62 -22 32 -24L32 -34C46 -34 46 -52 34 -50Z", MINT, 5, "#6fae98", depth=(3, 4), hatching=False)
    art += solid("M-38 -78L38 -78L33 -4Q0 4 -33 -4Z", MINT, 5.5, "#6fae98", "#d4efe2", depth=(9, 5))
    art += solid(ellipse(0, -78, 38, 10), "#4a2110", 5, None, hatching=False) + line("M-20 -78Q0 -73 18 -79", 3, "#8a4a27", 0.3)
    steam = line("M-12 -98q-12 -14 0 -28q12 -14 0 -30", 5, CREAM, 0.6, 0.9) + line("M12 -100q-12 -14 0 -26q10 -12 2 -24", 5, CREAM, 0.6, 0.9)
    return group(art + f'<g opacity=".75">{steam}</g>', x, y, scale)


def crumple(x, y, scale=1) -> str:
    art = solid("M-26 4L-32 -14L-18 -34L4 -38L26 -26L30 -6L16 6Z", "#fffaf0", 5, "#d9cdb8", depth=(6, 6), gap=7)
    return group(art + line("M-18 -14L-4 -22L6 -10L18 -18M-6 -4L6 -10", 3, "#9b8d80", 0.5), x, y, scale)


def hero_dish(length=250) -> str:
    tool = group(spoon(length), 168, -76, 1, 14)
    right = limb("M112 -92Q160 -84 184 -168") + hand(196, -182, 16)
    left = limb("M-114 -88Q-164 -84 -176 -138") + hand(-178, -150, 15)
    return dish("keen", "cracked", behind=left, front=tool + right)


def scene(width, height, ground, dish_at, dish_scale) -> str:
    x, y = dish_at
    top = y - 150 * dish_scale
    return glow(x, top - 10, 330 * dish_scale) + rays(x, top - 10, 190 * dish_scale, 300 * dish_scale, 26, "#ffe3a1", 0.4) + counter(width, ground, height - ground)


def banner():
    """The top of the README, and the social preview, which is the same scene in a taller frame."""
    save(picture(banner_art(1280, 560, 470), 1280, 560, 1.5, 0.055, 22, NIGHT), "banner.webp")
    save(picture(banner_art(1280, 640, 515), 1280, 640, 1, 0.055, 0, NIGHT), "social-preview.jpg", 92)


def banner_art(width, height, ground):
    global_seed(11)
    x, y, s = 948, ground - 114, 1
    lift = y - 356
    art = chalk([("curve", 110, 52, 0.9, -4), ("E = mc²", 300, 40, 1, 4), ("cell", 516, 52, 1, 8), ("?", 30, 268, 1.4, -10)])
    art += scene(width, height, ground, (x, y), s)
    # books and paper under the dish
    art += cast_shadow(x + 6, ground + 40, 200, 13)
    art += group(book(350, 46, BERRY, "#a52d44", "weeks 1 to 12"), x - 178, ground + 36)
    art += group(book(280, 40, "#e2a62f", "#b57a14", "slides (74 pages)", INK), x - 140, ground - 12)
    for turn, dx in ((-5, -96), (4, -70)):
        art += group(solid("M0 0L170 0L176 12L4 12Z", "#fffaf0", 4.5, "#d9cdb8", depth=(3, 4), hatching=False), x + dx, ground - 66, 1, turn * 0.5)
    art += group(hero_dish(), x, y, s)
    for item in ((0, "mitosis", 800, 112, 1.1, -14), (1, "1789", 916, 56, 1, 9), (2, "p < .05", 1036, 92, 1, 10), (3, "x²", 738, 200, 0.8, -20), (1, "", 862, 168, 0.4, 30), (2, "", 978, 146, 0.34, -20), (0, "", 706, 110, 0.32, 40)):
        art += term(*item[:3], item[3] + lift, *item[4:])
    art += mug(1196, ground + 48, 0.95) + crumple(712, ground + 50, 0.95) + crumple(660, ground + 60, 0.62)
    art += name("Cram", 188, 56, 232 + lift, bend=8) + name("Brûlée", 188, 50, 412 + lift, bend=6)
    tape = shape("M58 462L64 456L556 450L550 462L557 474L551 486L556 497L66 504L59 492L65 482L57 472Z", 0.6)
    tape = affinity.translate(tape, 0, lift)
    art += fill(affinity.translate(tape, 3, 5), "#3f180b", 0.5) + fill(tape, CREAM) + outline(tape, 4)
    art += group(write(HAND, "Study notes that ask before they start.", 31, 0, 0, INK, "middle"), 308, 487 + lift, 1, -0.7)
    return art


def phone_banner():
    global_seed(12)
    width, height, ground = 640, 760, 668
    x, y = 320, 556
    art = chalk([("curve", 90, 44, 0.8, -4), ("E = mc²", 548, 44, 1, 4), ("?", 590, 440, 1.4, 10)])
    art += scene(width, height, ground, (x, y), 1)
    art += cast_shadow(x, ground + 44, 200, 13) + group(book(350, 46, BERRY, "#a52d44", "weeks 1 to 12"), x - 176, ground + 40)
    art += group(hero_dish(196), x, y + 54)
    for item in ((0, "mitosis", 128, 432, 1, -14), (2, "1789", 254, 378, 0.92, -5), (1, "x²", 386, 384, 0.8, 12), (3, "", 58, 500, 0.4, 20), (1, "", 200, 456, 0.32, 40), (2, "", 316, 430, 0.3, 10)):
        art += term(*item)
    art += name("Cram", 150, 118, 152, bend=6) + name("Brûlée", 150, 68, 296, bend=5)
    save(picture(art, width, height, 1.5, 0.055, 22, NIGHT), "banner-phone.webp")


# ------------------------------------------------------------------ the logo


def logo():
    """The mark: Brû with the pencil spoon in the crack, as an SVG and as a PNG."""
    global_seed(5)
    ring = shape(ellipse(246, 292, 206), 0)
    whole = fill(ring, TEAL) + fill(ring.intersection(shape(ellipse(246, 300, 164, 150), 3)), "#337b80")
    whole += fill(ring.intersection(shape("M0 432L512 432L512 512L0 512Z", 1)), "#8c4522")
    whole += outline(shape(ellipse(246, 292, 206), 0.6, 400), 13) + line("M96 433L396 433", 7, INK, 0.6, 0)
    ripple = fill(shape(ellipse(10, -146, 24, 7), 0.4), "#d99a26")
    tool = ripple + group(spoon(186, False), 4, -100, 1.04, 25)
    whole += group(dish("keen", "cracked", legs=False) + tool, 246, 436, 1.46)
    save(picture(whole, 512, 512, 1, 0.045), "logo.png")
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" role="img" aria-label="Cram Brûlée">{whole}</svg>'
    (OUT / "logo.svg").write_text(svg, encoding="utf-8")


# ------------------------------------------------------------------ the four steps


def panel(number: int, words: str, back: str, floor: str, content: str) -> str:
    size = 400
    ground = shape(f"M-10 318Q120 308 220 318Q320 326 410 314L410 410L-10 410Z", 1)
    out = fill(ground, floor) + line("M-6 318Q120 308 220 318Q320 326 406 314", 4.5, INK, 0.6, 0) + content
    label = shape("M16 340L384 336L388 386L12 390Z", 1.2)
    out += fill(affinity.translate(label, 3, 5), INK, 0.45) + fill(label, CREAM) + outline(label, 4)
    out += solid(ellipse(42, 362, 23), BERRY, 4.5, "#a52d44", depth=(4, 4), hatching=False) + write(TITLE, str(number), 30, 42, 373, "#ffffff", "middle", 0)
    out += write(HAND, words, 33, 78, 374, INK)
    return f'<rect width="{size}" height="{size}" fill="{back}"/>{out}'


def steps():
    global_seed(21)
    pile = ""
    for n, (dx, turn) in enumerate(((0, -3), (10, 4), (-8, -5), (6, 3), (-4, -8), (8, 5))):
        pile += group(solid("M0 0L118 0L122 15L3 15Z", "#fffaf0", 4.5, "#d9cdb8", depth=(3, 4), hatching=False), 26 + dx, 300 - n * 16, 1, turn * 0.5)
    pile += group(paper(100, 118, 6, "Lect. 7", "#ffffff"), 40, 86, 1, -9) + group(paper(82, 96, 6), 132, 40, 1, 14) + group(paper(70, 84, 5), 286, 30, 0.9, -20)
    grab = limb("M-112 -84Q-150 -100 -168 -132") + hand(-172, -142) + limb("M112 -84Q142 -92 146 -132") + hand(147, -144)
    one = pile + cast_shadow(262, 326, 92, 9) + group(dish("worry", "whole", behind=grab), 262, 280, 0.78)

    global_seed(22)
    ask = limb("M112 -84Q150 -70 166 -104") + hand(168, -116)
    note = limb("M-112 -70Q-142 -40 -108 -34")
    two = cast_shadow(130, 326, 92, 9) + group(dish("ask", "cracked", behind=note, front=ask), 130, 280, 0.8)
    two += bubble(150, 26, 232, 104, (186, 146)) + write(HAND, "6 pages that explain,", 25, 266, 68, INK, "middle") + write(HAND, "or 2 that remind?", 25, 266, 100, INK, "middle")
    two += bubble(300, 160, 76, 66, (356, 262), CUSTARD) + write(HAND, "6!", 40, 338, 206, INK, "middle")

    global_seed(23)
    tool = group(spoon(270), 250, 200, 1.35, 62)
    page = group(paper(78, 92, 3, None, "#ffffff", True), 196, 104, 1, -7)
    three = cast_shadow(116, 326, 92, 9) + group(dish("keen", "cracked", behind=limb("M112 -84Q150 -86 176 -112") + hand(186, -118) + limb("M-112 -80Q-136 -50 -106 -38")), 116, 280, 0.8)
    three = tool + page + three + star(330, 90, 13, "#ffffff") + star(180, 60, 9, "#ffffff") + star(358, 206, 8, "#ffffff")

    global_seed(24)
    plate = solid(ellipse(302, 302, 86, 18), "#ffffff", 5, "#d5ddd8", depth=(4, 6), hatching=False) + outline(shape(ellipse(302, 299, 62, 11), 0.5), 2.6, "#9fb3b0")
    notes = group(paper(92, 116, 5, None, "#ffffff", True), 236, 184, 0.94, -9) + group(paper(92, 116, 5, "Notes", "#ffffff"), 290, 180, 0.94, 8)
    cheer = limb("M-112 -100Q-146 -116 -146 -176") + hand(-146, -190) + limb("M112 -100Q140 -116 142 -190") + hand(142, -204)
    four = cast_shadow(128, 326, 90, 9) + group(dish("happy", "open", behind=cheer), 128, 280, 0.74) + plate + notes
    four += line("M262 160q-10 -14 0 -28q10 -14 0 -28M306 156q-10 -14 0 -28q10 -14 0 -28M350 164q-10 -14 0 -26q10 -12 0 -26", 5, "#ffffff", 0.6, 0.9)

    panels = [
        panel(1, "Hand over the hard stuff", "#e79b8f", "#b9564f", one),
        panel(2, "Answer a few questions", "#8fc5bb", "#3f8681", two),
        panel(3, "Taste one spoonful", "#f0b64e", "#c47a1e", three),
        panel(4, "Eat the rest", "#7db0c4", "#386f87", four),
    ]
    wide, tall = "", ""
    clip = '<clipPath id="r"><rect width="400" height="400" rx="20"/></clipPath>'
    for n, art in enumerate(panels):
        framed = f'<g clip-path="url(#r)">{art}</g>' + outline(shape("M18 3L382 3Q397 3 397 18L397 382Q397 397 382 397L18 397Q3 397 3 382L3 18Q3 3 18 3Z", 0.6, 300), 6)
        wide += group(framed, 4 + n * 416, 4)
        tall += group(framed, 4 + n % 2 * 416, 4 + n // 2 * 416)
    save(picture(clip + wide, 1656, 408, 1.2, 0.05), "steps.webp")
    save(picture(clip + tall, 824, 824, 1.4, 0.05), "steps-phone.webp")


# ------------------------------------------------------------------ small drawings beside sections


def stickers():
    global_seed(31)
    # the exam: the longest option is a trap
    x, y = 116, 268
    rows = ""
    for n, (letter, length) in enumerate((("A", 60), ("B", 150), ("C", 66), ("D", 58))):
        top = 40 + n * 56
        ring = shape(ellipse(222, top + 14, 20), 0.5)
        chosen = letter == "C"
        rows += solid(ring, CUSTARD if chosen else "#ffffff", 4.5, None) + write(HAND, letter, 30, 222, top + 24, INK, "middle", 0)
        rows += line(f"M254 {top + 8}L{254 + length} {top + 8}M254 {top + 22}L{254 + length * 0.7} {top + 22}", 5, "#6b5a4b", 0.7, 0.3)
        if letter == "B":
            rows += line(f"M206 {top - 6}Q300 {top + 16} 414 {top + 34}M412 {top - 8}Q310 {top + 14} 206 {top + 36}", 7, BERRY, 1, 0.6)
        if chosen:
            rows += line(f"M334 {top + 14}L346 {top + 28}L372 {top - 6}", 8, "#2f8a63", 0.5, 0.5)
    sheet = solid("M188 12L430 8L434 268L186 272Z", "#fffdf7", 5.5, "#e2d6c0", depth=(6, 7), hatching=False)
    pointer = limb("M112 -84Q146 -86 160 -118") + hand(162, -128)
    save(sticker(group(sheet + rows, 40, 0) + group(dish("stern", "cracked", front=pointer), x, y + 8, 0.74), 494, 330), "exam.webp")

    global_seed(32)
    # installing: Brû in a delivery box
    box = solid("M46 176L294 172L286 306L56 310Z", "#cf9a5c", 6, "#a87038", "#e3b478", depth=(12, 8))
    flaps = solid("M46 176L10 142L20 132L70 168Z", "#dfae72", 5.5, None) + solid("M294 172L334 140L322 130L268 168Z", "#dfae72", 5.5, None)
    tag = solid("M112 218L232 214L234 272L114 276Z", CREAM, 4.5, None) + write(HAND, "eat before", 24, 173, 240, INK, "middle") + write(HAND, "the exam", 24, 174, 264, INK, "middle")
    peek = dish("happy", "cracked", behind=limb("M-112 -88Q-150 -110 -150 -158") + hand(-150, -170) + limb("M112 -88Q150 -110 152 -154") + hand(152, -166), legs=False)
    save(sticker(group(peek, 170, 192, 0.8) + flaps + box + tag, 344, 328), "box.webp")

    global_seed(33)
    # the interview: a waiter's pad
    pad = solid("M-34 -46L34 -48L36 44L-32 46Z", "#fffdf7", 4.5, "#e2d6c0", depth=(4, 5), hatching=False) + line("M-22 -22L20 -24M-22 -6L24 -8M-22 10L12 9M-22 26L20 24", 3.4, "#9b8d80", 0.5, 0.4) + line("M-34 -40L34 -42", 6, BERRY, 0.4, 0)
    waiter = dish("ask", "cracked", front=group(pad, -112, -34, 0.95, -10) + hand(-104, 4, 13) + group(spoon(190), 116, -58, 0.62, 200) + limb("M114 -88Q146 -84 130 -52") + hand(124, -46))
    marks = write(TITLE, "?", 74, 290, 66, BERRY, "middle", 0) + write(TITLE, "?", 48, 330, 100, CARAMEL, "middle", 0)
    save(sticker(marks + group(waiter, 168, 256, 0.95), 370, 326), "ask.webp")


# ------------------------------------------------------------------ the finished pages


FINISHED = (
    "statistics/out/hypothesis-tests-pages/page-01.png",
    "history/out/french-revolution-pages/page-03.png",
    "arabic-economics/out/العرض-والطلب-pages/page-01.png",
    "statistics/out/practice-paper-pages/page-01.png",
)


def pages():
    """Real pages from the examples, taped to a table. Render the examples first."""
    save(table(1280, 530, 1.5, 296, ((40, 66, -3.2), (340, 40, 1.6), (642, 62, -1.4), (944, 44, 2.6))), "pages.webp", 92)
    save(table(700, 1000, 1.6, 312, ((24, 42, -2.4), (360, 34, 1.8), (28, 520, 1.6), (352, 528, -2))), "pages-phone.webp", 90)


def table(width, height, zoom, size, places) -> Image.Image:
    global_seed(41)
    art = "".join(line(f"M{rng.uniform(-60, width - 80)} {20 + n * 21}q{rng.uniform(60, 160)} {rng.uniform(-6, 6)} {rng.uniform(200, 420)} 0", 3, "#5f2a13", 1, 0.95, 0.55) for n in range(height // 21))
    art += "".join(line(f"M-10 {seam}L{width + 10} {seam + 3}", 5, "#4a1f0d", 1, 0) for seam in range(208, height, 216))
    ground = picture(art, width, height, zoom, 0.055, 0, "#8c4522")
    for source, (x, y, turn) in zip(FINISHED, places):
        page = Image.open(REPO / "examples" / source).convert("RGBA")
        page = page.resize((round(size * zoom), round(size * zoom * page.height / page.width)), Image.LANCZOS)
        edge = Image.new("RGBA", (page.width + 10, page.height + 10), INK)
        edge.paste(page, (5, 5))
        turned = edge.rotate(-turn, Image.BICUBIC, expand=True)
        dark = Image.new("RGBA", turned.size, "#2b1007")
        dark.putalpha(turned.getchannel("A").point(lambda value: int(value * 0.5)))
        spot = (round(x * zoom), round(y * zoom))
        ground.alpha_composite(dark, (spot[0] + 12, spot[1] + 16))
        ground.alpha_composite(turned, spot)
    tape = "M-44 -13L-38 -15L40 -13L45 -11L41 -4L45 4L40 14L-40 13L-45 8L-41 0Z"
    over = "".join(group(solid(tape, "#f3c65a", 3.6, None), x + size * 0.53, y + 8, 1, tilt) for (x, y, _), tilt in zip(places, (-6, 5, -3, 7)))
    ground.alpha_composite(picture(over, width, height, zoom, 0))
    ground.putalpha(picture(f'<rect width="{width}" height="{height}" rx="22" fill="#fff"/>', width, height, zoom, 0).getchannel("A"))
    return ground


def global_seed(number: int) -> None:
    rng.seed(number)


PICTURES = {"logo": logo, "banner": banner, "phone": phone_banner, "steps": steps, "stickers": stickers, "pages": pages}

if __name__ == "__main__":
    for wanted in sys.argv[1:] or PICTURES:
        PICTURES[wanted]()
