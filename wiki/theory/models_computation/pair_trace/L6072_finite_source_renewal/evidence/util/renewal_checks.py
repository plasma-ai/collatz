"""Exact checks of the renewal decomposition and the GE_bin repair tests.

These are finite checks and algebraic witnesses, not an occupation bound.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import importlib.util

HERE = Path(__file__).resolve().parent
PAIR_TRACE = HERE.parents[2]


def need(test, message):
    if not test:
        raise AssertionError(message)


def data(word):
    p = c = 0
    for t, b in enumerate(word):
        if b == "1":
            p += 1
            c = 3 * c + 2**t
    return p, c


def actual(m, word):
    x = m
    for b in word:
        need(x % 2 == int(b), "full parity replay")
        x = (3 * x + 1) // 2 if b == "1" else x // 2
    return x


def main():
    result = {}
    checked = 0
    for t in range(9):
        for bits in product("01", repeat=t):
            w = "".join(bits)
            p, c = data(w)
            d = 3**p
            r = (-c * pow(d, -1, 2**t)) % 2**t or 2**t
            q = actual(r, w)
            for b in range(25):
                y = min(F(b), F(d * b + c, 2**t))
                predicted = max(0, (y - q) // d + 1)
                brute = sum(actual(m, w) <= b for m in range(r, b + 1, 2**t))
                need(predicted == brute, "finite-source exact progression")
                need(abs(predicted - y / d) < 1, "finite-source error below one")
                checked += 1
    result["finite_source_word_boundary_checks"] = checked

    for m in range(1, 1025):
        x, p = m, 0
        first = None
        for t in range(m.bit_length() + 5):
            if first is None and x < 3**p:
                first = t
            if first is not None:
                need(x < 3**p, "canonical crossing stays crossed")
            bit = x % 2
            p += bit
            x = (3 * x + 1) // 2 if bit else x // 2
        need(first == m.bit_length(), "crossing is exactly bit length")
    result["crossing_sources"] = 1024

    spec = importlib.util.spec_from_file_location(
        "offset_q2", PAIR_TRACE / "L6071_one_count_occupation_contraction/evidence/util/tilted_offset_checks.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    Q = mod.Q
    z = Q(0, F(1, 4))
    mu = [Q(1)]
    renewal = []
    for p in range(1, 5):
        law = mod.advance(mu, p, z)
        near = []
        for q0, weight in enumerate(mu):
            if not weight.sign():
                continue
            q = 1 if p == 1 else q0
            top = 3 * q + 1
            v = (top & -top).bit_length() - 1
            for e in range(v):
                target = top >> (1 + e)
                amount = weight * (Q(1) - z) * z**e
                need(1 <= target < 3**p, "near branch canonical")
                near.append((q, target, amount))
        for b in (5, 10):
            total = sum(law[1:b + 1], Q())
            stay = sum((v for q, y, v in near if q <= b and y <= b), Q())
            descent = sum((v for q, y, v in near if q > b and y <= b), Q())
            wrap = total - stay - descent
            need(wrap.sign() >= 0, "all-length wrap remainder nonnegative")
            if p == 4:
                rho = 3**1.5 / (2**1.5 - 1)
                renewal.append({"P": p, "B": b,
                                "normalized_stay": stay.serial(),
                                "normalized_descent": descent.serial(),
                                "normalized_wrap": wrap.serial(),
                                "u_before_display": rho**3 * sum(mu[1:b+1], Q()).approx(),
                                "u_after_display": rho**4 * total.approx(),
                                "u_components_display": [rho**4 * v.approx()
                                                          for v in (stay, descent, wrap)]})
        mu = law
    result["exact_renewal"] = renewal
    rho_squared = Q(27) / Q(-1, 2)**2
    cutoffs = {}
    for boundary in (4096, 4616, 65536):
        cutoff = 0
        while (rho_squared**cutoff - boundary**2).sign() < 0:
            cutoff += 1
        cutoffs[str(boundary)] = cutoff
    need(cutoffs == {"4096": 8, "4616": 9, "65536": 11}, "ceiling thresholds")
    x, odd = 27, 0
    first = None
    for t in range(46):
        if first is None and odd >= cutoffs["4616"] and x <= 4616:
            first = (t, odd, x)
        bit = x % 2
        odd += bit
        x = (3*x+1)//2 if bit else x//2
    need(first == (12, 9, 137), "corrected first ultra-deep head of 27")
    result["corrected_linear_cutoffs"] = cutoffs
    result["corrected_27_first_ultra_head"] = first

    p, q = 243, 128
    cs = (287, 251)
    rs = (91, 39)
    ds = (175, 76)
    lo, hi = F(251, 115), F(287, 115)
    images = [(F(c, p) + F(q, p) * lo,
               F(c, p) + F(q, p) * hi) for c in cs]
    need(images[1][0] == lo and images[0][1] == hi, "IFS extreme endpoints")
    need(images[1][1] > images[0][0], "two IFS intervals overlap")
    windows = [((r + a) / q, (r + b) / q)
               for r, (a, b) in zip(rs, images)]
    overlap = images[1][1] - images[0][0]
    need(overlap == F(52, 3105), "exact real-tail overlap")
    need(sum(b - a for a, b in windows) == F(8, 3105) < F(1, p),
         "total two-window length below 1/p")
    matrix = []
    for i, j in product(range(2), repeat=2):
        need((p * rs[i] + cs[i]) // q == ds[i], "integer block map")
        digit = ds[i] - rs[j]
        u = ((rs[j] - ds[i]) * pow(p, -1, q)) % q
        original = q * u + rs[i]
        target = p * u + ds[i]
        word = ("1101110", "1110110")[i] + ("1101110", "1110110")[j]
        actual(original, word)
        need(target % q == rs[j], "each two-window transition has an integer prefix")
        matrix.append({"i": i, "j": j, "digit": digit, "two_block_source": original})
    result["GE_bin"] = {"tail_interval": [str(lo), str(hi)],
                         "tail_images": [[str(a), str(b)] for a, b in images],
                         "fractional_windows": [[str(a), str(b)] for a, b in windows],
                         "overlap": str(overlap), "transitions": matrix}

    w, v = "1101110", "1110101101110"
    po, co = data(w)
    pi, ci = data(v)
    need((po, co, pi, ci) == (5, 287, 9, 36107), "91 family exact carries")
    for u in (0, 1, 7, 100):
        original = 91 + 10368 * u
        donor = 71 + 8192 * u
        need(actual(original, w) == actual(donor, v), "complete guarded early head")
        need(81 * donor == 64 * original - 73 and donor < original, "source formula")
    result["unequal_early_head"] = {"original": "91+10368*u", "donor": "71+8192*u",
                                     "Theta": "81/64", "incoming_word": v,
                                     "incoming_conductor": 3**9}

    for original in (27, 63728127, 12235060455):
        x, w = original, ""
        for _ in range(original.bit_length()):
            w += str(x % 2)
            x = (3*x+1)//2 if x % 2 else x//2
        need("00" not in w, "proposed O-to-even branch test vacuous on first bit-length")
    result["isolated_zero_record_prefixes"] = [27, 63728127, 12235060455]

    for k in range(1, 25):
        n = 2**k - 1
        need(actual(n, "1" * k) == 3**k - 1, "near-resolvent row obstruction")
    result["near_resolvent_family"] = "2^k-1 --1^k--> 3^k-1, clock (3/2)^k"
    return result
