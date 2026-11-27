"""Exact replay of the declared words and ordinary ancestor families."""

import importlib.util
import json
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ARITHMETIC = HERE.parents[1] / "witness_charges/evidence/util/arithmetic.py"
SPEC = importlib.util.spec_from_file_location("witness_charge_arithmetic", ARITHMETIC)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("declared arithmetic dependency unavailable")
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)
CHECKER, need = BASE.CHECKER, BASE.need
data, burst, whole = BASE.data, BASE.burst, BASE.whole
certified_prefix, envelopes, coefficients = (
    BASE.certified_prefix,
    BASE.envelopes,
    BASE.coefficients,
)
W = BASE.W


def load(name):
    return json.loads((HERE / "assets" / name).read_text())


def v2(z):
    need(z != 0, "nonzero binary valuation input")
    z = abs(z)
    return (z & -z).bit_length() - 1


def v3(z):
    need(z != 0, "nonzero ternary valuation input")
    z = abs(z)
    if z % 3:
        return 0
    lo, hi = 1, 2
    while z % 3**hi == 0:
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if z % 3**mid:
            hi = mid
        else:
            lo = mid
    return lo


def ge(a, b):
    """Exact comparison 3**a >= 2**b for signed integer exponents."""
    if a >= 0 and b >= 0:
        return (3**a).bit_length() > b
    if a >= 0:
        return True
    if b >= 0:
        return False
    return (3 ** (-a)).bit_length() <= -b


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def run(x, word):
    for bit in word:
        need(x > 0 and x % 2 == int(bit), "literal ordinary finite history")
        x = step(x)
    return x


def macro(row):
    iw = ow = ""
    for p, h, endpoint in row["blocks"]:
        a, b, c = burst(p, h)
        need(c == endpoint, "retained burst endpoint")
        iw, ow = iw + a, ow + b
    return iw, ow


def entrance(p):
    iw, ow = whole(p)
    for c, h, e in ((-208, 134, -44), (-44, 200, -203)):
        a, b, endpoint = burst(c, h)
        need(endpoint == e, "entrance endpoint")
        iw, ow = iw + a, ow + b
    return iw, ow


def strip(x):
    k = v3(x + 1)
    return (x + 1) * 2**k // 3**k - 1, k


def candidates(x):
    """Complete maximum candidates for at most two even inverse steps."""
    u, k = strip(x)
    out = [(u, k, 0)]
    if u % 3 == 1:
        v, ell = strip(2 * u)
        out.append((v, k + ell, 1))
        if v % 3 == 1:
            w, ell2 = strip(2 * v)
            out.append((w, k + ell + ell2, 2))
    if k:
        penultimate = (x + 1) * 2 ** (k - 1) // 3 ** (k - 1) - 1
        w, ell = strip(4 * penultimate)
        out.append((w, k - 1 + ell, 2))
    return out


