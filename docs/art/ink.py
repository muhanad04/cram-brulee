"""Small drawing helpers that make vector shapes look inked by hand.

Shapes are shapely polygons, so shadows, highlights and hatching can be cut to fit them.
Outlines come from perfect-freehand, which gives each line a changing thickness.
"""
from __future__ import annotations

import io
import math
import random
from pathlib import Path

import numpy as np
import resvg_py
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from perfect_freehand import get_stroke
from PIL import Image, ImageDraw, ImageFilter
from shapely import affinity
from shapely.geometry import LineString, MultiPolygon, Point, Polygon
from shapely.ops import unary_union
from svgelements import Path as SvgPath

INK = "#2a1512"
CREAM = "#fff3dc"
CUSTARD = "#ffd66b"
CARAMEL = "#dd7a26"
BURNT = "#a3430f"
BERRY = "#d8455a"
TEAL = "#1d5a63"
NIGHT = "#123038"
MINT = "#a5d6c1"
STEEL = "#dbe4e4"

rng = random.Random(7)


# ------------------------------------------------------------------ geometry


def sample(d: str, step: float = 4) -> list[list[tuple[float, float]]]:
    """Points along each subpath of an SVG path."""
    out = []
    for sub in SvgPath(d).as_subpaths():
        path = SvgPath(sub)
        count = max(8, int(path.length(error=1e-3) / step))
        out.append([(float(p[0]), float(p[1])) for p in path.npoint(np.linspace(0, 1, count + 1))])
    return out


def wobble(points, amount: float = 1.1, wave: float = 70):
    """Push points off their line a little, slowly, the way a hand does."""
    a, b, c, e = (rng.uniform(0, math.tau) for _ in range(4))
    out, run, last = [], 0.0, points[0]
    closed = math.dist(points[0], points[-1]) < 1e-6
    total = sum(math.dist(p, q) for p, q in zip(points, points[1:])) or 1
    turns = max(1, round(total / wave))
    for x, y in points:
        run += math.dist((x, y), last)
        last = (x, y)
        t = run / total * math.tau * turns
        out.append((x + amount * (math.sin(t + a) + 0.5 * math.sin(2 * t + b)), y + amount * (math.sin(t + c) + 0.5 * math.sin(2 * t + e))))
    if closed:
        out[-1] = out[0]
    return out


def shape(d: str, amount: float = 1.1, wave: float = 90):
    """A filled shape. Later subpaths that lie inside the first one become holes."""
    rings = [Polygon(wobble(points, amount, wave)).buffer(0) for points in sample(d)]
    result = rings[0]
    for ring in rings[1:]:
        result = result.difference(ring) if result.contains(ring.representative_point()) else result.union(ring)
    return result


def ellipse(cx, cy, rx, ry=None):
    ry = ry or rx
    return f"M{cx - rx} {cy}A{rx} {ry} 0 1 1 {cx + rx} {cy}A{rx} {ry} 0 1 1 {cx - rx} {cy}Z"


def polygons(geometry):
    if geometry.is_empty:
        return []
    parts = geometry.geoms if hasattr(geometry, "geoms") else [geometry]
    return [part for part in parts if isinstance(part, Polygon) and part.area > 0.5]


def path_of(geometry) -> str:
    out = []
    for part in polygons(geometry):
        for ring in (part.exterior, *part.interiors):
            out.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in ring.coords[:-1]) + "Z")
    return "".join(out)


# ------------------------------------------------------------------ marks


def fill(geometry, colour: str, opacity: float = 1) -> str:
    extra = f' opacity="{opacity}"' if opacity < 1 else ""
    return f'<path d="{path_of(geometry)}" fill="{colour}" fill-rule="evenodd"{extra}/>'


