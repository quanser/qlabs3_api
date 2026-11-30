"""Build an animated version of T_LogoBlack.svg.

Storyboard:
  1. Three circles appear in a row.
  2. The last circle sprouts two smaller circles.
  3. All five circles move into their final logo positions and the connector
     lines draw between them.
  4. The Q ring is revealed with a clockwise sweep.
  5. "INTERACTIVE LABS" slides out to the right from behind the Q.

Usage: python build_anim.py <in.svg> <out.svg>
"""
import re
import sys

src, dst = sys.argv[1], sys.argv[2]
svg = open(src, encoding="utf-8").read()

TAG = re.compile(r"<(/?)([A-Za-z][\w:.-]*)[^>]*?(/?)>")


def span(text, elem_id):
    """Return (start, end) of the element with the given id."""
    i = text.index(f'id="{elem_id}"')
    start = text.rindex("<", 0, i)
    depth = 0
    for m in TAG.finditer(text, start):
        closing, _, selfclose = m.groups()
        if closing:
            depth -= 1
        elif not selfclose:
            depth += 1
        if depth == 0:
            return start, m.end()
    raise ValueError(elem_id)


# All coordinates below are in the local space of group g41 / g89
# (global SVG units minus g89's translate(1244.6288, -413.2947)).
OX, OY = 1244.6288, -413.2947

# Final orb centres.
FINAL = {
    "a": (-1233.03, 439.83),     # top-left, large
    "b": (-1193.11, 441.15),     # top-right, small
    "c": (-1214.06, 456.65),     # centre, large
    "d": (-1230.8704, 456.9267),  # small left node
    "e": (-1199.9165, 456.9952),  # small pink node
}
Q_CENTER = (-1188.63, 449.29)

# Opening row: three circles centred on the Q.
GAP = 18.0
START = {
    "a": (Q_CENTER[0] - GAP, Q_CENTER[1]),
    "b": (Q_CENTER[0], Q_CENTER[1]),
    "c": (Q_CENTER[0] + GAP, Q_CENTER[1]),
}
# Where the sprouted circles sit before everything rearranges.
SPROUT = {
    "d": (START["c"][0] + 9.5, START["c"][1] - 8.0),
    "e": (START["c"][0] + 9.5, START["c"][1] + 8.0),
}

# --- timeline (seconds) ------------------------------------------------------
POP_AT = {"a": 0.0, "b": 0.18, "c": 0.36}
SPROUT_AT, SPROUT_DUR = 0.5, 0.6
MOVE_AT, MOVE_DUR = 0.8, 0.3
MOVE_STAGGER = {"a": 0.0, "b": 0.06, "c": 0.12, "d": 0.18, "e": 0.24}
DRAW = {"ab": (1.15, 0.40), "bc": (1.15, 0.35), "dc": (1.15, 0.30), "ce": (1.15, 0.30)}
TEXT_DUR = 0.9
TEXT_SLIDE = 175.0  # how far the text travels (user units)

# Q reveal: two clockwise sweeps (angles in degrees, 0 = 3 o'clock, clockwise).
SWEEP_EASE = (0.4, 0.0, 0.6, 1.0)
# Sweep 1: main ring + bottom swoosh, around the ring's centre, starting
# above the circles (the gap on the left of the Q, so no visible seam).
RING_CENTER = (55.0 - OX, 35.5 - OY)
RING_START, RING_AT, RING_DUR = 200.0, 1.5, 0.8
# Sweep 2: the lower loop of the Q, around the loop's own centre, starting where
# the loop meets the main ring, just before sweep 1 reaches that point.
LOOP_CENTER = (74.65 - OX, 57.67 - OY)
LOOP_START, LOOP_DUR = 160.0, 0.5
LOOP_TRIGGER = 1.0  # ring-sweep angle (deg) at which the loop sweep begins


def bezier_time_for_progress(target, p1x, p1y, p2x, p2y):
    """Time fraction at which a CSS cubic-bezier easing reaches `target` progress."""
    def bez(t, a, b):
        return 3 * a * t * (1 - t) ** 2 + 3 * b * t * t * (1 - t) + t ** 3

    lo, hi = 0.0, 1.0
    for _ in range(60):  # progress is monotonic in t
        mid = (lo + hi) / 2
        if bez(mid, p1y, p2y) < target:
            lo = mid
        else:
            hi = mid
    t = lo
    # Convert curve parameter t into the time fraction x(t).
    return bez(t, p1x, p2x)


