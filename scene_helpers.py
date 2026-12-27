"""Small hand-drawn touches for the ramen kitchen: atmosphere only, no lettering."""

import math



def steam_curl(draw, x, y, height=90, sway=14, colour=(255, 252, 246), width=7):
    """Draw one wavy ribbon of steam rising from (x, y)."""
    points = []
    steps = max(6, height // 10)
    for step in range(steps + 1):
        t = step / steps
        points.append((x + sway * math.sin(t * math.pi * 1.6), y - height * t))
    draw.line(points, fill=colour, width=width, joint="curve")
    return points[-1]


def steam_row(draw, xs, y, **kwargs):
    """Raise a curl of steam above each x position in xs."""
    return [steam_curl(draw, x, y, **kwargs) for x in xs]


def sparkle(draw, cx, cy, radius=12, colour=(255, 236, 170)):
    """Four-point glint, the kind that pops off a ladle or a broth sheen."""
    draw.polygon(
        [(cx, cy - radius), (cx + radius // 3, cy), (cx, cy + radius),
         (cx - radius // 3, cy)],
        fill=colour,
    )
    draw.polygon(
        [(cx - radius, cy), (cx, cy - radius // 3), (cx + radius, cy),
         (cx, cy + radius // 3)],
        fill=colour,
    )


def soft_shadow(draw, box, colour=(196, 160, 120)):
    """Flat ellipse used as a grounding shadow under bowls and pots."""
    draw.ellipse(box, fill=colour)


def scalloped_edge(draw, x0, x1, y, radius=16, colour=(214, 84, 92)):
    """Row of half-circles, handy for a noren curtain hem."""
    x = x0
    while x < x1:
        draw.pieslice([x, y - radius, x + 2 * radius, y + radius],
                      0, 180, fill=colour)
        x += 2 * radius


def add_kitchen_glow(image):
    """Warm glints and extra steam so the finished frame feels alive."""
    from PIL import ImageDraw
    draw = ImageDraw.Draw(image)
    steam_row(draw, (150, 520, 860), 800, height=64, sway=10, width=6)
    for cx, cy, r in ((120, 150, 14), (905, 120, 11), (700, 210, 9)):
        sparkle(draw, cx, cy, radius=r)
    return image
