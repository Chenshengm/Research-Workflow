"""橘子海。色值来自随附 CSV，读取色号只需要 Python 标准库。"""

import csv
from pathlib import Path

_DIR = Path(__file__).resolve().parent / "palettes"


def _read(name):
    with (_DIR / name).open(encoding="utf-8-sig", newline="") as stream:
        return tuple(csv.DictReader(stream))


_compact = _read("compact.csv")
_full = _read("full.csv")

BY_NAME = {item["名称"]: item["HEX"] for item in _compact}
TEN = tuple(BY_NAME.values())
FULL = tuple(row["HEX"] for row in _full)
SEA, SUN, EXTRA, EDGES, NEUTRAL, SEQ, DIV = (
    FULL[i:i+5] for i in range(0, 35, 5)
)
INK, SUB, AXIS, LIGHT, WHITE = NEUTRAL
FILLS = TEN[:7]
_paired = dict(zip(EXTRA, EDGES))
LINES = (SEA[4], SUN[4]) + tuple(_paired[c] for c in FILLS[2:])
MARKERS = ("o", "s", "^", "D", "v", "P", "X")


def colormap(kind="sequential"):
    """单向色阶适合强度与计数。双向色阶需要在绘图时指定居中值。"""
    if kind not in ("sequential", "diverging"):
        raise ValueError("kind must be 'sequential' or 'diverging'")
    from matplotlib.colors import LinearSegmentedColormap

    stops = SEQ if kind == "sequential" else DIV
    return LinearSegmentedColormap.from_list("tangerine_" + kind, stops, N=257)
