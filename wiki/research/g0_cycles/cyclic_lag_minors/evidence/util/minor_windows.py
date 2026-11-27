"""First test, part 2: degree-one/two mixed-lag minors on L2171 and controls.

Theta = det[m_j(x_{r})]_{r in rows, j in cols}; m_j monomial in shifted labels.
For labels x_i = n_i/q (q reduced, prime to 6), Theta = det[m_j(n_r)] / q^{sum deg}.
N(Theta) = core6(det_int) / q^{sum deg}.  Report log2 N.
"""

import json, math, sys
from pathlib import Path
from fractions import Fraction as F
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from arithmetic import cycle, core6, v

WIKI = Path(__file__).resolve().parents[5]
L2171 = json.loads(
    (
        WIKI
        / "theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/evidence/assets/fixture.json"
    ).read_text()
)["word"]


def bareiss(M):
    M = [row[:] for row in M]
    n = len(M)
    sign, prev = (1, 1)
    for k in range(n - 1):
        if M[k][k] == 0:
            p = next((r for r in range(k + 1, n) if M[r][k] != 0), None)
            if p is None:
                return 0
            M[k], M[p] = (M[p], M[k])
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def log2(n):
    n = abs(n)
    b = n.bit_length()
    if b < 1000:
        return math.log2(n)
    return b - 900 + math.log2(n >> b - 900)


FAMILIES = {
    "T1 [1,x0,x1]": [(), (0,), (1,)],
    "T2 [1,x0,x2]": [(), (0,), (2,)],
    "T3 [1,x0,x3]": [(), (0,), (3,)],
    "Q12 [1,x0,x1,x2]": [(), (0,), (1,), (2,)],
    "Q13 [1,x0,x1,x3]": [(), (0,), (1,), (3,)],
    "Q23 [1,x0,x2,x3]": [(), (0,), (2,), (3,)],
    "P123 [1,x0,x1,x2,x3]": [(), (0,), (1,), (2,), (3,)],
    "B1 [1,x0,x1,x0x1]": [(), (0,), (1,), (0, 1)],
    "B2 [1,x0,x2,x0x2]": [(), (0,), (2,), (0, 2)],
    "B3 [1,x0,x3,x0x3]": [(), (0,), (3,), (0, 3)],
    "V1 [1,x0,x1,x0^2]": [(), (0,), (1,), (0, 0)],
    "C1 conic(x0,x1)": [(), (0,), (1,), (0, 0), (0, 1), (1, 1)],
    "C2 conic(x0,x2)": [(), (0,), (2,), (0, 0), (0, 2), (2, 2)],
    "C3 conic(x0,x3)": [(), (0,), (3,), (0, 0), (0, 3), (3, 3)],
}


def windows(word, n, labels, kind):
    K = len(word)
    if n > K:
        return []
    if kind == "cyc":
        return [[(i + k) % K for k in range(n)] for i in range(K)]
    if kind == "val":
        order = sorted(range(K), key=lambda i: labels[i])
        return [[order[(i + k) % K] for k in range(n)] for i in range(K)]
    if kind == "ctx":
        out = []
        for i in range(K):
            sc = []
            for j in range(K):
                if j == i:
                    continue
                L = 0
                while L < K and word[(i - 1 - L) % K] == word[(j - 1 - L) % K]:
                    L += 1
                f = 0
                while f < K and word[(i + f) % K] == word[(j + f) % K]:
                    f += 1
                B = sum((word[(i + k) % K] for k in range(f)))
                sc.append((3**L * (1 << B), j))
            sc.sort(reverse=True)
            out.append([i] + [j for _, j in sc[: n - 1]])
        return out
    raise ValueError


def run(
    name,
    word,
    mult=3,
    offset=1,
    kinds=("cyc", "val", "ctx"),
    fams=FAMILIES,
    verbose=False,
):
    D, S, x = cycle(word, mult, offset)
    q = max((t.denominator for t in x))
    n = [int(t * q) for t in x]
    K = len(word)
    lq = math.log2(q) if q > 1 else 0.0
    res = {}
    for fname, cols in fams.items():
        sumd = sum((len(c) for c in cols))
        for kind in kinds:
            ws = windows(word, len(cols), x, kind)
            if not ws:
                continue
            zeros, best, below = (0, None, 0)
            seen = set()
            for rows in ws:
                key = tuple(sorted(rows))
                if key in seen:
                    continue
                seen.add(key)
                M = []
                for r in rows:
                    row = []
                    for c in cols:
                        val = 1
                        for lag in c:
                            val *= n[(r + lag) % K]
                        row.append(val)
                    M.append(row)
                d = bareiss(M)
                if d == 0:
                    zeros += 1
                    continue
                ln = log2(core6(d)) - sumd * lq
                if core6(d) < q**sumd:
                    below += 1
                if best is None or ln < best[0]:
                    best = (ln, rows, v(d, 2), v(d, 3), log2(d) - sumd * lq)
            res[fname, kind] = (len(seen), zeros, best, below, sumd)
    print(
        f"## {name}: K={K} D={D} q={q} log2q={lq:.1f} max label={float(max(x)):.4g} min={float(min(x)):.4g}"
    )
    for (fname, kind), (cnt, zeros, best, below, sumd) in res.items():
        if best is None:
            print(f"  {fname:24s} {kind}: {cnt} minors, all zero")
            continue
        print(
            f"  {fname:24s} {kind}: {cnt} minors, zeros={zeros}, N<1: {below}, min log2N={best[0]:.2f} (rows {best[1][:6]}, v2={best[2]}, v3={best[3]}, log2|Theta|={best[4]:.1f}), q-power={sumd}"
        )
    return res


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "controls"):
        run("3x+1 rational 19/5", [1, 1, 3])
        run("3x+1 rational 5/7", [1, 3])
        run("3x+5 clearing of 19/5", [1, 1, 3], 3, 5)
        run("3x+7 clearing of 5/7", [1, 3], 3, 7)
        run("3x-1 through 5", [1, 2], 3, -1)
        run("3x-1 through 17", [1, 1, 1, 2, 1, 1, 4], 3, -1)
        run("5x+1 through 13", [1, 1, 5], 5, 1)
        run("5x+1 through 17", [1, 3, 3], 5, 1)
        run("neg 3x+1 through -5", [1, 2], 3, 1)
        run("neg 3x+1 through -17", [1, 1, 1, 2, 1, 1, 4], 3, 1)
        run("3x+59 integer cycle (L2171 control)", [1, 2, 1, 2, 1, 3], 3, 59)
    if which in ("all", "l2171"):
        run("L2171 306-state rational control", L2171)
