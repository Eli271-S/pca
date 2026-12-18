"""Small inline SVG icons used sparingly (benzene ring, flask). No other decorative graphics."""
import math

_BLUE = "#356AE6"
_VIOLET = "#8B78D1"


def benzene(size: int = 54, stroke: str = _BLUE, accent: str = _VIOLET) -> str:
    c, r = size / 2, size * 0.38
    pts = [(c + r * math.cos(math.radians(60 * k - 90)), c + r * math.sin(math.radians(60 * k - 90))) for k in range(6)]
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return (f'<svg viewBox="0 0 {size} {size}" width="{size}" height="{size}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
            f'<polygon points="{poly}" fill="none" stroke="{stroke}" stroke-width="2.2"/>'
            f'<circle cx="{c}" cy="{c}" r="{r * 0.55:.1f}" fill="none" stroke="{accent}" stroke-width="1.8"/></svg>')


def flask(size: int = 54, stroke: str = _BLUE, fill: str = _VIOLET) -> str:
    return (f'<svg viewBox="0 0 54 54" width="{size}" height="{size}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
            f'<path d="M21 6h12M24 6v14L10 44a4 4 0 0 0 3.6 6h26.8A4 4 0 0 0 44 44L30 20V6" fill="none" stroke="{stroke}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<path d="M15 36h24l5 8a4 4 0 0 1-3.6 6H13.6A4 4 0 0 1 10 44z" fill="{fill}" opacity="0.45"/>'
            f'<circle cx="24" cy="42" r="2" fill="#fff"/><circle cx="31" cy="39" r="1.6" fill="#fff"/></svg>')
