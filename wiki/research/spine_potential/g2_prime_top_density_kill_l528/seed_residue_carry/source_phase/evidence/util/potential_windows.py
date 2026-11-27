"""Exact first tests for the potential and shadow-window constructions.

Finite author checks; the owning pages state their mathematical scope.
"""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


HERE = Path(__file__).resolve().parents[1]


from .checks import require as require


def shortcut(x, a=3, b=1):
    return (a*x+b)//2 if x % 2 else x//2


def inv_max(y, depth, a=3, b=1):
    """Maximum forward multiplier from ancestors at depth <= depth."""
    best, witness = F(1), (y, "")
    stack = [(y, F(1), "")]
    while stack:
        x, p, word = stack.pop()
        if p > best:
            best, witness = p, (x, word)
        if len(word) == depth:
            continue
        stack.append((2*x, p/2, "0"+word))
        if (2*x-b) % a == 0:
            z = (2*x-b)//a
            if z > 0 and z % 2:
                stack.append((z, p*F(a,2), "1"+word))
    return best, witness


def finite_potential(n, t, j, a=3, b=1):
    x, p, word = n, F(1), ""
    ballot = True
    safe = True
    root_safe = inv_max(n, j, a, b)[0] <= 1
    failure = None
    for k in range(t+1):
        mp, witness = inv_max(x, j, a, b)
        if mp > p:
            safe = False
            if failure is None:
                failure = {"time": k, "x": x, "spine_price": str(p),
                           "ancestor_price": str(mp), "ancestor": witness}
        if k == t:
            break
        bit = x % 2
        word += str(bit)
        p *= F(a, 2) if bit else F(1, 2)
        x = shortcut(x, a, b)
        ballot &= p >= 1
    return ballot, safe, root_safe, word, failure


def crt_test(t=6, j=4):
    binary, ternary = 2**t, 3**j
    modulus = binary*ternary
    rows = []
    for r in range(1, binary, 2):
        joint = root = 0
        first_failure = None
        ballot = None
        for s in range(ternary):
            n = r+binary*s
            v = finite_potential(n, t, j)
            w = finite_potential(n+modulus, t, j)
            require(v[:4] == w[:4], "P5 finite periodicity failed")
            joint += v[1]
            root += v[2]
            if v[4] is not None and first_failure is None:
                first_failure = {"n": n, **v[4]}
            ballot = v[0]
        rows.append({"r": r, "word": v[3], "ballot": ballot,
                     "safe_count": joint, "root_safe_count": root,
                     "total": ternary, "failure": first_failure})
    ballot_rows = [r for r in rows if r["ballot"]]
    return {"t": t, "j": j, "modulus": modulus,
            "root_counts": sorted(set(r["root_safe_count"] for r in rows)),
            "ballot_safe_counts": sorted(set(r["safe_count"] for r in ballot_rows)),
            "ballot_rows": ballot_rows}


WINDOWS = {
    16: [(F(7,22), F(1,2), 2, 8), (F(6,11), F(2,3), 3, 12),
         (F(9,11), F(1), 2, 16)],
    64: [(F(5,11), F(1,2), 2, 32), (F(7,11), F(2,3), 3, 44),
         (F(21,22), F(1), 2, 64)],
}
MULT = {2: F(9,8), 3: F(27,16)}


def classify(eta, scale):
    q = eta.numerator//eta.denominator
    f = eta-q
    for lo, hi, d, residue in WINDOWS[scale]:
        if lo <= f < hi:
            return d, scale*q+residue
    return None


def transition_test(scale, n_units=128):
    """All exact nonempty interval intersections for a bounded integer part."""
    total, nonzero, residuals, example = 0, 0, set(), None
    for q in range(n_units):
        for lo, hi, d, res in WINDOWS[scale]:
            p = MULT[d]
            yl, yr = p*(q+lo), p*(q+hi)
            for qq in range(yl.numerator//yl.denominator,
                            yr.numerator//yr.denominator+1):
                for lo2, hi2, _, res2 in WINDOWS[scale]:
                    left = max(q+lo, (qq+lo2)/p)
                    right = min(q+hi, (qq+hi2)/p)
                    if left >= right:
                        continue
                    eta = (left+right)/2
                    c1, c2 = classify(eta, scale), classify(p*eta, scale)
                    require(c1 is not None and c2 is not None, "bad interval")
                    y1, y2 = c1[1], c2[1]
                    forward = p*y1-(F(9,4) if d == 3 else 0)
                    delta = forward-y2
                    require(delta.denominator == 1, "nonintegral relaxed step")
                    residuals.add(int(delta))
                    nonzero += delta != 0
                    total += 1
                    if delta and example is None:
                        example = {"eta": str(eta), "next_eta": str(p*eta),
                                   "d": d, "Y": y1, "next_Y": y2,
                                   "affine_Y": str(forward), "error": str(delta)}
    if scale == 64:
        require(nonzero == 0, "guarded window failed exact reconstruction")
    else:
        require(nonzero > 0, "expected failed one-step reconstruction in broad windows")
    return {"scale": scale, "units": n_units, "pieces": total,
            "nonzero_pieces": nonzero, "residuals": sorted(residuals),
            "example": example}


def window_fixtures():
    rows = json.loads((HERE/"assets/f_prefixes.json").read_text())
    out, checked = [], 0
    for row in rows:
        if "n" not in row:
            continue
        n = row["n"]
        ys, blocks, x = [], [], n
        while True:
            if x % 8 == 3:
                d = 2
            elif x % 16 == 7:
                d = 3
            else:
                break
            ys.append(x+5)
            blocks.append(d)
            x = ((9*x+5)//8 if d == 2 else (27*x+19)//16)
        # A formal all-3 tail supplies exact bounded real shadows.  Its
        # infinite integer realization is not asserted.
        theta = F(36,11)
        shadows = []
        for d in reversed(blocks):
            theta = (theta+(F(9,4) if d == 3 else 0))/MULT[d]
            shadows.append(theta)
        shadows.reverse()
        L = F(n+5)-shadows[0]
        M = F(1)
        for i, d in enumerate(blocks):
            require(F(ys[i])-M*L == shadows[i], "shadow recurrence")
            require(classify(M*L/16,16) == (d,ys[i]), "broad window fixture")
            if i+1 < len(blocks):
                require(classify(M*L/64,64) == (d,ys[i]), "guarded fixture")
                checked += 1
            M *= MULT[d]
        out.append({"n": n, "blocks": len(blocks),
                    "guarded_positions": len(blocks)-1})
    return {"prefix_rows": len(out), "distinct_sources": len({r["n"] for r in out}),
            "checked_positions": checked, "rows": out}


def signed_zero():
    # Same forward affine identities, with b=-1.  At cycle boundaries
    # x_(3k)=5 and P_(3k)=(9/8)^k, so Lambda=0 and S_infinity=-5.
    for k in range(1, 21):
        x, p, s = 5, F(1), F(0)
        for i in range(3*k):
            odd = x % 2
            if odd:
                s -= F(1,3)/p
            p *= F(3,2) if odd else F(1,2)
            x = shortcut(x,3,-1)
        require(x == 5 and p == F(9,8)**k, "signed cycle")
        require(5+s == F(5)/p, "signed normalized limit")
    return {"cycle": [5,7,10], "P_cycle": "9/8", "Lambda": 0,
            "conclusion": "minimum zero exists; division by Lambda is unavailable"}
