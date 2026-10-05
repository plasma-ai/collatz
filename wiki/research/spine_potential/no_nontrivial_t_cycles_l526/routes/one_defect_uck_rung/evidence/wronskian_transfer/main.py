#!/usr/bin/env python3
"""The Wronskian transfer of the one-defect rung: exact checks and cover table.

The route's decomposition of record (see ``../../wronskian_transfer.md``)
reads the six-monomial collapse as

    D(C) rho(C' C^{m-1}) = r_C Delta + 3^{(m-1)k} W,
    W := r_{C'} D(C) - r_C D(C'),   r_X := 3^{|X|} - 2^{|X|},

so that Delta | rho forces Delta | W with W free of m and of the defect
position.  Everything here is exact integer arithmetic on freshly generated
data; nothing is read from an archive.  Checks:

1.  general Wronskian identity D(u) rho(vu) = rho(u) D(vu) + 3^{|u|} W(u,v)
    and the rotation congruence 2^{A(v)} rho(uv) == 3^{|v|} rho(vu) (mod D)
    on seeded random word pairs;
2.  the specialization to the one-defect word at b0 = 1, exhaustively on the
    bounded-K core (m >= 2, k,k' >= 1, K = (m-1)k + k', 1 <= h,h' <=
    floor(log2 3^K), (k',h') != (k,h), Delta > 0) and on a seeded box far
    outside it;
3.  nonvanishing and 2-adic valuation of W: v_2(W) = min(k,k') when k != k',
    and k + min(h,h') when k = k', on the core and the outside box;
4.  Theorem A: on every core tuple with D(C) > 0 and D(C') > 0, and on a
    seeded large-parameter sample (m up to 300), Delta > |W| -- a violation
    is a hard failure;
5.  Theorem B: on every core tuple with D(C) > 0 > D(C') whose predecessor
    cell Delta_{m-1} is positive, and on a seeded large-parameter sample,
    Delta > |W|;
6.  the (7,11) twin control on the Delta < 0 side: W = 3336 = (-24)(-139),
    v_2(W) = 3, and the three residue predicates R2/R3/RD hold at the
    genuine cycle element x = -17; Delta_3 = 72023 makes m*=3, showing
    that Theorem B's threshold conclusion requires a positive cell;
7.  mirror control: at Delta < 0 cells of the core (K <= 12) the tuples with
    Delta | rho are exactly the two descriptions of the 17-cycle's cyclic
    word, and every residue predicate passes on each of them;
8.  the cover table over the core and over the census parameter box
    (m <= 8, k,h <= 6, |kappa|,|eta| <= 4): one row per cyclic word, with
    stratum, Theorem A kill, Theorem B kill, size survival, residue survival,
    Delta | W and Delta | rho; zero W-divisible and zero rho-divisible rows,
    and every (+,+) row killed by A, every above-threshold (+,-) row by B;
9.  the uniform m>=92 closure's rational constants, exact mixed-sign
    conductor estimates, initial 2-adic depth, and the CRT interval test
    against direct signed-integer predicates. No finite scan is used to
    prove the universal closure; its argument is in uniform_closure.md.

Runtime: several seconds in full mode (core K <= 16), about a second
with --quick (core K <= 12). Standard library plus tools.Checker; no RNG
beyond seeded random; no Python assert statements.  Writes
output/cover_table.json (disposable).
"""

from __future__ import annotations

import json
import random
import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

GENERAL_SEED = 5262001
GENERAL_COUNT = 400
OUTSIDE_SEED = 5262002
OUTSIDE_COUNT = 400
LARGE_SEED = 5262003
LARGE_COUNT = 600
MIRROR_K_MAX = 12
CORE_K_FULL = 16
CORE_K_QUICK = 12
BOX = {"m": 8, "k": 6, "h": 6, "defect": 4}
SPEC_PATH = Path(__file__).parent / "assets" / "cover_spec.json"


# --------------------------------------------------------------- primitives

def rho(word):
    """Carry sum rho(w) = SUM_i 3^{K-1-i} 2^{E_i}."""
    K = len(word)
    total = 0
    prefix = 0
    for index in range(K):
        total += 3 ** (K - 1 - index) * 2**prefix
        prefix += word[index]
    return total


def conductor(word):
    return 2 ** sum(word) - 3 ** len(word)


def circuit(k, h):
    return (1,) * (k - 1) + (h + 1,)


def h_cap(K):
    """floor(log2 3^K) by bit length (exact)."""
    return (3**K).bit_length() - 1


