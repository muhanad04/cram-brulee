"""Drawings for the Arabic example, as plain SVG. Run: python figures.py"""
from pathlib import Path

OUT = Path(__file__).with_name("figures")
D, S, INK, SOFT = "#1f5fa8", "#c8641b", "#26231f", "#8a8378"


def save(name, w, h, body):
    OUT.mkdir(exist_ok=True)
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Notes Arabic, Noto Sans Arabic, sans-serif" '
        f'font-size="15" fill="{INK}">{body}</svg>\n', encoding="utf-8")


def text(x, y, words, fill=INK, size=15, bold=False, anchor="middle"):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" text-anchor="{anchor}"{" font-weight=\"700\"" if bold else ""}>{words}</text>'


def basket(x, y, full):
    dates = "".join(f'<ellipse cx="{x + dx}" cy="{y - 5 - dy}" rx="5.6" ry="3.6" fill="#6b3a1c" transform="rotate({(dx * 7) % 40 - 20} {x + dx} {y - 5 - dy})"/>'
                    for dx, dy in ((-13, 0), (-4, 1), (6, 0), (14, 0), (-8, 6), (1, 7), (10, 6), (-2, 12), (5, 12))) if full else ""
    return f'{dates}<path d="M{x - 21} {y - 4}H{x + 21}L{x + 15} {y + 15}H{x - 15}Z" fill="#d9b87c" stroke="{INK}" stroke-width="1.3"/><path d="M{x - 18} {y + 3}H{x + 18}M{x - 17} {y + 9}H{x + 17}" stroke="{INK}" stroke-width=".8"/>'


def buyer(x, y, coat, woman=False):
    cover = (f'<path d="M{x - 10} {y - 38}Q{x} {y - 66} {x + 10} {y - 38}L{x + 12} {y}H{x - 12}Z" fill="{coat}"/><circle cx="{x}" cy="{y - 47}" r="5.6" fill="#e9c39f"/>' if woman else
             f'<path d="M{x - 9} {y - 38}H{x + 9}L{x + 11} {y}H{x - 11}Z" fill="{coat}" stroke="{INK}" stroke-width="1"/><circle cx="{x}" cy="{y - 47}" r="7.6" fill="#e9c39f"/><path d="M{x - 8} {y - 49}Q{x - 8} {y - 58} {x} {y - 58}T{x + 8} {y - 49}Z" fill="{SOFT}"/>')
    return cover


def stalls():
    b = ""
    cases = [(107, "٣ ريالات", "عجز", "المشترون ٧٠ كيلو والتمر ٣٠", [0], 5, S), (320, "٥ ريالات", "توازن", "المشترون ٥٠ كيلو والتمر ٥٠", [0, 1], 3, INK), (533, "٧ ريالات", "فائض", "المشترون ٣٠ كيلو والتمر ٧٠", [0, 1, 2], 1, D)]
    cases = [(640 - x, *rest) for x, *rest in cases]
    for cx, price, state, note, full, people, colour in cases:
        b += f'<path d="M{cx - 78} 52H{cx + 78}L{cx + 90} 78H{cx - 90}Z" fill="#efe3cc" stroke="{INK}" stroke-width="1.4"/>'
        b += "".join(f'<path d="M{cx - 78 + i * 31.2 + 15.6:.1f} 52h15.6l{(i - 2) * 1.2:.1f} 26h-17Z" fill="#c9a86a" opacity=".8"/>' for i in range(5))
        b += f'<path d="M{cx - 74} 78V176M{cx + 74} 78V176" stroke="{INK}" stroke-width="2.6"/><path d="M{cx - 84} 142H{cx + 84}V176H{cx - 84}Z" fill="#b98a55" stroke="{INK}" stroke-width="1.4"/>'
        b += "".join(basket(cx - 48 + i * 48, 126, i in full) for i in range(3))
        b += f'<rect x="{cx - 40}" y="147" width="80" height="24" fill="#fff" stroke="{INK}"/>' + text(cx, 164, price, size=14, bold=True)
        start = cx - (people - 1) * 15
        b += "".join(buyer(start + i * 30, 238, ["#fff", "#3d3a44", "#e8e2d4", "#5d4a66", "#fff"][i], i in (1, 3)) for i in range(people))
        b += text(cx, 32, state, colour, 20, True) + text(cx, 262, note, size=14)
    b += f'<path d="M20 240H620" stroke="{SOFT}" stroke-width="1"/>'
    save("stalls", 640, 272, b)


def axes(x0, y0, w, h):
    return f'<path d="M{x0} {y0 - h}V{y0}H{x0 + w}" fill="none" stroke="{INK}" stroke-width="1.6"/>' + text(x0, y0 - h - 10, "السعر") + text(x0 + w, y0 + 22, "الكمية", anchor="middle")