DASH = 1.05  # dash slightly longer than the circle so no seam remains
ring_progress = ((LOOP_TRIGGER - RING_START) % 360) / (360 * DASH)
LOOP_AT = RING_AT + RING_DUR * bezier_time_for_progress(ring_progress, *SWEEP_EASE)
Q_END = max(RING_AT + RING_DUR, LOOP_AT + LOOP_DUR)
TEXT_AT = Q_END - 0.25

EASE_IO = "cubic-bezier(.65,0,.35,1)"
EASE_OUT = "cubic-bezier(.2,.8,.3,1)"


def wrap_orb(text, first_id, last_id, name):
    cx, cy = FINAL[name]
    s, _ = span(text, first_id)
    _, e = span(text, last_id)
    inner = text[s:e]
    wrapped = (
        f'<g transform="translate({cx} {cy})"><g class="mv mv-{name}">'
        f'<g class="pop pop-{name}"><g transform="translate({-cx} {-cy})">'
        f"{inner}</g></g></g></g>"
    )
    return text[:s] + wrapped + text[e:]


# Remove drop shadows: the blurred shadow image under each orb, and the
# shadow filter on the connector-line group.
for shadow_id in ("g41-4-0-0-1-9", "g41-4-0-2-8-7", "g41-4-0-0-4-3-2"):
    s, e = span(svg, shadow_id)
    svg = svg[:s] + svg[e:]
svg = svg.replace('style="filter:url(#filter92-2-1-2)"', "", 1)

svg = wrap_orb(svg, "g78-9-35", "g78-9-35", "a")
svg = wrap_orb(svg, "path42-2-5-7-61", "path42-2-5-7-61", "c")
svg = wrap_orb(svg, "g78-1-6-54", "g78-1-6-54", "b")

# Connector lines: drop the marker dots and make them drawable.
LINES = {
    "path16-7-7-78": "ab",
    "path20-2-8-9": "bc",
    "path77-7-2-1": "dc",
    "path18-4-8-82": "ce",
}
for lid, name in LINES.items():
    s, e = span(svg, lid)
    el = svg[s:e]
    el = re.sub(r";?marker-(start|mid|end):url\(#[^)]*\)", "", el)
    el = el.replace("stroke-dasharray:none;", "")
    el = el.replace("<path", f'<path pathLength="1" class="line line-{name}"', 1)
    svg = svg[:s] + el + svg[e:]

# The two small nodes (formerly line markers) become real circles that can move.
NODE_R = 2.65


def node(name, fill):
    cx, cy = FINAL[name]
    return (
        f'<g transform="translate({cx} {cy})">'
        f'<g class="mv mv-{name}"><circle r="{NODE_R}" fill="{fill}"/></g></g>'
    )


_, e = span(svg, "g77-8-3-3")
svg = svg[:e] + node("d", "#e12527") + node("e", "#e18e8f") + svg[e:]

# Q: ring (path28) and bottom swoosh (path26) share the ring sweep; the lower
# loop (path24) gets its own sweep.
for pid, mid in (("path26-8", "ring"), ("path24-8-0-4-8-1", "loop"), ("path28-6-1-4-84", "ring")):
    s, e = span(svg, pid)
    svg = svg[:s] + f'<g mask="url(#sweep-{mid})">' + svg[s:e] + "</g>" + svg[e:]


def sweep_mask(name, center, start_deg, r, width):
    cx, cy = center
    return (
        f'<mask id="sweep-{name}" maskUnits="userSpaceOnUse" x="-1400" y="300" '
        'width="400" height="300">'
        f'<circle class="sweep sweep-{name}" cx="{cx}" cy="{cy}" r="{r}" fill="none" '
        f'stroke="#fff" stroke-width="{width}" pathLength="1" '
        f'transform="rotate({start_deg} {cx} {cy})"/></mask>'
    )


