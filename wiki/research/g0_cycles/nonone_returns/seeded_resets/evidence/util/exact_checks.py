"""Exact controls for corrections and the phase-aware defect coordinate."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
import json

from graphs import component
from outputs import output_path
from seed_ledger import build
from util.order_grammar import edges

H = (73, 101, 143, 103)


def U(s):
    d, L, p, q = s
    return -17 * L + H[p] * 2**d - H[q]


def kick(p, a):
    return 210 if (p, a) == (0, 2) else 126 if (p, a) == (1, 2) else 0


def native(x, a):
    z = 3 * x + 1
    if not (z % 2**a == 0 and z // 2**a % 2):
        raise AssertionError("z % 2 ** a == 0 and z // 2 ** a % 2")
    return z // 2**a


def check_depth_family(n):
    X, Y = (1 + 6 * 16**n, 1 + 24 * 16**n)
    s = (2, -3, 0, 3)
    word = [(2, 2)] * (2 * n) + [(1, 2), (1, 1)]
    for a, b in word:
        X, Y = (native(X, a), native(Y, b))
        new = [(t, aa, bb) for t, aa, bb in edges(s) if (aa, bb) == (a, b)]
        if not len(new) == 1:
            raise AssertionError("len(new) == 1")
        s = new[0][0]
        if not Y == 2 ** s[0] * X + s[1]:
            raise AssertionError("Y == 2 ** s[0] * X + s[1]")
    if not s == (1, -5, 2, 1):
        raise AssertionError("s == (1, -5, 2, 1)")
    if not (X == (7 + 27 * 9**n) // 2 and Y == 2 + 27 * 9**n):
        raise AssertionError("X == (7 + 27 * 9 ** n) // 2 and Y == 2 + 27 * 9 ** n")
    return (n, X, Y)


def main():
    family = [check_depth_family(n) for n in (0, 1, 2, 3, 8, 32, 100)]
    face = (1, -5, 2, 1)
    inv = component(face)
    if not (len(inv) == 8 and all(s[1] < 0 for s in inv)):
        raise AssertionError("len(inv) == 8 and all((s[1] < 0 for s in inv))")
    for d in range(1, 201):
        g = component((d, 1 - 2**d, 0, 3), inside=False)
        if not (len(g) == 6 and all(s[:2] == (d, 1 - 2**d) for s in g)):
            raise AssertionError(
                "len(g) == 6 and all((s[:2] == (d, 1 - 2 ** d) for s in g))"
            )
    s = (5, -553, 0, 0)
    pp = [s]
    for a, b in [(1, 1), (1, 1)]:
        nxt = [t for t, aa, bb in edges(s) if (aa, bb) == (a, b)]
        if not len(nxt) == 1:
            raise AssertionError("len(nxt) == 1")
        s = nxt[0]
        pp.append(s)
    if not pp == [(5, -553, 0, 0), (5, -845, 1, 1), (5, -1283, 2, 2)]:
        raise AssertionError(
            "pp == [(5, -553, 0, 0), (5, -845, 1, 1), (5, -1283, 2, 2)]"
        )
    ceiling = 4 ** pp[0][0]
    if not (-pp[0][1] < ceiling and -pp[1][1] < ceiling <= -pp[2][1]):
        raise AssertionError("553 < 1024 and 845 < 1024 <= 1283")
    if not U(s) == 4 * 3**8:
        raise AssertionError("U(s) == 4 * 3 ** 8")
    if not U(pp[0]) == 16 * 3**6:
        raise AssertionError("U(pp[0]) == 16 * 3 ** 6")
    g = component(s)
    if not all(t[1] < 0 for t in g):
        raise AssertionError("all((t[1] < 0 for t in g))")
    g, _roots, _parent = build(14)
    ne = 0
    for s, es in g.items():
        for t, a, b in es:
            if not 2**b * U(t) == 3 * U(s) + kick(s[2], a) * 2 ** s[0] - kick(s[3], b):
                raise AssertionError(
                    "2 ** b * U(t) == 3 * U(s) + kick(s[2], a) * 2 ** s[0] - kick(s[3], b)"
                )
            if s[1] < 0:
                if not (U(s) > 0 and U(s) % 2 == 0):
                    raise AssertionError("U(s) > 0 and U(s) % 2 == 0")
                if s[0] >= 2 and kick(s[3], b) and not U(s) % 4 == 2:
                    raise AssertionError("U(s) % 4 == 2")
            ne += 1
    if (len(_roots), len(g), ne) != (87264, 162645, 116877):
        raise AssertionError("complete seeded identity domain")
    report = {
        "depth_family": family,
        "first_face_component": sorted(inv),
        "high_precision_face_path": pp,
        "checked_defect_states": len(g),
        "checked_defect_edges": ne,
    }
    output_path("exact_checks.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report), flush=True)


if __name__ == "__main__":
    main()
