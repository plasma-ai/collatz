"""Exact finite evidence for inverse-word normalization and rank selection.

Command from repository root:
  uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_words/main.py

Checks L5264-L5267 and the scoped finite obstructions on
inverse_word_selection.md. Domain: the exact retained cases and the complete
finite grids named below, using Python integers and Fraction, tools.Checker,
and no external data or solver. All obligations survive python -O. The full
run normally takes seconds to tens of seconds within 2 GiB. There is no quick
mode. Diagnostic affine tables are regenerated in ignored output/.

The finite checks do not prove all-source selection. Infinite family claims
use the written affine and valuation reductions; the all-M pruning example
uses its explicit algebra. Any exhausted orbit/search cap raises an error and
cannot be reported as an exclusion. The words in assets/cases.json are the
accepted witnesses; their discovery searches are not premises.
"""

from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path

from tools import evidence_parser
from util import bounded
from util.common import (
    T, carry, check, checker, inverse, iterate_Q, macros, path, pi, rank, val,
)

HERE = Path(__file__).parent


def normalization():
    legal = changed = gained = 0
    for z in range(1, 41):
        for k in range(1, 4):
            for aa in product(range(1, 9), repeat=k):
                p = macros(z, aa)
                if p is None:
                    continue
                nu = val(p + 1)
                bb = tuple(1 + (a - 1) % (2 * 3**(k - i + nu - 1))
                           for i, a in enumerate(aa))
                pp = macros(z, bb)
                check(pp is not None and pp <= p, "normalized integral head is no larger")
                check(val(pp + 1) >= nu and rank(pp) <= rank(p),
                      "valuation gain preserves rank decrease")
                if bb != aa:
                    check(pp < p and rank(pp) < rank(p), "changed normalization is strict")
                exact = tuple(1 + (a - 1) % (2 * 3**(k - i + nu))
                              for i, a in enumerate(aa))
                ee = macros(z, exact)
                check(ee is not None and val(ee + 1) == nu,
                      "larger period retains exact endpoint valuation")
                legal += 1
                changed += bb != aa
                gained += val(pp + 1) > nu
    check((legal, changed, gained) == (1180, 698, 258), "complete normalization grid")
    return dict(legal=legal, changed=changed, gained=gained)


def words(r, k):
    for tail in combinations(range(1, r), k - 1):
        positions = {0, *tail}
        yield "".join("O" if i in positions else "E" for i in range(r))


def envelope_recurrence():
    comparisons = 0
    for nu in range(4):
        table = {(1, 1): 1}
        for r in range(2, 13):
            next_table = {}
            for (k, _), A in table.items():
                for kk, B in ((k, A), (k + 1, 3 * A + 2**(r - 1))):
                    key = kk, B % 3**(kk + nu)
                    next_table[key] = max(B, next_table.get(key, B))
            brute = {}
            for k in range(1, r + 1):
                for w in words(r, k):
                    A = carry(w)
                    key = k, A % 3**(k + nu)
                    brute[key] = max(A, brute.get(key, A))
            check(next_table == brute, "maximum recurrence matches complete word enumeration")
            table = next_table
            comparisons += 1
    check(comparisons == 44, "all recurrence lengths and valuation layers covered")
    return comparisons


def envelope_query(z, r, k, threshold):
    layers = [nu for nu in range(threshold.bit_length()) if 2**(nu + 1) < threshold]
    maxima = {}
    heads = []
    total = 0
    for w in words(r, k):
        total += 1
        A = carry(w)
        numerator = 2**r * z - A
        if numerator % 3**k:
            continue
        p = numerator // 3**k
        check(p > 0 and p % 2 and inverse(z, w) == p,
              "integral carry formula replays every literal inverse guard")
        heads.append((p, rank(p), w))
        for nu in layers:
            if (A - 2**r * z - 3**k) % 3**(k + nu) == 0:
                maxima[nu] = max(A, maxima.get(nu, A))
    good = []
    for nu, A in maxima.items():
        if 2**nu * (2**r * z - A + 3**k) < threshold * 3**(k + nu):
            p = (2**r * z - A) // 3**k
            check(rank(p) < threshold, "selected layer pays actual rank")
            good.append((nu, p, rank(p)))
    check(bool(good) == any(h[1] < threshold for h in heads),
          "layered criterion is exact at fixed clock and odd count")
    return dict(z=z, r=r, k=k, threshold=threshold, total=total,
                heads=heads, paying_layers=good)