def line(d_or_points, width: float = 5, colour: str = INK, amount: float = 0.8, taper: float = 0.55, opacity: float = 1) -> str:
    """One pen line, thick in the middle and thinner where the pen lands and lifts."""
    groups = sample(d_or_points) if isinstance(d_or_points, str) else [list(d_or_points)]
    out = []
    for points in groups:
        points = wobble(points, amount)
        closed = math.dist(points[0], points[-1]) < 1e-6
        phase, count = rng.uniform(0, math.tau), len(points)
        pressed = []
        for i, (x, y) in enumerate(points):
            t = i / max(1, count - 1)
            press = 0.5 + 0.13 * math.sin(t * math.tau * 1.5 + phase)
            if not closed:
                press *= 1 - taper * (1 - min(1, 4 * min(t, 1 - t)))
            pressed.append((x, y, press))
        if closed:
            pressed += pressed[1:4]
        edge = get_stroke(pressed, size=width * 1.35, thinning=0.62, smoothing=0.5, streamline=0.15, simulate_pressure=False, last=True)
        if len(edge) > 2:
            out.append("M" + "L".join(f"{p[0]:.1f} {p[1]:.1f}" for p in edge) + "Z")
    extra = f' opacity="{opacity}"' if opacity < 1 else ""
    return f'<path d="{"".join(out)}" fill="{colour}" fill-rule="nonzero"{extra}/>'


def outline(geometry, width: float = 5, colour: str = INK) -> str:
    rings = [ring for part in polygons(geometry) for ring in (part.exterior, *part.interiors)]
    return "".join(line(list(ring.coords), width, colour, amount=0.25) for ring in rings)


def hatch(region, gap: float = 8, angle: float = 60, width: float = 2, colour: str = INK, opacity: float = 0.55) -> str:
    """Short parallel pen lines, cut to a region."""
    if region.is_empty:
        return ""
    centre, reach = region.centroid, max(region.bounds[2] - region.bounds[0], region.bounds[3] - region.bounds[1])
    out, offset = [], -reach
    while offset < reach:
        y = centre.y + offset + rng.uniform(-1, 1) * gap * 0.18
        ray = affinity.rotate(LineString([(centre.x - reach, y), (centre.x + reach, y)]), angle, origin=centre)
        cut = ray.intersection(region)
        for piece in getattr(cut, "geoms", [cut]):
            if isinstance(piece, LineString) and piece.length > 5:
                start, end = rng.uniform(0, 0.08), rng.uniform(0.9, 1)
                points = [piece.interpolate(start + (end - start) * i / 7, normalized=True) for i in range(8)]
                out.append(line([(p.x, p.y) for p in points], width, colour, amount=0.4, taper=0.9))
        offset += gap
    return f'<g opacity="{opacity}">{"".join(out)}</g>'


def solid(d_or_shape, colour, width=5, shade=None, light=None, depth=(7, 9), hatching=True, gap=8, ink=INK) -> str:
    """A finished object: colour, a shadow on the lower right, hatching in it, a highlight and an outline."""
    body = shape(d_or_shape) if isinstance(d_or_shape, str) else d_or_shape
    out = [fill(body, colour)]
    dx, dy = depth
    if shade:
        shadow = body.difference(affinity.translate(body, -dx, -dy)).intersection(body)
        out.append(fill(shadow, shade))
        if hatching:
            wide = body.difference(affinity.translate(body, -dx * 1.8, -dy * 1.8)).intersection(body)
            out.append(hatch(wide, gap, 58, 1.7, ink, 0.4))
    if light:
        inner = body.buffer(-width * 0.9)
        glow = inner.difference(affinity.translate(inner, dx * 0.55, dy * 0.55))
        out.append(fill(glow, light))
    if width:
        out.append(outline(body, width, ink))
    return "".join(out)


def group(content: str, x=0, y=0, scale=1.0, turn=0.0, about=(0, 0)) -> str:
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({scale}) translate({-about[0]} {-about[1]})">{content}</g>'


# ------------------------------------------------------------------ letters