mask = sweep_mask("ring", RING_CENTER, RING_START, 29, 60) + sweep_mask(
    "loop", LOOP_CENTER, LOOP_START, 12, 26
)

# Text: slides right from behind the Q, clipped at the Q's right edge.
CLIP_X = 91.5 - OX
clip = (
    '<clipPath id="text-clip" clipPathUnits="userSpaceOnUse">'
    f'<rect x="{CLIP_X}" y="300" width="600" height="300"/></clipPath>'
)
s, e = span(svg, "g61-2-7-4-4")
svg = (
    svg[:s]
    + '<g clip-path="url(#text-clip)"><g class="slide">'
    + svg[s:e]
    + "</g></g>"
    + svg[e:]
)

# --- CSS ---------------------------------------------------------------------
css = [
    "@keyframes pop{0%{transform:scale(0);opacity:0}"
    "55%{transform:scale(1.15);opacity:1}78%{transform:scale(0.95)}"
    "100%{transform:scale(1);opacity:1}}",
    "@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}",
    # Dash slightly longer than the circle (no seam when done) and a long gap
    # (no sliver before it starts).
    f"@keyframes sweep{{from{{stroke-dashoffset:{DASH}}}to{{stroke-dashoffset:0}}}}",
    f"@keyframes slide{{from{{transform:translate({-TEXT_SLIDE}px,0)}}"
    "to{transform:translate(0,0)}}",
    ".pop{animation:pop 0.55s cubic-bezier(.3,.7,.4,1) both}",
    ".line{stroke-dasharray:1 1;animation:draw 0.4s ease-in-out both}",
    f".sweep{{stroke-dasharray:{DASH} 2;animation:sweep 1s "
    f"cubic-bezier({','.join(map(str, SWEEP_EASE))}) both}}",
    f".sweep-ring{{animation-delay:{RING_AT}s;animation-duration:{RING_DUR}s}}",
    f".sweep-loop{{animation-delay:{LOOP_AT:.3f}s;animation-duration:{LOOP_DUR}s}}",
    f".slide{{animation:slide {TEXT_DUR}s {EASE_OUT} {TEXT_AT:.2f}s both}}",
]
for n, t in POP_AT.items():
    css.append(f".pop-{n}{{animation-delay:{t}s}}")
for n, (t, d) in DRAW.items():
    css.append(f".line-{n}{{animation-delay:{t}s;animation-duration:{d}s}}")


def tr(p, final, s=1):
    return f"transform:translate({p[0] - final[0]:.3f}px,{p[1] - final[1]:.3f}px) scale({s})"


# Big orbs: hold in the row, then travel to their final spots.
for n in ("a", "b", "c"):
    f = FINAL[n]
    css.append(
        f"@keyframes mv-{n}{{from{{{tr(START[n], f)}}}to{{transform:translate(0,0)}}}}"
    )
    css.append(
        f".mv-{n}{{animation:mv-{n} {MOVE_DUR}s {EASE_IO} "
        f"{MOVE_AT + MOVE_STAGGER[n]}s both}}"
    )

# Sprouted nodes: grow out of circle C, hold, then travel to their final spots.
for n in ("d", "e"):
    f = FINAL[n]
    t0 = SPROUT_AT
    total = (MOVE_AT + MOVE_STAGGER[n] + MOVE_DUR) - t0
    p_sprout = SPROUT_DUR / total * 100
    p_move = (MOVE_AT + MOVE_STAGGER[n] - t0) / total * 100
    css.append(
        f"@keyframes mv-{n}{{"
        f"0%{{{tr(START['c'], f, 0)};animation-timing-function:{EASE_OUT}}}"
        f"{p_sprout:.2f}%{{{tr(SPROUT[n], f)}}}"
        f"{p_move:.2f}%{{{tr(SPROUT[n], f)};animation-timing-function:{EASE_IO}}}"
        "100%{transform:translate(0,0) scale(1)}}"
    )
    css.append(f".mv-{n}{{animation:mv-{n} {total:.3f}s linear {t0}s both}}")

style = '<style id="logo-motion">' + "".join(css) + "</style>"
svg = svg.replace("</defs>", mask + clip + style + "</defs>", 1)

open(dst, "w", encoding="utf-8").write(svg)
print("wrote", dst)