def family(case):
    n, p, dn, dp = (case[key] for key in ("n", "p", "dn", "dp"))
    w, u = case["w"], case["u"]
    xs, qs = path(n, w)
    ys, ps = path(p, u)
    dx = [Fraction(dn * 3**q, 2**i) for i, q in enumerate(qs)]
    dy = [Fraction(dp * 3**q, 2**i) for i, q in enumerate(ps)]
    check(all(d.denominator == 1 and d.numerator % 2 == 0 for d in dx + dy),
          "both entire family words preserve every literal parity")
    dx, dy = [int(d) for d in dx], [int(d) for d in dy]
    check(xs[-1] == ys[-1] == case["meeting"], "base meeting")
    check(dx[-1] == dy[-1] == case["meeting_step"], "uniform affine meeting")
    rows = []
    for i, (x, d) in enumerate(zip(xs, dx, strict=True)):
        h = val(x, 2)
        nu = val((x >> h) + 1)
        check(d % 2**(h + 1) == 0 and (d >> h) % 3**(nu + 1) == 0,
              "original prefix valuations remain exact for all parameters")
        slope = (d >> h) // 3**nu * 2**nu
        check(rank(x) >= n + 1 and slope >= dn,
              "base and slope exclude forward payment for every parameter")
        rows.append(dict(clock=i, value=x, increment=d, v2=h, nu=nu,
                         rank=rank(x), rank_slope=slope))
    for i, x in enumerate(xs):
        for j, y in enumerate(ys):
            if (i, j) == (len(w), len(u)):
                continue
            slope = dx[i] - dy[j]
            if slope == 0:
                check(x != y, "no identical affine earlier states")
            else:
                root = Fraction(y - x, slope)
                check(root < 0 or root.denominator != 1,
                      "no nonnegative integral parameter gives earlier intersection")
    bursts = [sum(c == "O" and values[i + 1] % 2 == 0
                  for i, c in enumerate(word))
              for values, word in ((xs, w), (ys, u))]
    check(bursts == case["quotient_clocks"], "quotient clocks count completed odd bursts")
    if case["name"] == "A":
        check(n % 3 == p % 3 == dn % 3 == dp % 3 == 0, "both ranks are value plus one")
        check(9 * (p + 1) < 8 * (n + 1) and 9 * dp < 8 * dn,
              "uniform eight-ninths contraction")
        check(2**29 * p == 3**18 * n + 1273338477,
              "negative dyadic charge identity at the base")
        check(2**29 * dp == 3**18 * dn, "dyadic charge identity in the slope")
    else:
        check(p == n - 2 and dn == dp and n % 3 == 1 and dn % 3 == 0,
              "all incoming heads gain at least one ternary valuation")
        check(val(n + 5, 2) == 2 and dn % 8 == 0, "entire family lies outside old packet form")
        check(len(w) == len(u) == 21 and w.count("O") == u.count("O") == 14,
              "matched clocks and odd counts")
        check((carry(w), carry(u)) == (6037369, 15603307), "exact block carries")
        check(carry(u) - carry(w) == 2 * 3**14, "whole-block head decrease is two")
    for j in (0, 1, 2, 3, 7, 19, 3**20, 2**35):
        nn, pp = n + dn * j, p + dp * j
        xx, _ = path(nn, w)
        yy, _ = path(pp, u)
        a, b = case["ratio"]
        check(xx[-1] == yy[-1] and b * rank(pp) < a * rank(nn),
              "independent literal family replay and strict payment")
        check(iterate_Q(pi(nn), bursts[0]) == iterate_Q(pi(pp), bursts[1]),
              "literal quotient merger")
        for multiplier, constant in ((3, -1), (5, 1)):
            check(nn % 4 == 3 and T(nn, multiplier, constant) % 2 == 0,
                  "native control makes the second O illegal")
    return dict(name=case["name"], rows=rows, quotient_clocks=bursts)


