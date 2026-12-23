"""Drawings for the history example, as plain SVG. Run: python figures.py"""
from datetime import date
from pathlib import Path

OUT = Path(__file__).with_name("figures")
RED, INK, PAPER, MID = "#b3261e", "#1d1a17", "#f6f0e4", "#8b8174"


def save(name, width, height, body, top=0):
    OUT.mkdir(exist_ok=True)
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 {top} {width} {height - top}" '
        f'font-family="Calibri, Carlito, sans-serif" font-size="16" fill="{INK}">{body}</svg>\n', encoding="utf-8")


def text(x, y, words, size=16, anchor="middle", fill=INK, bold=False, halo=False):
    extra = f' stroke="{PAPER}" stroke-width="5" paint-order="stroke"' if halo else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"'
            f'{" font-weight=\"700\"" if bold else ""}{extra}>{words}</text>')


def head(x, y, kind, s=1.0, colour=INK):
    """A small head: a square cap for clergy, a feathered hat for nobles, a cloth cap for everyone else."""
    face = f'<circle cx="0" cy="0" r="4.6" fill="{PAPER}" stroke="{colour}" stroke-width="1.5"/><path d="M-6.5 11.5Q-6 5 0 5T6.5 11.5Z" fill="{colour}"/>'
    hats = {
        "clergy": f'<path d="M-5 -3.4L-5.6 -8.4H5.6L5 -3.4Z" fill="{colour}"/><circle cy="-9.4" r="1.4" fill="{colour}"/>',
        "noble": f'<path d="M-8 -2.6Q0 -6.6 8 -2.6Q5 -8.6 0 -8.6T-8 -2.6Z" fill="{colour}"/><path d="M3 -7Q8 -14 11 -10Q9 -7.5 4 -5.8Z" fill="{PAPER}" stroke="{colour}" stroke-width="1.1"/>',
        "third": f'<path d="M-5.4 -2.6Q-5.4 -9 0.5 -9Q6 -9 6.2 -5.4L8 -4.2L5.2 -2.6Z" fill="{colour}"/>',
    }
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{face}{hats[kind]}</g>'


def votes():
    b = f'<path d="M318 6V292" stroke="{MID}" stroke-width="1" stroke-dasharray="2 5"/>'
    b += text(150, 18, "One vote for each estate", bold=True) + text(486, 18, "One vote for each deputy", bold=True)
    for x, kind, name, colour in ((46, "clergy", "clergy", INK), (124, "noble", "nobles", INK), (246, "third", "everyone else", RED)):
        b += f'<rect x="{x - 34}" y="40" width="68" height="96" fill="{PAPER}" stroke="{colour}" stroke-width="2.4"/>'
        b += head(x, 90, kind, 3, colour) + text(x, 156, name, 15, fill=colour)
    b += text(85, 212, "2", 46, bold=True) + text(246, 212, "1", 46, fill=RED, bold=True)
    b += text(150, 250, "The clergy and nobles win every vote,") + text(150, 271, "whatever the others want.")
    for i in range(60):
        column, row = i % 10, i // 10
        b += head(350 + column * 13.4 - (row % 2) * 4, 52 + row * 19, "clergy" if i < 30 else "noble", .62)
        b += head(502 + column * 13.4 - (row % 2) * 4, 52 + row * 19, "third", .62, RED)
    b += text(410, 212, "600", 38, bold=True) + text(562, 212, "600", 38, fill=RED, bold=True)
    b += text(486, 250, "Equal numbers. A few friendly priests") + text(486, 271, "are enough to change the result.")
    save("votes", 640, 284, b)


