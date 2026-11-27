"""Exact mixed-closing constraints and finite shadow-boundary certificates.

Imported by evidence/main.py. Reads retained mathematical inputs only; no
search producer, floating-point decision, bare assert, or scratch dependency.
"""
from contextlib import redirect_stdout
from fractions import Fraction as F
from importlib import import_module
from io import StringIO
import json
from pathlib import Path

from util.support import require

ASSETS = Path(__file__).resolve().parents[1] / "assets"
ROOTS = (11176, 8048, 10472)
ABSORBED = {107219026083844020660774022, 726189045726534158110336134}


def v2(n):
    require(n != 0, "valuation input is nonzero")
    return (abs(n) & -abs(n)).bit_length() - 1


def log_bounds(x, terms=80):
    z = F(x - 1, x + 1)
    lo = 2 * sum((z**(2*j+1) / (2*j+1) for j in range(terms)), F(0))
    tail = 2*z**(2*terms+1) / ((2*terms+1)*(1-z*z))
    return lo, lo + tail


def mixed_constraints():
    l2, h2 = log_bounds(2)
    l3, h3 = log_bounds(3)
    lower_x = 2**19 - 1
    for m in range(1, 461):
        rlo, rhi = 8*m*l2/(h3-l2), 8*m*h2/(l3-h2)
        T = rlo.numerator // rlo.denominator
        require(T == rhi.numerator // rhi.denominator,
                "unique certified floor for least positive logarithmic gap")
        E = T + 8*m
        lo, hi = E*l2-T*h3, E*h2-T*l3
        require(lo > 0 and T >= 11*m, "least positive gap lies in return range")
        if m < 460:
            require(lo >= F(m, lower_x), "integral mixed closing excludes this length")
        else:
            require((T, E) == (6291, 9971) and hi < F(m, lower_x),
                    "first passing aggregate pair is m=460,T=6291")
    threshold = (h3-l2)*lower_x
    require(threshold.numerator // threshold.denominator + 1 == 212581,
            "the scalar necessary inequality passes some T for every m>=212581")
    # A repeated return word counts a traversal, not its primitive cycle.
    u = F(2**18, 2**21-3**13)
    require(F(3**13, 2**21)*u + F(1, 8) == u, "R_13 rational fixed point")
    start, n, exponents = 6*u-1, 6*u-1, []
    for _ in range(100):
        numerator = 3*n+1
        e = v2(numerator.numerator) - v2(numerator.denominator)
        n = numerator / 2**e
        exponents.append(e)
        if n == start:
            break
    require(n == start and start.denominator == 502829,
            "repeated-return rational control closes in reduced denominator 502829")
    require((len(exponents), sum(exponents), sum(e > 1 for e in exponents)) == (26, 42, 6),
            "primitive cycle has 26 phases and six blocks, not traversal counts 52 and twelve")
    word = (1, 1, 1, 4)*3
    K, E, S, W = len(word), sum(word), 0, 0
    for j, e in enumerate(word):
        W += 3**(K-1-j)*2**S
        S += e
    D = 2**E-3**K
    require((D, W) == (1565711, 2165345) and F(W, D) == F(65, 47),
            "prime-seven near-control retains denominator 47")
    require(D % 7 == W % 7 == 0 and D % 49 != 0 and W % 49 != 0,
            "both prime-seven valuations are exactly one")


def ustep(u):
    s = 21*u-5
    e = 1+v2(s.numerator)-v2(s.denominator)
    return (3*u+F(5*(2**(e-1)-1), 7))/2**e, e


def affine(word, slope=F(1), constant=F(0)):
    for e in word:
        slope, constant = 3*slope/2**e, (3*constant+F(5*(2**(e-1)-1), 7))/2**e
    return slope, constant