def fixed_precision():
    rows = []
    for M in range(1, 5):
        P = 2 * 3**M
        s = 2 * P + M + 2
        modulus = 3**(s + 3)
        z = ((3**(s + 2) - 1) * pow(2, -(P + 3), modulus)) % modulus
        if z % 2 == 0:
            z += modulus
        x, y = macros(z, (2,)), macros(z, (P + 2,))
        check(z > 0 and z % 9 == 1 and x < y, "common positive meeting and ordered heads")
        check(val(x + 1) == val(y + 1) == 0 and val(y - x) == M,
              "canonical heads agree to exactly M trits")
        x1, y1 = macros(x, (2,)), macros(y, (2,))
        check((val(x1 + 1), val(y1 + 1)) == (M - 1, s), "exact valuation split")
        p = macros(y, (2,) + (1,) * s)
        check(p < x and rank(p) == p + 1 and rank(y1) < rank(x1),
              "higher intermediate admits a strictly smaller canonical continuation")
        check(macros(x, (2,) + (1,) * s) is None, "same future word fails from lower head")
        rows.append(dict(M=M, z=z, x=x, y=y, p=p, s=s))
    return rows


def scoped_obstructions():
    union = set()
    starts = []
    for p in range(1, 123, 2):
        if val(p + 1):
            continue
        starts.append(p)
        seen = set()
        x = p
        while x not in (1, 2):
            check(x not in seen and len(seen) < 10000, "smaller canonical orbit explicitly resolves")
            seen.add(x)
            x = T(x)
        union.update(seen | {1, 2})
    prefix = [123]
    for _ in range(9):
        prefix.append(T(prefix[-1]))
    check(len(starts) == 41 and len(union) == 174, "complete smaller-canonical-source union")
    check(prefix == [123, 185, 278, 139, 209, 314, 157, 236, 118, 59], "exact original prefix")
    check(all(x not in union for x in prefix[:-1]) and prefix[-1] in union,
          "first canonical-orbit union hit is clock nine")
    check(all(rank(x) >= 124 for x in prefix[:7]) and rank(prefix[7]) == 40,
          "first all-state forward rank payment is clock seven")

    def H(n):
        x, t, q, seen = n, 0, 0, set()
        while x != 1:
            check(x not in seen and t < 10000, "H is used only after finite orbit resolution")
            seen.add(x)
            q += x % 2
            t += 1
            x = T(x)
        return t - 2 * q

    h27 = H(27)
    small = [H(p) for p in range(1, 27, 2)]
    check(h27 == -12 and small == [0, 1, 2, 1, 1, 2, 3, 2, 3, 2, 4, 3, 2],
          "complete H mismatch excludes equal-clock-count smaller odd heads at 27")
    return dict(prefix123=prefix, canonical_starts=starts, union_size=len(union),
                h27=h27, smaller_odd_H=small)


def local_blocks(cases):
    for precision, old, new, decrease in cases:
        r, k = len(old), old.count("O")
        check(len(new) == r and new.count("O") == k, "replacement keeps clocks and odd counts")
        A, B = carry(old), carry(new)
        check(B - A == decrease * 3**k and decrease % 3**precision == 0,
              "safe whole-block carry precision")
        z0 = A * pow(2, -r, 3**k) % 3**k
        for j in range(1, 40):
            z = z0 + j * 3**(k + precision)
            x, y = inverse(z, old), inverse(z, new)
            check(x is not None and y is not None and 0 < y < x and x - y == decrease,
                  "guarded local block replay")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    cases = json.loads((HERE / "assets/cases.json").read_text())
    print("Checking inverse normalization and finite carry envelopes", flush=True)
    report = dict(normalization=normalization(), recurrence=envelope_recurrence())
    report["queries"] = [envelope_query(35, 8, 2, 800),
                         envelope_query(109766, 21, 14, 48128)]
    check(sorted((p, r) for p, r, _ in report["queries"][0]["heads"])
          == [(981, 982), (995, 664)], "least value fails to retain least rank")
    check(report["queries"][1]["total"] == 77520, "full fixed-clock word count")
    print("Checking uniform families, primitive intersections and scoped failures", flush=True)
    report["families"] = [family(case) for case in cases["families"]]
    report["precision"] = fixed_precision()
    report["obstructions"] = scoped_obstructions()
    local_blocks(cases["blocks"])
    print("Checking complete depth-four raw-macro grammars", flush=True)
    report["bounded"] = [bounded.exclude(n, 4, any_clock, odd_clock)
                         for n, any_clock, odd_clock in cases["bounded_sources"]]
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    (output / "checks.json").write_text(json.dumps(report, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