class Letters:
    """Outlines of a font, one shape per letter, so each letter can be tilted and painted."""

    def __init__(self, path: Path):
        self.font = TTFont(path)
        self.glyphs, self.cmap = self.font.getGlyphSet(), self.font.getBestCmap()
        self.unit = self.font["head"].unitsPerEm

    def glyph(self, char: str, size: float):
        pen = SVGPathPen(self.glyphs)
        name = self.cmap[ord(char)]
        self.glyphs[name].draw(pen)
        scale, body = size / self.unit, None
        if pen.getCommands():
            for points in sample(pen.getCommands(), 14):
                ring = Polygon(points).buffer(0)
                body = ring if body is None else body.symmetric_difference(ring)
            body = affinity.scale(body, scale, -scale, origin=(0, 0))
        return body, self.font["hmtx"][name][0] * scale

    def word(self, text: str, size: float, x=0.0, y=0.0, jitter=0.0, tight=0.0, bend=0.0):
        """Shapes for each letter. `bend` lifts the middle of the word."""
        placed, cursor = [], 0.0
        widths = [self.glyph(char, size)[1] for char in text]
        total = sum(widths) + tight * len(text)
        for char in text:
            body, advance = self.glyph(char, size)
            if body is not None:
                middle = (cursor + advance / 2) / total * 2 - 1
                body = affinity.rotate(body, middle * bend * 0.12 + rng.uniform(-jitter, jitter), origin=(advance / 2, -size * 0.3))
                placed.append(affinity.translate(body, x + cursor, y - bend * (1 - middle * middle) + rng.uniform(-jitter, jitter)))
            cursor += advance + tight
        return placed, total


def write(letters: Letters, text: str, size: float, x: float, y: float, colour=INK, anchor="start", jitter=0.8, opacity=1) -> str:
    placed, total = letters.word(text, size, 0, 0, jitter)
    shift = {"start": 0, "middle": -total / 2, "end": -total}[anchor]
    return fill(affinity.translate(MultiPolygon([p for g in placed for p in polygons(g)]), x + shift, y), colour, opacity)


# ------------------------------------------------------------------ paper


def picture(content: str, width: int, height: int, zoom: float = 2, grain: float = 0.05, corner: int = 0, back: str | None = None) -> Image.Image:
    ground = f'<rect width="{width}" height="{height}" fill="{back}"/>' if back else ""
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">{ground}{content}</svg>'
    image = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg, zoom=zoom)))).convert("RGBA")
    if grain:
        image = print_grain(image, grain)
    if corner:
        mask = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}"><rect width="{width}" height="{height}" rx="{corner}" fill="#fff"/></svg>'
        alpha = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=mask, zoom=zoom)))).convert("RGBA").getchannel("A")
        image.putalpha(alpha)
    return image


def print_grain(image: Image.Image, amount: float) -> Image.Image:
    """The uneven ink of a small print shop: soft blotches, fine speckle and a few bare dots."""
    noise = np.random.default_rng(3)
    pixels = np.asarray(image).astype(np.float32)
    height, width = pixels.shape[:2]

    def cloud(cell):
        small = noise.random((height // cell + 2, width // cell + 2)).astype(np.float32)
        return np.asarray(Image.fromarray(small).resize((width, height), Image.BICUBIC)) - 0.5

    texture = 1 + amount * (0.9 * cloud(90) + 0.8 * cloud(9) + 1.1 * cloud(2))
    bare = (noise.random((height, width)) > 0.9985)[..., None]
    pixels[..., :3] = np.clip(pixels[..., :3] * texture[..., None], 0, 255)
    pixels[..., :3] = np.where(bare, pixels[..., :3] * 0.86 + 255 * 0.14, pixels[..., :3])
    return Image.fromarray(pixels.astype(np.uint8), "RGBA")


def sticker(content: str, width: int, height: int, edge: float = 9, zoom: float = 2) -> Image.Image:
    """A drawing with a cream edge around it, so it stands on a white page and on a black one."""
    art = picture(content, width, height, zoom)
    solid_part = art.getchannel("A").point(lambda value: 255 if value > 200 else 0)
    # a blurred copy, cut at a low level, is the same outline a few units further out
    border = solid_part.filter(ImageFilter.GaussianBlur(edge * zoom * 0.62)).point(lambda value: 255 if value > 12 else 0)
    outside = border.copy()
    ImageDraw.floodfill(outside, (0, 0), 128)
    border = outside.point(lambda value: 0 if value == 128 else 255).filter(ImageFilter.GaussianBlur(zoom * 0.5))
    base = Image.new("RGBA", art.size)
    dark, paper = Image.new("RGBA", art.size, INK), Image.new("RGBA", art.size, CREAM)
    dark.putalpha(border.point(lambda value: int(value * 0.3)))
    paper.putalpha(border)
    base.alpha_composite(dark, (round(2 * zoom), round(3 * zoom)))
    base.alpha_composite(paper)
    base.alpha_composite(art)
    return base


__all__ = [name for name in dir() if not name.startswith("_")]