def nonzero_controls():
    data = json.loads((ASSETS / "nonzero_shadow_returns.json").read_text())
    require([row["root"] for row in data["controls"]] == [8048, 10472],
            "both specified preperiodic roots retained")
    for row in data["controls"]:
        root, center = row["root"], F(row["center"])
        prefix, loops = row["prefix"], row["loop"]
        values = [center, 8**5*center-root]
        for i in range(2):
            for want in prefix[i]:
                values[i], e = ustep(values[i])
                require(e == want, "exact rational prefix row")
        require(sorted(values) == [F(12, 19), F(18, 19)], "rational entry pair")
        for i in range(2):
            for want in loops[i]:
                values[i], e = ustep(values[i])
                require(e == want, "exact rational return row")
        require(sorted(values) == [F(12, 19), F(18, 19)], "rational return closes")
        for N in (1, 2, 5, 10, 100):
            precision = max(sum(prefix[i])+N*sum(loops[i]) for i in range(2))+1
            modulus = 2**precision
            r = center.numerator*pow(center.denominator, -1, modulus) % modulus
            while r < 1 or r % 5 == 0 or (8**5*r-root) % 5 == 0:
                r += modulus
            values = [F(r), F(8**5*r-root)]
            for i in range(2):
                require(values[i] >= 1 and values[i].numerator % 5, "ordinary positive coprime lift")
                for want in prefix[i]+loops[i]*N:
                    values[i], e = ustep(values[i])
                    require(e == want and values[i].denominator == 1 and values[i] >= 1
                            and values[i].numerator % 5, "every lifted row is exact ordinary and positive")
    signatures = [(4, 2586), (4, 3879), (3, 727), (3, 296), (4, 1724)]
    require([(r["l"], r["a"]) for r in data["signatures"]] == signatures,
            "five nonzero-shadow signatures retained")
    require(affine((1, 1, 4, 4, 1)) == (F(243, 2048), F(285, 512)),
            "first return affine coefficients")
    pair = [(F(1), F(0)), (F(4096), F(-2586))]
    words = [(1, 1, 4, 4, 1), (1, 4, 4, 1, 1)]
    margins = []
    for j, (l, a) in enumerate(signatures):
        (A, C), (AA, CC) = sorted(pair)
        require(AA == 8**l*A and CC == 8**l*C-a, "cyclic affine signature")
        n, bits, shadow_word = -14*a-5, 0, []
        for _ in range(100):
            e = v2(3*n+5)
            bits += e
            shadow_word.append(e)
            if e % 3 != 1:
                break
            n = (3*n+5)//2**e
        require(e % 3 != 1 and a % 5 != 0, "forbidden shadow and no zero-shadow divisibility")
        margins.append(bits-(3*l+1))
        require(shadow_word == data["signatures"][j]["shadow_word"], "exact forbidden shadow word")
        pair = [affine((words[i][j],), *pair[i]) for i in range(2)]
    require(margins == [2, 1, 0, 0, 3], "forbidden rows lie at or beyond shadow horizon")
    for A, C in ((F(243, 2048), F(1140, 2048)), (F(6561, 1048576), F(657975, 1048576))):
        require(0 < A < 1 and A+C < 1, "both retained return maps decrease every ordinary u>=1")


def replay(A, C, word):
    for e in word:
        require(e % 3 == 1 and A % 2**e == 0 and (3*C+5) % 2**e == 0,
                "allowed row has integral affine coefficients on entire cylinder")
        A, C = 3*A//2**e, (3*C+5)//2**e
        require(A % 2 == 0 and C % 2 == 1, "next affine numerator is uniformly odd")
    return A, C


def starts(root, r, b):
    return [(14*2**b, 14*r-5), (14*8**5*2**b, 14*(8**5*r-root)-5)]