def steps():
    start, end = date(1789, 1, 1), date(1795, 1, 1)
    x = lambda y, m, d=1: 28 + (date(y, m, d) - start).days / (end - start).days * 590
    level = {0: 292, 1: 226, 2: 140, 3: 66}
    route = [(1789, 1, 1, 0), (1789, 6, 17, 1), (1792, 9, 22, 2), (1793, 9, 17, 3), (1794, 7, 28, 2)]
    d = f"M28 {level[0]}"
    for y, m, day, lev in route[1:]:
        d += f"H{x(y, m, day):.1f}V{level[lev]}"
    d += "H618"
    b = f'<path d="{d}V318H28Z" fill="{PAPER}"/><path d="{d}" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
    for year in range(1789, 1796):
        px = x(year, 1) if year < 1795 else 618
        b += f'<path d="M{px:.1f} 318v7" stroke="{INK}" stroke-width="1.4"/>'
        if year < 1795:
            b += text(f"{(px + x(year + 1, 1) if year < 1794 else px + 618) / 2:.1f}", 341, year, 15)
    b += f'<path d="M28 318H618" stroke="{INK}" stroke-width="1.4"/>'
    b += text(28, 268, "king", 14.5, "start") + text(28, 284, "rules", 14.5, "start")
    b += text(82, 214, "The king shares power with an assembly", 16, "start", bold=True)
    b += text(x(1792, 9, 22) - 8, 134, "Republic, with no king", 16, "end", bold=True)
    b += text(x(1793, 9, 17) - 8, 60, "The Terror", 16, "end", bold=True)
    b += text(595, 128, "", 14.5)
    for (y, m, day), words, dy in (((1790, 11, 27), ("priests’", "oath"), 0), ((1791, 6, 20), ("king runs", "away"), 0), ((1792, 4, 20), ("war", "begins"), 0), ((1793, 3, 11), ("rising in", "the Vendée"), 0)):
        px = x(y, m, day)
        base = 226 if y < 1793 else 140
        b += f'<path d="M{px:.1f} {base - 2}V{base + 30}" stroke="{RED}" stroke-width="2.4"/><circle cx="{px:.1f}" cy="{base}" r="6.5" fill="{RED}"/>'
        b += "".join(text(f"{px:.1f}", base + 47 + i * 17, w, 14.5, fill=RED) for i, w in enumerate(words))
    save("steps", 640, 350, b, top=34)


def person(x, y, h, coat, legs=INK, skin=PAPER, hat="", extra="", robe=False, flip=False):
    """A standing figure cut from simple shapes; y is the ground and h the height."""
    s = h / 100
    body = (f'<path d="M-15 0L-10 -72Q0 -80 10 -72L15 0Z" fill="{coat}"/>' if robe else
            f'<path d="M-9 0L-7 -36H-1L-1 0ZM2 0L1 -36H8L10 0Z" fill="{legs}"/><path d="M-13 -30L-10 -72Q0 -80 10 -72L13 -30Z" fill="{coat}"/>')
    return (f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{body}<circle cy="-86" r="9" fill="{skin}" stroke="{INK}" stroke-width="1.8"/>'
            f'<path d="M3 -88h3M4 -82h3" stroke="{INK}" stroke-width="1.4"/>{hat}{extra}</g>')


CAP = f'<path d="M-10 -89Q-10 -101 1 -101Q10 -101 11 -94L14 -91L9 -89Z" fill="{INK}"/>'
BONNET = f'<path d="M-11 -82Q-14 -101 0 -101Q12 -100 9 -91Q-2 -94 -5 -80Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>'
BICORNE = f'<path d="M-17 -90Q0 -112 17 -90Q0 -98 -17 -90Z" fill="{INK}"/><circle cx="6" cy="-97" r="3" fill="{RED}"/>'
SQUARE = f'<path d="M-9 -92L-10 -100H10L9 -92Z" fill="{INK}"/><circle cy="-102" r="2.3" fill="{INK}"/>'