def graph():
    x0, y0, w, h = 150, 270, 330, 230
    px, py = lambda q: x0 + q / 100 * w, lambda p: y0 - p / 10 * h
    b = axes(x0, y0, w, h)
    for p, a, c, colour, name in ((7, 30, 70, D, "فائض ٤٠"), (3, 30, 70, S, "عجز ٤٠")):
        b += f'<path d="M{x0} {py(p)}H{px(70)}" stroke="{SOFT}" stroke-width="1" stroke-dasharray="3 4"/><path d="M{px(a)} {py(p)}H{px(c)}" stroke="{colour}" stroke-width="7" opacity=".28"/>'
        b += text(px(50), py(p) + (-9 if p == 7 else 22), name, colour, bold=True) + text(x0 - 16, py(p) + 5, "٧" if p == 7 else "٣")
    b += f'<path d="M{px(8)} {py(9.2)}L{px(92)} {py(.8)}" stroke="{D}" stroke-width="3"/><path d="M{px(8)} {py(.8)}L{px(92)} {py(9.2)}" stroke="{S}" stroke-width="3"/>'
    b += text(px(97), py(.8) - 8, "الطلب", D, 16, True, "start") + text(px(97), py(9.2) + 5, "العرض", S, 16, True, "start")
    b += f'<path d="M{x0} {py(5)}H{px(50)}V{y0}" fill="none" stroke="{SOFT}" stroke-dasharray="3 4"/><circle cx="{px(50)}" cy="{py(5)}" r="6" fill="{INK}"/>'
    b += text(px(50) + 14, py(5) + 5, "التوازن", bold=True, anchor="end" if False else "start") + text(x0 - 16, py(5) + 5, "٥") + text(px(50), y0 + 20, "٥٠")
    save("balance", 640, 300, b)


def shift():
    b = f'<path d="M320 10V262" stroke="{SOFT}" stroke-dasharray="2 5"/>'
    arrow = lambda x1, y1, x2, y2, turn: f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{INK}" stroke-width="2.6"/><path d="M9 0L-5 -7V7Z" fill="{INK}" transform="translate({x2} {y2}) rotate({turn})"/>'
    x0, y0 = 376, 236
    b += text(490, 18, "تغيّر سعر التمر نفسه", bold=True) + axes(x0, y0, 210, 165)
    b += f'<path d="M{x0 + 22} {y0 - 150}L{x0 + 190} {y0 - 18}" stroke="{D}" stroke-width="3"/><circle cx="{x0 + 60}" cy="{y0 - 120}" r="6" fill="{D}"/><circle cx="{x0 + 146}" cy="{y0 - 52.5}" r="6" fill="{D}"/>'
    b += arrow(x0 + 82, y0 - 122, x0 + 146, y0 - 72, 38) + text(x0 + 132, y0 - 122, "نتحرك على الخط", anchor="middle")
    x0 = 56
    b += text(170, 18, "تغيّر شيء غير السعر", bold=True) + axes(x0, y0, 210, 165)
    b += f'<path d="M{x0 + 16} {y0 - 132}L{x0 + 140} {y0 - 18}" stroke="{D}" stroke-width="3" opacity=".4"/><path d="M{x0 + 72} {y0 - 142}L{x0 + 200} {y0 - 24}" stroke="{D}" stroke-width="3"/>'
    b += arrow(x0 + 84, y0 - 64, x0 + 122, y0 - 64, 0) + text(x0 + 168, y0 - 122, "ينتقل الخط كله")
    save("shift", 640, 268, b)


def rain():
    x0, y0, w, h = 150, 236, 330, 200
    px, py = lambda q: x0 + q / 100 * w, lambda p: y0 - p / 10 * h
    line = lambda q1, p1, q2, p2, colour, extra="": f'<path d="M{px(q1)} {py(p1)}L{px(q2)} {py(p2)}" stroke="{colour}" stroke-width="3" {extra}/>'
    b = axes(x0, y0, w, h) + line(8, 9.2, 92, .8, D) + line(8, .8, 92, 9.2, S, 'opacity=".35"') + line(2, 2.2, 75, 9.5, S)
    for q, p, label, mark in ((50, 5, "٥", "٥٠"), (40, 6, "٦", "٤٠")):
        b += f'<path d="M{x0} {py(p)}H{px(q)}V{y0}" fill="none" stroke="{SOFT}" stroke-dasharray="3 4"/><circle cx="{px(q)}" cy="{py(p)}" r="6" fill="{INK if q == 40 else SOFT}"/>'
        b += text(x0 - 16, py(p) + 5, label) + text(px(q), y0 + 20, mark)
    b += f'<path d="M{px(80)} {py(8)}H{px(66)}" stroke="{INK}" stroke-width="2.6"/><path d="M-9 0L5 -7V7Z" fill="{INK}" transform="translate({px(65)} {py(8)})"/>'
    b += text(px(97), py(.8) - 6, "الطلب", D, 16, True, "start") + text(px(97), py(9.2) + 8, "العرض قبل المطر", S, 15, False, "start") + text(px(70), py(9.7) - 2, "بعد المطر", S, 16, True, "end")
    save("rain", 640, 264, b)


if __name__ == "__main__":
    rain()
    stalls()
    graph()
    shift()