def canonical_rank_control():
    u, v = F(6), F(185432)
    for l, a, expected in ((5, 11176, (6, 185432)), (5, 16764, (9, 278148)),
                           (6, 107066, (2, 417222))):
        require((u, v) == expected and v == 8**l*u-a and u % 5 and v % 5,
                "positive ordinary canonical-level counterexample pair")
        h = min(l//2, v2(21*a+5)//6)
        require(h == 0, "all three signatures are already sibling-canonical")
        u, e = ustep(u)
        v, ee = ustep(v)
        require(e % 3 == ee % 3 == 1, "both ordinary rows have allowed exponents")


def pair_partitions():
    # This imports the complete retained proof-certificate replay, not its producer.
    with redirect_stdout(StringIO()):
        previous = import_module("util.pair_subset_replay")
    known = {tuple(row["state"]) for row in previous.rows}
    rows = json.loads((ASSETS / "partial_pair_covers.json").read_text())
    saved = json.loads((ASSETS / "residual_pair_frontier.json").read_text())
    require([r["a"] for r in rows] == list(ROOTS), "three specified partial covers")
    totals, absorbed, residuals = [], [], []
    for raw in rows:
        root = raw["a"]
        require((raw["delta"], raw["d"], raw["l"]) == (3, 5, 5), "specified partial-cover cell")
        leaves = raw["leaves"]+raw["unresolved"]
        require(sum(F(1, 2**z["bits"]) for z in leaves) == 1, "complete partition including unresolved mass")
        for j, z in enumerate(leaves):
            r, b = z["residue"], z["bits"]
            require(0 <= r < 2**b, "canonical cylinder residue")
            require(all((r-y["residue"]) % 2**min(b, y["bits"]) for y in leaves[:j]),
                    "dyadic cylinders are pairwise disjoint")
            st = starts(root, r, b)
            if z.get("kind") == "reject":
                A, C = replay(*st[z["path"]], z["word"])
                v = v2(3*C+5)
                require(v == z["valuation"] and A % 2**(v+1) == 0 and v % 3 != 1,
                        "entire cylinder has exact forbidden valuation")
            elif z.get("kind") == "transition":
                matches = [t for t in raw["transitions"] if (t["residue"], t["bits"]) == (r, b)]
                require(len(matches) == 1, "unique retained transition")
                tr = matches[0]
                require(tuple(tr["target"]) in known and tr["step"] > 0
                        and all(len(w) == tr["step"] for w in tr["word"]),
                        "equal-clock transition to retained coalescing cover")
                (A, C), (AA, CC) = sorted(replay(*s, w) for s, w in zip(st, tr["word"]))
                l, a = tr["target"]
                require(AA == 8**l*A and CC+5 == 8**l*(C+5)-14*a, "exact target signature")
                slope, constant = F(A, 14*2**b), F(C+5, 14)-F(A, 14*2**b)*r
                require((slope, constant) == (F(tr["slope"]), F(tr["const"])), "exact transition map")
            else:
                require(z in raw["unresolved"] and b == 90, "only residual 90-bit leaves remain")
                for s, (AA, CC, w) in zip(st, z["state"]):
                    require(replay(*s, w) == (AA, CC), "uniform ordinary residual prefix")
        kept = []
        found = []
        for z in raw["unresolved"]:
            words = [s[2] for s in z["state"]]
            hits = []
            for t in range(1, min(map(len, words))+1):
                pair = sorted((affine(words[0][:t]), affine(words[1][:t], F(8**5), F(-root))))
                (A, C), (AA, CC) = pair
                ratio, l = AA/A, 0
                while ratio > 1:
                    ratio /= 8
                    l += 1
                a = 8**l*C-CC
                require(ratio == 1 and a.denominator == 1, "synchronous integer-offset signature")
                a = int(a)
                while l >= 2 and (a-15) % 64 == 0:
                    l, a = l-2, (a-15)//64
                    if (l, a) in known or (l > 0 and l % 2 == 1 and a == 0):
                        hits.append((t, l, a))
            if hits:
                require(root == 8048 and z["residue"] in ABSORBED and (36, 5, 12583) in hits,
                        "only two cylinders absorbed by all available sibling reductions")
                found.append(z["residue"])
            else:
                kept.append(z)
        totals.append(len(kept))
        absorbed.extend(found)
        residuals.append(dict(root=[5, root], precision=90, cylinders=kept))
    require(totals == [37, 36, 25] and set(absorbed) == ABSORBED,
            "98 residual cylinders after the two whole-cylinder absorptions")
    require(residuals == saved, "retained residual frontier is exactly the replayed remainder")
    require(805327 == 64*12583+15 and 21*15+5 == 64*5, "sibling coefficient identity")


def run():
    mixed_constraints()
    nonzero_controls()
    canonical_rank_control()
    pair_partitions()
    print("closing and shadows: m>=460; real-bound limitation; rational controls; 98 residual cylinders")