def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1


def wronskian(k, h, kp, hp):
    """W = r_{C'} D(C) - r_C D(C')."""
    DC = 2 ** (k + h) - 3**k
    DCp = 2 ** (kp + hp) - 3**kp
    rC = 3**k - 2**k
    rCp = 3**kp - 2**kp
    return rCp * DC - rC * DCp


def cell(m, k, h, kp, hp):
    K = (m - 1) * k + kp
    A = (m - 1) * (k + h) + kp + hp
    return K, A, 2**A - 3**K


def core(K_min, K_max, sign=1):
    """Tuples (K, A, Delta, m, k, h, k', h') of the bounded-K core with
    sign(Delta) = sign; the excess cap is the tail lemma's complement."""
    for K in range(K_min, K_max + 1):
        cap = h_cap(K)
        three = 3**K
        for m in range(2, K + 1):
            for k in range(1, K):
                if (m - 1) * k > K - 1:
                    break
                kp = K - (m - 1) * k
                for h in range(1, cap + 1):
                    for hp in range(1, cap + 1):
                        if (kp, hp) == (k, h):
                            continue
                        A = K + (m - 1) * h + hp
                        Delta = 2**A - three
                        if Delta * sign > 0:
                            yield K, A, Delta, m, k, h, kp, hp


def residue_predicates(m, k, h, kp, hp, A, j):
    """R2, R3, RD as necessary conditions on j = W/Delta (see the sketch)."""
    DC = 2 ** (k + h) - 3**k
    rC = 3**k - 2**k
    # R2: v_2(2^k (2^h - 1) + 3^{(m-1)k} j) = k' exactly
    r2 = v2(2**k * (2**h - 1) + 3 ** ((m - 1) * k) * j) == kp
    # R3: j == 2^{k+k'-A} (2^{h'} - 2^h)  (mod 3^{min(k,k')})
    mod3 = 3 ** min(k, kp)
    target = (pow(2, k + kp, mod3) * pow(2, -A, mod3) * (2**hp - 2**h)) % mod3
    r3 = j % mod3 == target
    # Full RD: the remaining ordinary-integrality condition, not its weaker
    # automatic consequence modulo |D(C)|/gcd(D(C), D(C')).
    modD = abs(DC)
    rd = (j * 3 ** ((m - 1) * k) + rC) % modD == 0
    return r2, r3, rd


def necessary_j_class(m, k, h, kp, hp, A, W):
    """The exact CRT class for R2, v_2(j)=v_2(W), R3, and full RD.

    Return None for incompatible power-of-two congruences, else (r, M).
    This is only a necessary class, not the equation j Delta = W itself.
    """
    v = v2(W)
    power3 = 3 ** ((m - 1) * k)
    mod2 = 2 ** (kp + 1)
    target2 = ((2**kp - 2**k * (2**h - 1)) * pow(power3, -1, mod2)) % mod2
    modv, targetv = 2 ** (v + 1), 2**v
    if (target2 - targetv) % min(mod2, modv):
        return None
    if modv > mod2:
        target2, mod2 = targetv, modv
    mod3 = 3 ** min(k, kp)
    target3 = (pow(2, k + kp - A, mod3) * (2**hp - 2**h)) % mod3
    modD = abs(2 ** (k + h) - 3**k)
    targetD = (-(3**k - 2**k) * pow(power3, -1, modD)) % modD
    residue, modulus = target2, mod2
    for target, new_modulus in ((target3, mod3), (targetD, modD)):
        correction = ((target - residue) * pow(modulus, -1, new_modulus)) % new_modulus
        residue += modulus * correction
        modulus *= new_modulus
    return residue, modulus