def oath():
    b = f'<rect width="640" height="300" fill="{PAPER}"/>'
    b += "".join(f'<path d="M0 {y}Q160 {y - 5} 320 {y}T640 {y}" stroke="#ddd2bd" stroke-width="1.6" fill="none"/>' for y in range(16, 150, 13))
    b += f'<path d="M0 176Q90 140 190 168T430 158T640 172V300H0Z" fill="#cdbfa6"/>'
    # church
    b += f'<path d="M232 236V104L284 62L336 104V236Z" fill="{INK}"/><path d="M262 84V34L284 6L306 34V84Z" fill="{INK}"/><path d="M284 -2V14M278 4H290" stroke="{INK}" stroke-width="3" transform="translate(0 4)"/>'
    b += f'<path d="M276 58V44Q284 34 292 44V58Z" fill="{PAPER}"/><path d="M262 236V176Q284 142 306 176V236Z" fill="{PAPER}"/><path d="M258 236V174Q284 136 310 174V236" fill="none" stroke="{RED}" stroke-width="3"/>'
    b += "".join(f'<path d="M{238 + i * 4} {112 + i * 9}H{256}" stroke="#4a433b" stroke-width="1.4"/><path d="M{312} {112 + i * 9}H{330 - i}" stroke="#4a433b" stroke-width="1.4"/>' for i in range(5))
    b += f'<path d="M0 236H640V300H0Z" fill="{INK}"/><path d="M0 242H640" stroke="{PAPER}" stroke-width="1.2" stroke-dasharray="14 7"/>'
    # official with sash and paper
    sash = f'<path d="M-9 -70L8 -34L12 -38L-4 -73Z" fill="{RED}"/><path d="M8 -64L34 -58L33 -52L7 -56Z" fill="#4c4339"/><path d="M31 -76H49V-47H31Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M35 -70h10M35 -64h10M35 -58h7" stroke="{RED}" stroke-width="1.6"/>'
    b += person(158, 258, 128, "#5b5147", hat=BICORNE, extra=sash)
    refuse = f'<path d="M-8 -64L-30 -72L-32 -66L-10 -54Z" fill="{INK}"/><path d="M-30 -75l-7 -5M-32 -71l-9 0M-32 -67l-7 4" stroke="{INK}" stroke-width="2.6"/><path d="M0 -58V-42M-5 -53H5" stroke="{PAPER}" stroke-width="2.6"/>'
    b += person(284, 252, 98, INK, hat=SQUARE, extra=refuse, robe=True)
    arms = f'<path d="M-12 -60Q0 -48 13 -58L12 -50Q0 -42 -12 -52Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>'
    for px, h, coat, hat, robe in ((398, 116, "#6d6257", CAP, False), (440, 110, "#8b2d26", BONNET, True), (482, 122, "#3f3830", CAP, False), (524, 106, "#7a6e60", BONNET, True), (562, 116, "#54493f", CAP, False), (600, 110, "#8b2d26", CAP, False)):
        b += person(px, 258, h, coat, hat=hat, extra=arms, robe=robe, flip=True)
    b += f'<path d="M14 44H206V92H168L158 108L150 92H14Z" fill="#fff" stroke="{INK}" stroke-width="2"/>' + text(110, 63, "“Swear loyalty to the", 15) + text(110, 82, "nation and its laws.”", 15)
    b += f'<path d="M392 44H626V92H470L452 116L448 92H392Z" fill="#fff" stroke="{INK}" stroke-width="2"/>' + text(509, 63, "“He baptised our children.", 15) + text(509, 82, "Leave our priest alone.”", 15)
    b += "".join(text(px, 285, w, 15, fill=PAPER) for px, w in ((158, "official from the town"), (300, "village priest"), (500, "the people of the village")))
    save("oath", 640, 300, b)


def circle():
    b = ""
    boxes = [(320, 40, "Danger", "foreign armies, civil war,", "rising bread prices"), (520, 150, "Fear of traitors", "“Someone must be", "helping the enemy.”"),
             (320, 260, "Harsher laws", "easier arrests,", "fewer rights in court"), (120, 150, "More enemies", "people who felt safe before", "turn against Paris")]
    arrows = ["M428 44Q500 50 520 98", "M520 204Q500 252 428 262", "M212 262Q140 252 120 204", "M120 98Q140 50 212 44"]
    heads = [(520, 98, 80), (428, 262, 176), (120, 204, -98), (212, 44, -4)]
    for d, (hx, hy, turn) in zip(arrows, heads):
        b += f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="7"/><path d="M13 0L-7 -12V12Z" fill="{RED}" transform="translate({hx} {hy}) rotate({turn})"/>'
    for n, (cx, cy, title, one, two) in enumerate(boxes, 1):
        b += f'<rect x="{cx - 98}" y="{cy - 36}" width="196" height="74" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>'
        b += text(cx, cy - 13, f"{n}. {title}", 17, bold=True) + text(cx, cy + 8, one, 14.5) + text(cx, cy + 26, two, 14.5)
    b += f'<g transform="translate(320 150)" fill="{INK}"><path d="M-22 -58H-15V50H-22ZM15 -58H22V50H15ZM-26 -64H26V-56H-26ZM-32 50H32V57H-32Z"/><path d="M-15 -46H15V-22L-15 -34Z" fill="{RED}"/><path d="M-15 20H-7Q0 30 7 20H15V32H-15Z"/></g>'
    save("circle", 640, 300, b)


if __name__ == "__main__":
    votes()
    steps()
    oath()
    circle()