@lru_cache(None)
def exhaustive(x, evens):
    best = F(1)
    if x % 3 == 2:
        best = max(best, F(3, 2) * exhaustive((2 * x - 1) // 3, evens))
    if evens:
        best = max(best, F(1, 2) * exhaustive(2 * x, evens - 1))
    return best


def full_interval(y, word, terminal_depth):
    states = []
    for bit in word:
        need(y % 2 == int(bit), "interval literal output")
        states.append(y)
        y = step(y)
    depth = terminal_depth
    minimum = depth
    for y in reversed(states):
        depth = max(3 * v2(y + 1), depth - 2)
        minimum = min(minimum, depth)
    return depth, minimum


def replay_fixture(f, macros):
    ai, ao = macros[0]
    bi, bo = macros[1]
    pi, po = entrance(f["p"])
    start = len(pi)
    if f["kind"] == "AA":
        ui, uo, e = burst(-203, 120)
        need(e == -203, "AA buffer endpoint")
        iw, ow = pi + 2 * ai + ui + "1", po + 2 * ao + uo
        cuts = [start, start + len(ai), start + 2 * len(ai)]
    else:
        r = f["r"]
        iw, ow = pi + ai + r * bi + ai + "1", po + ao + r * bo + ao
        cuts = [start, start + len(ai)]
    ll, oo, cc = data(iw)
    modulus = 2**ll
    residue = -cc * pow(3**oo, -1, modulus) % modulus
    n = residue + modulus * ((6 - residue) * pow(modulus, -1, 103) % 103)
    if f["mod3"]:
        n += 103 * modulus * ((-n) * pow(103 * modulus, -1, 3) % 3)
        need(n % 3 == 0, "original additional ternary guard")
    need(n == int(f["n_hex"], 16) and n % 103 == 6, "retained original CRT source")
    x36 = run(n, iw[:36])
    need((x36 + 17) % 206 == 0, "original binary and prime division")
    m = -17 + 9 * ((x36 + 17) // 206)
    need(m == int(f["m_hex"], 16) and 0 < m < n, "unchanged ordinary companion")
    xs, ys, odds, output_odds = {}, {}, {}, {}
    x, count, power = n, 0, 1
    mixed_fail = None
    greedy_max = 0
    for t in range(ll + 1):
        if t in cuts:
            xs[t], odds[t] = x, count
        need(power >= 2**t, "every displayed forward prefix paid")
        if f["mod3"]:
            k = v3(x + 1)
            need(ge(count - k, t - k), "every displayed pure-odd ancestor floor")
        if f["p"] == 1024:
            for _, a, e in candidates(x):
                need(ge(count - a, t - a - e), "every displayed exact G2 floor")
            y, a, e = x, 0, 0
            while True:
                y, k = strip(y)
                a += k
                need(ge(count - a, t - a - e), "selected greedy ancestor floor")
                if y % 3 == 0 or y <= 2:
                    break
                need(
                    e < 64 and y % 3 == 1, "selected inverse walk terminates before cap"
                )
                y, e = 2 * y, e + 1
            greedy_max = max(greedy_max, e)
        if f["p"] == 888 and t == 13461:
            y, k = strip(x)
            y, ell = strip(2 * y)
            mixed_fail = (y, k + ell)
            need(
                k + ell == 688 and y < n and not ge(count - 688, t - 689),
                "pure-odd floor misses ordinary mixed ancestor",
            )
        if t == ll:
            break
        need(x % 2 == int(iw[t]), "complete original input word")
        if x % 2:
            power *= 3
            count += 1
        x = step(x)
    y, count = m, 0
    for s in range(len(ow) + 1):
        if s + 36 in cuts:
            ys[s + 36], output_odds[s + 36] = y, count
        if s == len(ow):
            break
        need(y % 2 == int(ow[s]), "complete unchanged companion word")
        count += y % 2
        y = step(y)
    depths = []
    for t in cuts:
        need(xs[t] == 206 * ys[t] + 3, "closed J0 pole relation")
        need(25 + output_odds[t] - odds[t] == 0, "actual J0 clocks")
        dx = certified_prefix(xs[t], 0)[2][0]
        dy = certified_prefix(ys[t], 0)[2][0]
        need(
            10 * (ys[t] + 1) * 2 ** (t - 36) < (n + 1) * 3 ** output_odds[t],
            "original strict completion cap",
        )
        depths.append([dx, dy])
    expected = [[3, 360]] * 3 if f["kind"] == "AA" else [[3, 360], [3, 600]]
    need(depths == expected, "full ordinary endpoint depths")
    need(
        full_interval(ys[cuts[0]], ao, depths[1][1]) == (360, 100),
        "whole first A no-exit interval",
    )
    if f["kind"] == "AA":
        need(
            full_interval(ys[cuts[1]], ao, 360) == (360, 100),
            "whole second A no-exit interval",
        )
    else:
        la, oa, ca = data(ai)
        lb, ob, cb = data(bi)
        need(v2((3**oa - 2**la) * xs[cuts[0]] + ca) == 2256, "fixed old core at entry")
        need(v2((3**oa - 2**la) * xs[cuts[1]] + ca) == 121, "spent old core")
        need(
            v2((3**ob - 2**lb) * xs[cuts[1]] + cb) == 3906 * f["r"] + 121,
            "unbounded new-word core",
        )
    if f["p"] == 1024:
        need(greedy_max == 48, "declared selected-family scope")
        need(
            (n.bit_length(), m.bit_length(), ll, len(ow))
            == (17346, 17342, 17338, 17301),
            "strong ordinary witness dimensions",
        )
        for t in cuts[1:]:
            need(v3(xs[t] + 1) == 3, "equal endpoint ternary depths")
            best = max(F(3**a, 2 ** (a + e)) for _, a, e in candidates(xs[t]))
            need(best == F(27, 8), "equal endpoint G2")
    if f["p"] == 888:
        need(mixed_fail is not None, "mixed inverse counterexample reached")
    if f["p"] == 808:
        before = ai[: -len(burst(-202, 700)[0])]
        xentry = run(xs[cuts[0]], before)
        u = (xentry + 202) // 2**14 - 1
        need(
            (xentry + 202) % 2**25 == 0 and 0 < u < n,
            "old fixture fails stronger ancestor condition",
        )
        need(
            run(u, "1" * 11) == run(xentry, burst(-202, 700)[0][:25]),
            "literal inherited shortening merge",
        )
    return n, xs, cuts
