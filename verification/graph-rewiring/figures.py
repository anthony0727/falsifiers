"""Draw the actual seeded edits and a small illustration of the two lifts."""

from fractions import Fraction as F
from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx
import sympy as sp

from audit import X, inspect
from curvature import replay
from twins import edges, signs

HERE = Path(__file__).parent


def edits():
    fig = plt.figure(figsize=(9.4, 10.4))
    fig.text(
        0.5, 0.956, "What can one edge change?", fontsize=20, weight="bold", ha="center"
    )
    for x, title in zip([0.25, 0.75], ["Before", "After SDRF · seed 0"]):
        fig.text(x, 0.91, title, fontsize=13, weight="bold", ha="center")
    layouts = {
        16: [(-0.62, 0.61), (0.62, 0.61), (0.62, -0.61), (-0.62, -0.61)],
        166: [
            (-0.41, 0.61),
            (0.87, 0.61),
            (0.87, -0.61),
            (-0.41, -0.61),
            (-1, 0),
            (0.24, 0),
        ],
        991: [
            (0, 0.68),
            (0.65, 0.27),
            (-0.65, 0.27),
            (-0.36, -0.2),
            (-1, -0.66),
            (0.36, -0.2),
            (1, -0.66),
        ],
    }
    for i, (idx, xy) in enumerate(layouts.items()):
        g = nx.graph_atlas(idx)
        h = replay(g)
        (extra,) = set(h.edges) - set(g.edges)
        _, _, old = inspect(g)
        _, s, new = inspect(h)
        y = 0.665 - i * 0.298
        for col, graph in enumerate((g, h)):
            ax = fig.add_axes([0.02 + 0.5 * col, y, 0.46, 0.235])
            nx.draw_networkx(
                graph,
                pos=dict(enumerate(xy)),
                node_size=510,
                font_size=12,
                width=[2.5 if e == extra else 1.15 for e in graph.edges],
                ax=ax,
            )
            ax.set_xlim(-1.25, 1.25)
            ax.set_ylim(-0.86, 0.86)
            ax.axis("off")
        if idx == 16:
            assert extra == (0, 2) and new["h"] == F(3, 5) and new["min_bfc"] == F(5, 6)
            assert (
                sp.expand(
                    s.poly.as_expr() - X * (X - 1) * (X - F(4, 3)) * (X - F(5, 3))
                )
                == 0
            )
            lines = [
                "Square   ·   add 0–2",
                "FoSR Theorem 3 promises rates through 1. The maximum is 3/4.",
            ]
        else:
            if idx == 166:
                assert s.gap == (F(2, 3), F(2, 3)) and s.top == (F(19, 12), F(19, 12))
            assert old["min_bfc"] < 0 < new["min_bfc"] and new["h"] < old["h"]
            lines = [
                f"Atlas {idx}   ·   add {extra[0]}–{extra[1]}",
                (
                    f"Minimum curvature: {old['min_bfc']} → {new['min_bfc']}    ·    "
                    f"Conductance: {old['h']} → {new['h']}    ·    "
                    f"Gap: {float(old['gap']):.3f} → {float(new['gap']):.3f}"
                ),
            ]
        fig.text(0.5, y - 0.007, lines[0], ha="center", fontsize=12, weight="bold")
        fig.text(0.5, y - 0.036, lines[1].replace("-", "−"), ha="center", fontsize=11.3)
    fig.savefig(HERE / "edits.png", dpi=144)
    plt.close(fig)


def lifts():
    p = 5
    fig = plt.figure(figsize=(10, 6.6))
    fig.text(
        0.5,
        0.934,
        "Same local scores, different cuts",
        fontsize=20,
        weight="bold",
        ha="center",
    )
    fig.text(
        0.5,
        0.877,
        "Each dot stands for a five-cycle. Each line stands for five edges.",
        ha="center",
        fontsize=12,
    )
    for i in range(2):
        s, _ = signs(p, bool(i))
        g = nx.Graph()
        g.add_edges_from((u // p, v // p) for u, v in edges(p, s) if u // p != v // p)
        assert len(g) == 20 and g.number_of_edges() == 50
        ax = fig.add_axes([0.01 + 0.5 * i, 0.105, 0.48, 0.69])
        # Stagger the inner rows so sheet-crossing edges miss the labels.
        pos = {
            v: (v % p + [0, 0.25, -0.25, 0][v // p], [4.8, 3.6, 1.2, 0][v // p])
            for v in g
        }
        nx.draw_networkx(g, pos=pos, ax=ax, node_size=345, font_size=10, width=0.85)
        ax.set_xlim(-0.6, 4.6)
        ax.set_ylim(-0.4, 5.2)
        ax.axis("off")
        cut = 5 * nx.cut_size(g, range(10))
        fig.text(
            0.25 + i * 0.5,
            0.809,
            ["One crossed group pair", "Hadamard signs"][i],
            ha="center",
            fontsize=13,
            weight="bold",
        )
        fig.text(
            0.25 + i * 0.5,
            0.05,
            f"{cut} edges between sheets",
            ha="center",
            fontsize=12,
        )
    fig.savefig(HERE / "lifts.png", dpi=144)
    plt.close(fig)


if __name__ == "__main__":
    edits()
    lifts()