def some_j_survives(m, k, h, kp, hp, A, Delta, W):
    """Signed interval/CRT test, including the exact valuation of j."""
    joined = necessary_j_class(m, k, h, kp, hp, A, W)
    bound = abs(W) // Delta
    if joined is None or bound < 1:
        return False
    residue, modulus = joined
    lo, hi = (1, bound) if W > 0 else (-bound, -1)
    first = residue + ((lo - residue + modulus - 1) // modulus) * modulus
    return first <= hi


def closure_certificate(s_min=91, width_a=10, width_b=14):
    """Rational constants in the universal closure, evaluated at the lower
    endpoint. The page proves their monotone/linear validity for all s>=s_min.
    The exact cutoff margins are pinned for the retained width constants;
    the derivative guards separately certify growth beyond each cutoff.
    A failed certificate does not refute the theorem at smaller parameters.
    """
    lower, upper = Fraction(3, 2), Fraction(8, 5)
    s = Fraction(s_min)
    if s <= upper or lower * s <= 2:
        return {"positive denominators": False}
    Lp, Ln = width_a + 8 * width_b, width_a + 9 * width_b
    return {
        "alpha brackets by integer powers": 3**2 > 2**3 and 3**5 < 2**8,
        "width majorant": width_a >= 10 and width_b >= 14,
        "P2 coefficient of k": upper * (s - 1) / (s - upper) < 2,
        "P2 coefficient of L": (upper - 1) / (s - upper) < Fraction(1, 100),
        "P3 ratio": (s + 2) / (lower * s - 2) < Fraction(7, 10),
        "P3 final coefficient": Fraction(101, 100) * Fraction(17, 10) < 2,
        "positive cutoff value": 256 > 2 * Lp,
        "positive cutoff exact margin": 256 - 2 * Lp == 12,
        "positive cutoff derivative": 256 > 4 * width_b,
        "positive contradiction": lower * s - 2 > Fraction(101, 100) * Lp,
        "N2 final coefficient": 1 + upper * (s + 1) / (s - upper) < 3,
        "negative cutoff value": 512 > 3 * Ln,
        "negative cutoff exact margin": 512 - 3 * Ln == 104,
        "negative cutoff derivative": 512 > 6 * width_b,
        "negative contradiction": 2 * s - upper > Ln,
    }


# ------------------------------------------------------------------- checks

def check_general_identity(checker):
    rng = random.Random(GENERAL_SEED)
    identity_ok = True
    rotation_ok = True
    for _ in range(GENERAL_COUNT):
        u = [rng.randint(1, 6) for _ in range(rng.randint(1, 30))]
        v = [rng.randint(1, 6) for _ in range(rng.randint(1, 30))]
        Du, Dv = conductor(u), conductor(v)
        ru, rv = rho(u), rho(v)
        vu = v + u
        uv = u + v
        Dw = conductor(vu)
        W = rv * Du - ru * Dv
        if Du * rho(vu) != ru * Dw + 3 ** len(u) * W:
            identity_ok = False
        if Dw != 0 and (2 ** sum(v) * rho(uv) - 3 ** len(v) * rho(vu)) % Dw:
            rotation_ok = False
    checker.check("general Wronskian identity on seeded word pairs", identity_ok)
    checker.check("rotation congruence on seeded word pairs", rotation_ok)


def check_specialization_and_valuation(checker, K_max):
    identity_ok = True
    nonzero_ok = True
    valuation_ok = True
    depth_ok = True
    counted = 0
    for K, A, Delta, m, k, h, kp, hp in core(2, K_max):
        counted += 1
        W = wronskian(k, h, kp, hp)
        word = circuit(kp, hp) + circuit(k, h) * (m - 1)
        DC = 2 ** (k + h) - 3**k
        depth_ok = depth_ok and v2(rho(word) + Delta) == kp
        if DC * rho(word) != (3**k - 2**k) * Delta + 3 ** ((m - 1) * k) * W:
            identity_ok = False
        if W == 0:
            nonzero_ok = False
        elif v2(W) != (min(k, kp) if k != kp else k + min(h, hp)):
            valuation_ok = False
    rng = random.Random(OUTSIDE_SEED)
    outside = 0
    while outside < OUTSIDE_COUNT:
        m = rng.randint(2, 40)
        k, h = rng.randint(1, 40), rng.randint(1, 60)
        kp, hp = rng.randint(1, 40), rng.randint(1, 60)
        if (kp, hp) == (k, h):
            continue
        outside += 1
        K, A, Delta = cell(m, k, h, kp, hp)
        W = wronskian(k, h, kp, hp)
        word = circuit(kp, hp) + circuit(k, h) * (m - 1)
        DC = 2 ** (k + h) - 3**k
        if DC * rho(word) != (3**k - 2**k) * Delta + 3 ** ((m - 1) * k) * W:
            identity_ok = False
        if W == 0:
            nonzero_ok = False
        elif v2(W) != (min(k, kp) if k != kp else k + min(h, hp)):
            valuation_ok = False
    checker.check(
        f"one-defect specialization exact on core K <= {K_max} "
        f"({counted} tuples) and {outside} outside samples",
        identity_ok,
    )
    checker.check("W != 0 on every tested defect", nonzero_ok)
    checker.check("v_2(W) formula on every tested defect", valuation_ok)
    checker.check("initial block depth v_2(rho+Delta)=k' on the core", depth_ok)
    return counted


def check_closure_and_crt(checker, K_max):
    spec = json.loads(SPEC_PATH.read_text())
    parameters = spec["closure"]
    checker.check("closure: exact m and width scope", parameters == {"s_min": 91, "width_a": 10, "width_b": 14})
    certificate = closure_certificate(**parameters)
    checker.check("uniform m>=92 closure: exact rational certificate", all(certificate.values()), str(certificate))
    low_endpoint = closure_certificate(s_min=75)
    wide_bound = closure_certificate(width_b=28)
    checker.check(
        "closure certificate rejects an insufficient endpoint and a wider bound",
        not low_endpoint["positive contradiction"]
        and not wide_bound["positive cutoff value"]
        and not wide_bound["negative cutoff value"],
    )
    algebra_ok = True
    window_ok = True
    for K, A, Delta, m, k, h, kp, hp in core(2, K_max):
        N, T = 2 ** (k + h), 3**k
        D, Dp = N - T, 2 ** (kp + hp) - 3**kp
        if D * Dp >= 0:
            continue
        W = wronskian(k, h, kp, hp)
        j = Fraction(W, Delta)
        B = Fraction(2**A, Delta)
        V = N - 2**k + T ** (m - 1) * j
        if D > 0:
            algebra_ok = algebra_ok and 0 < j < N * (B - 1) / T ** (m - 1) and 0 < V < N * B
        else:
            algebra_ok = algebra_ok and 0 < -j < T * B / N ** (m - 1) and 0 < -V < T**m * B / N ** (m - 1)
            if m >= 3 and Delta <= abs(W):
                window_ok = window_ok and 13 * Delta * N ** (m - 1) < 16 * 3 ** (K + k)
    checker.check("mixed-sign conductor bounds for rational j and V on the core", algebra_ok)
    checker.check("negative-conductor relative-width window on core survivors", window_ok)

    rng = random.Random(5262004)
    crt_ok = True
    for _ in range(240):
        m = rng.randint(2, 8)
        k, h, kp, hp = (rng.randint(1, 8) for _ in range(4))
        if (k, h) == (kp, hp):
            hp += 1
        K, A, Delta = cell(m, k, h, kp, hp)
        W = wronskian(k, h, kp, hp)
        joined = necessary_j_class(m, k, h, kp, hp, A, W)
        for j in range(-96, 97):
            direct = j != 0 and v2(j) == v2(W) and all(residue_predicates(m, k, h, kp, hp, A, j))
            by_crt = joined is not None and (j - joined[0]) % joined[1] == 0
            if direct != by_crt:
                crt_ok = False
        # Include an interval with a known congruence-class member, not only
        # short intervals where both predicates are usually false.
        if joined is not None:
            r, modulus = joined
            signed = r if W > 0 else r - modulus
            crt_ok = crt_ok and signed != 0 and v2(signed) == v2(W)
            crt_ok = crt_ok and all(residue_predicates(m, k, h, kp, hp, A, signed))
        if Delta > 0 and abs(W) // Delta <= 2000:
            bound = abs(W) // Delta
            interval = range(1, bound + 1) if W > 0 else range(-bound, 0)
            direct_hit = any(v2(j) == v2(W) and all(residue_predicates(m, k, h, kp, hp, A, j)) for j in interval)
            crt_ok = crt_ok and direct_hit == some_j_survives(m, k, h, kp, hp, A, Delta, W)
    checker.check("CRT class and signed interval agree with direct predicates", crt_ok)


def check_theorems(checker, K_max):
    a_ok = True
    b_ok = True
    a_count = 0
    b_count = 0
    for K, A, Delta, m, k, h, kp, hp in core(2, K_max):
        DC = 2 ** (k + h) - 3**k
        DCp = 2 ** (kp + hp) - 3**kp
        W = wronskian(k, h, kp, hp)
        if DC > 0 and DCp > 0:
            a_count += 1
            if Delta <= abs(W):
                a_ok = False
        elif DC > 0 and DCp < 0:
            previous = 2 ** (A - k - h) - 3 ** (K - k)
            if previous > 0:
                b_count += 1
                if Delta <= abs(W):
                    b_ok = False
    rng = random.Random(LARGE_SEED)
    large_a = 0
    large_b = 0
    while large_a < LARGE_COUNT or large_b < LARGE_COUNT:
        m = rng.randint(2, 300)
        k, h = rng.randint(1, 30), rng.randint(1, 50)
        kp, hp = rng.randint(1, 30), rng.randint(1, 50)
        if (kp, hp) == (k, h):
            continue
        DC = 2 ** (k + h) - 3**k
        DCp = 2 ** (kp + hp) - 3**kp
        K, A, Delta = cell(m, k, h, kp, hp)
        W = wronskian(k, h, kp, hp)
        if DC > 0 and DCp > 0 and large_a < LARGE_COUNT:
            large_a += 1
            if not Delta > abs(W):
                a_ok = False
        elif DC > 0 and DCp < 0 and Delta > 0 and large_b < LARGE_COUNT:
            previous = 2 ** (A - k - h) - 3 ** (K - k)
            if previous > 0:
                large_b += 1
                if not Delta > abs(W):
                    b_ok = False
    checker.check(
        f"Theorem A: Delta > |W| on all {a_count} (+,+) core tuples and "
        f"{large_a} large samples",
        a_ok,
    )
    checker.check(
        f"Theorem B: Delta > |W| on all {b_count} above-threshold (+,-) core "
        f"tuples and {large_b} large samples",
        b_ok,
    )


def check_twin(checker):
    m, k, h, kp, hp = 2, 3, 3, 4, 1
    K, A, Delta = cell(m, k, h, kp, hp)
    W = wronskian(k, h, kp, hp)
    word = circuit(kp, hp) + circuit(k, h) * (m - 1)
    carry = rho(word)
    x = carry // Delta
    ok = (K, A, Delta, W) == (7, 11, -139, 3336) and carry % Delta == 0 and x == -17
    ok = ok and W % Delta == 0 and W // Delta == -24 and v2(W) == 3
    ok = ok and cell(m + 1, k, h, kp, hp)[2] == 72023
    checker.check("twin control: W = 3336 = (-24)(-139), x = -17; m*=3", ok)
    if ok:
        j = W // Delta
        ok2 = (2 ** (k + h) - 3**k) * x == (3**k - 2**k) + 3 ** ((m - 1) * k) * j
        r2, r3, rd = residue_predicates(m, k, h, kp, hp, A, j)
        checker.check("twin control: D(C) x = r_C + 3^{(m-1)k} j", ok2)
        checker.check("twin control: R2, R3, RD hold at the genuine hit", r2 and r3 and rd)


def check_mirror(checker):
    hits = []
    predicates_ok = True
    for K, A, Delta, m, k, h, kp, hp in core(2, MIRROR_K_MAX, sign=-1):
        word = circuit(kp, hp) + circuit(k, h) * (m - 1)
        r = rho(word)
        if r % Delta:
            continue
        hits.append((m, k, h, kp, hp))
        W = wronskian(k, h, kp, hp)
        if W % Delta:
            predicates_ok = False
            continue
        j = W // Delta
        if not all(residue_predicates(m, k, h, kp, hp, A, j)):
            predicates_ok = False
    checker.check(
        f"mirror control: Delta < 0 hits at K <= {MIRROR_K_MAX} are exactly the "
        "17-cycle's two descriptions",
        sorted(hits) == [(2, 3, 3, 4, 1), (2, 4, 1, 3, 3)],
        str(hits),
    )
    checker.check("mirror control: transfer and R2/R3/RD hold on every hit", predicates_ok)


def cover_row(m, k, h, kp, hp):
    K, A, Delta = cell(m, k, h, kp, hp)
    DC = 2 ** (k + h) - 3**k
    DCp = 2 ** (kp + hp) - 3**kp
    W = wronskian(k, h, kp, hp)
    stratum = ("p" if DC > 0 else "m") + ("p" if DCp > 0 else "m")
    previous = 2 ** (A - k - h) - 3 ** (K - k)
    size_survivor = Delta <= abs(W)
    row = {
        "m": m, "k": k, "h": h, "kp": kp, "hp": hp, "K": K, "A": A,
        "stratum": stratum,
        "A_kill": stratum == "pp" and not size_survivor,
        "B_kill": stratum == "pm" and previous > 0 and not size_survivor,
        "size_survivor": size_survivor,
        "residue_survivor": (
            size_survivor and some_j_survives(m, k, h, kp, hp, A, Delta, W)
        ),
        "W_divisible": W % Delta == 0,
        "rho_divisible": (
            rho(circuit(kp, hp) + circuit(k, h) * (m - 1)) % Delta == 0
        ),
    }
    return row


def check_cover(checker, K_max):
    membership = {}

    def add(m, k, h, kp, hp, domain):
        key = (m, k, h, kp, hp)
        if m == 2:
            key = min(key, (m, kp, hp, k, h))
        membership.setdefault(key, set()).add(domain)

    raw_core = 0
    for K, A, Delta, m, k, h, kp, hp in core(2, K_max):
        add(m, k, h, kp, hp, "core")
        raw_core += 1
    raw_box = 0
    for m in range(2, BOX["m"] + 1):
        for k in range(1, BOX["k"] + 1):
            for h in range(1, BOX["h"] + 1):
                for kappa in range(-BOX["defect"], BOX["defect"] + 1):
                    for eta in range(-BOX["defect"], BOX["defect"] + 1):
                        kp, hp = k + kappa, h + eta
                        if (kappa, eta) == (0, 0) or kp < 1 or hp < 1:
                            continue
                        if cell(m, k, h, kp, hp)[2] <= 0:
                            continue
                        add(m, k, h, kp, hp, "parameter_box")
                        raw_box += 1
    rows = []
    for key, domains in sorted(membership.items()):
        row = cover_row(*key)
        row["domains"] = sorted(domains)
        rows.append(row)
    counts = {
        "rows": len(rows),
        "raw_core_descriptions": raw_core,
        "raw_box_descriptions": raw_box,
        "core_words": sum("core" in r["domains"] for r in rows),
        "box_words": sum("parameter_box" in r["domains"] for r in rows),
        "overlap_words": sum(len(r["domains"]) == 2 for r in rows),
        "strata": {s: sum(r["stratum"] == s for r in rows) for s in ("pp", "pm", "mp", "mm")},
        "A_kill": sum(r["A_kill"] for r in rows),
        "B_kill": sum(r["B_kill"] for r in rows),
        "size_survivors": sum(r["size_survivor"] for r in rows),
        "residue_survivors": sum(r["residue_survivor"] for r in rows),
        "W_divisible": sum(r["W_divisible"] for r in rows),
        "rho_divisible": sum(r["rho_divisible"] for r in rows),
        "size_survivor_m_histogram": {},
    }
    for r in rows:
        if r["size_survivor"]:
            key = str(r["m"])
            counts["size_survivor_m_histogram"][key] = (
                counts["size_survivor_m_histogram"].get(key, 0) + 1
            )
    checker.check("cover: zero rho-divisible rows", counts["rho_divisible"] == 0)
    checker.check("cover: zero W-divisible rows", counts["W_divisible"] == 0)
    checker.check(
        "cover: every (+,+) row is killed by Theorem A",
        counts["A_kill"] == counts["strata"]["pp"],
    )
    checker.check(
        "cover: no (-,-) row at Delta > 0",
        counts["strata"]["mm"] == 0,
    )
    checker.check(
        "cover: every size survivor lies in a mixed stratum",
        all(r["stratum"] in ("pm", "mp") for r in rows if r["size_survivor"]),
    )
    spec = json.loads(SPEC_PATH.read_text())
    mode = "quick" if K_max == CORE_K_QUICK else "full"
    checker.check("cover: bounds match the retained specification", spec["box"] == BOX and spec["core_K"][mode] == K_max)
    expected = spec["expected_counts"][mode]
    checker.check("cover: exact canonical-domain counts", counts == expected, str(counts))
    necklaces = set()
    for row in rows:
        word = circuit(row["kp"], row["hp"]) + circuit(row["k"], row["h"]) * (row["m"] - 1)
        necklaces.add(min(word[i:] + word[:i] for i in range(len(word))))
    checker.check("cover: canonical keys give distinct literal cyclic words", len(necklaces) == len(rows))
    output = Path(__file__).parent / "output"
    output.mkdir(parents=True, exist_ok=True)
    (output / "cover_table.json").write_text(
        json.dumps({"counts": counts, "rows": rows}, indent=1) + "\n"
    )
    print(
        "COVER "
        + " ".join(f"{key}={value}" for key, value in counts.items() if key != "strata")
        + f" strata={counts['strata']}"
    )
    return counts


def main():
    parser = evidence_parser(
        "Wronskian transfer of the one-defect rung: exact checks and cover table."
    )
    args = parser.parse_args()
    K_max = CORE_K_QUICK if args.quick else CORE_K_FULL
    checker = Checker()
    check_general_identity(checker)
    check_specialization_and_valuation(checker, K_max)
    check_theorems(checker, K_max)
    check_twin(checker)
    check_mirror(checker)
    check_closure_and_crt(checker, K_max)
    check_cover(checker, K_max)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
