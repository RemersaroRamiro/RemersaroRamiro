"""Generate the profile banner in dark and light themes.

Usage: python scripts/gen_banner.py assets
"""
import sys
from pathlib import Path

THEMES = {
    "dark": dict(bg="#0d1117", grid="#21262d", text="#e6edf3", muted="#8b949e",
                 edge="#30363d", teal="#3fb9a6", amber="#f0a63a"),
    "light": dict(bg="#ffffff", grid="#e6e9ed", text="#1f2328", muted="#59636e",
                  edge="#d0d7de", teal="#0f7a6a", amber="#b4610b"),
}

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

W, H = 1280, 400

# Abstract network on the right: amber nodes are people and areas,
# teal nodes are the systems that connect them.
NODES = {
    "a": (790, 110, "amber", 9), "b": (900, 70, "teal", 7), "c": (1010, 130, "amber", 11),
    "d": (1150, 90, "teal", 7), "e": (860, 210, "teal", 12), "f": (980, 250, "amber", 8),
    "g": (1110, 210, "teal", 9), "h": (1200, 290, "amber", 8), "i": (780, 300, "amber", 7),
    "j": (920, 330, "teal", 7), "k": (1060, 330, "amber", 10),
}
EDGES = ["ab", "bc", "cd", "ae", "be", "ce", "cg", "dg", "ef", "fg", "gh", "ei",
         "ij", "jf", "fk", "kg", "kh", "jk"]


def banner(t: dict) -> str:
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="Ramiro Remersaro. Soluciones tecnológicas para lo que haga falta.">',
        f'<rect width="{W}" height="{H}" rx="16" fill="{t["bg"]}"/>',
    ]
    dots = [f'<circle cx="{x}" cy="{y}" r="1.4"/>'
            for x in range(720, W - 30, 28) for y in range(36, H - 30, 28)]
    parts.append(f'<g fill="{t["grid"]}">{"".join(dots)}</g>')

    lines = []
    for a, b in EDGES:
        x1, y1, *_ = NODES[a]
        x2, y2, *_ = NODES[b]
        lines.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')
    parts.append(f'<g stroke="{t["edge"]}" stroke-width="2">{"".join(lines)}</g>')
    for x, y, color, r in NODES.values():
        parts.append(f'<circle cx="{x}" cy="{y}" r="{r + 6}" fill="{t[color]}" fill-opacity="0.18"/>'
                     f'<circle cx="{x}" cy="{y}" r="{r}" fill="{t[color]}"/>')

    parts += [
        f'<text x="64" y="120" font-family="{MONO}" font-size="20" fill="{t["muted"]}" letter-spacing="1">'
        f'~/innovación-tecnológica</text>',
        f'<text x="62" y="200" font-family="{SANS}" font-size="68" font-weight="700" fill="{t["text"]}" '
        f'letter-spacing="-1.5">Ramiro Remersaro</text>',
        f'<text x="64" y="250" font-family="{SANS}" font-size="28" fill="{t["muted"]}">'
        f'Soluciones tecnológicas para lo que haga falta</text>',
        f'<text x="64" y="310" font-family="{MONO}" font-size="20">'
        f'<tspan fill="{t["amber"]}">Loginter</tspan><tspan fill="{t["muted"]}">  ·  </tspan>'
        f'<tspan fill="{t["teal"]}">UTN FRBA</tspan></text>',
        "</svg>",
    ]
    return "\n".join(parts) + "\n"


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, theme in THEMES.items():
        (out / f"profile-{name}.svg").write_text(banner(theme), encoding="utf-8")
        print("wrote", out / f"profile-{name}.svg")
