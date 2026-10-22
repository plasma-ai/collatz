"""Checks for the Syracuse-measure form of the inverse rate.

The identities and their unbounded consequences are proved on
syracuse_measure.md. Word sets, cycles, child recursions and the
barrier identity are checked with integers and rational numbers. The
constants use 40-digit mpmath arithmetic. The complete-depth profile of
T_u^m 1 on every residue modulo 3^m is a double-precision illustration;
it certifies no rate.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

import mpmath
import numpy as np

WORD_DEPTH, WORD_TOP = 5, 8
PROFILE_DEPTH, PROFILE_TOP = 11, 64
BIAS_TILTS = (1.1, 1.2, 1.7, 1.9, 2.5, 4.0)
BIAS_INTERVALS = (81, 162, 243, 486, 729)
MINUS_CYCLES = ((1,), (5, 7), (17, 25, 37, 55, 41, 61, 91))


def words_from(root: int, depth: int, top: int, sign: int = 1) -> dict[tuple[int, ...], int]:
    """Return every inverse word of the given depth with exponents at most top.

    The inverse step of 3x+sign is y -> (2^a y - sign)/3; a word is kept
    when every step is integral, and is mapped to its endpoint.
    """
    found: dict[tuple[int, ...], int] = {}
    stack: list[tuple[tuple[int, ...], int]] = [((), root)]
    while stack:
        word, y = stack.pop()
        if len(word) == depth:
            found[word] = y
            continue
        for a in range(1, top + 1):
            child, remainder = divmod((y << a) - sign, 3)
            if remainder == 0:
                stack.append(((*word, a), child))
    return found


def residue_sum(word: tuple[int, ...]) -> int:
    """Return S_m=sum 3^i 2^(-(a_0+...+a_i)) modulo 3^m, m the word length."""
    modulus = 3 ** len(word)
    total, exponent = 0, 0
    for i, a in enumerate(word):
        exponent += a
        total += 3**i * pow(2, -exponent, modulus)
    return total % modulus


def real_sum(word: tuple[int, ...]) -> Fraction:
    """Return the same series as a real rational number."""
    total, exponent = Fraction(0), 0
    for i, a in enumerate(word):
        exponent += a
        total += Fraction(3**i, 2**exponent)
    return total


def odd_minus_step(z: int) -> tuple[int, int]:
    """Return the odd image of z under 3x-1 and the removed power of two."""
    w, e = 3 * z - 1, 0
    while w % 2 == 0:
        w //= 2
        e += 1
    return w, e


def residue_profile(u: float, depth: int, top: int) -> list[np.ndarray]:
    """Return F_m=T_u^m 1 on Z/3^m for 1<=m<=depth, exponents at most top.

    F_m(x)=sum_a (3/2^a)^u F_(m-1)((2^a x-1)/3 mod 3^(m-1)) over the a with
    2^a x=1 mod 3. Before floating-point rounding, the truncation is a lower
    bound. Its omitted mass at any root is at most m*lambda_u^m*2^(-u*top),
    where lambda_u=3^u/(2^u-1), by summing all unrestricted omitted words.
    This is an absolute bound, not a relative row error.
    """
    profiles, previous = [], np.ones(1)
    for m in range(1, depth + 1):
        modulus = 3**m
        x = np.arange(modulus, dtype=np.int64)
        current = np.zeros(modulus)
        for a in range(1, top + 1):
            t = (pow(2, a, modulus) * x) % modulus
            mask = t % 3 == 1
            current[mask] += (3.0 / 2.0**a) ** u * previous[(t[mask] - 1) // 3]
        profiles.append(current)
        previous = current
    return profiles


def class_bias(profile: np.ndarray, u: float, bound: int) -> tuple[float, float]:
    """Return the odd share and sum_k 3^(u-1) 2^((1-u)k) s_k on [0,bound).

    s_k is the share of the weight carried by the roots y with 2^k | 3y+1.
    """
    weights = profile[:bound]
    total = weights.sum()
    valuations = np.array([((3 * y + 1) & -(3 * y + 1)).bit_length() - 1 for y in range(bound)])
    shares = [weights[valuations >= k].sum() / total for k in range(1, 40)]
    gamma_bias = sum(3 ** (u - 1) * 2 ** ((1 - u) * k) * s for k, s in enumerate(shares, 1))
    return shares[0], gamma_bias


def worst_bias(profiles: list[np.ndarray], u: float) -> float:
    """Return the largest bias sum over the tested intervals with Y<3^m, 6<=m<=11."""
    return max(
        class_bias(profiles[m - 1], u, bound)[1]
        for m in range(6, PROFILE_DEPTH + 1)
        for bound in BIAS_INTERVALS
        if bound < 3**m
    )


def measure_checks() -> dict[str, bool]:
    """Check the measure identity, the controls and the digit law."""
    checks: dict[str, bool] = {}
    m, top = WORD_DEPTH, WORD_TOP
    modulus = 3**m

    # every word is admissible from exactly the residue S_m, periodically
    owner: dict[tuple[int, ...], list[int]] = {}
    periodic = barrier = True
    for root in range(1, modulus + 1):
        found = words_from(root, m, top)
        shifted = words_from(root + modulus, m, top)
        periodic = periodic and set(found) == set(shifted)
        for word, end in found.items():
            owner.setdefault(word, []).append(root)
            total = real_sum(word)
            exponent = sum(word)
            barrier = barrier and total == root - Fraction(3**m * end, 2**exponent) and total < root
    all_words = set(product(range(1, top + 1), repeat=m))
    checks["every word of length 5 with exponents at most 8 is admissible from exactly one root in [1,3^5]"] = (
        set(owner) == all_words and all(len(roots) == 1 for roots in owner.values())
    )
    checks["that root is congruent to S_5 modulo 3^5, and adding 3^5 keeps every word set"] = periodic and all(
        roots[0] % modulus == residue_sum(word) for word, roots in owner.items()
    )
    checks["each such real series equals the root minus 3^m y_m/2^A and lies below the root"] = barrier

    # negative roots of 3x+1 are positive roots of 3x-1
    mirror = all(
        {word: -end for word, end in words_from(-x, 4, top).items()} == words_from(x, 4, top, sign=-1)
        for x in range(1, 82)
    )
    checks["inverse words from -x under 3x+1 are those from x under 3x-1, endpoints negated, x<=81"] = mirror
    cycles_ok = True
    for cycle in MINUS_CYCLES:
        exponents = []
        for i, z in enumerate(cycle):
            w, e = odd_minus_step(z)
            cycles_ok = cycles_ok and w == cycle[(i + 1) % len(cycle)]
            exponents.append(e)
        cycles_ok = cycles_ok and 3 ** len(cycle) > 2 ** sum(exponents)
    checks["1, 5 and 17 lie on 3x-1 cycles of lengths 1, 2, 7 whose return weight 3^K/2^A exceeds one"] = cycles_ok

    # children of a unit form an orbit of x -> 4x+1, so their residues cycle
    children_ok = True
    for y in range(1, 20001):
        if y % 3 == 0:
            continue
        a = 2 if y % 3 == 1 else 1
        kids = [((y << (a + 2 * j)) - 1) // 3 for j in range(12)]
        children_ok = children_ok and all(
            ((y << (a + 2 * j)) - 1) % 3 == 0 and kids[j + 1] == 4 * kids[j] + 1 for j in range(11)
        )
        children_ok = children_ok and len({kid % 3 for kid in kids[:3]}) == 3
    checks["for units y<=20000, R_(a+2)(y)=4R_a(y)+1 and three successive children have distinct residues"] = (
        children_ok
    )

    # the row constants, the spine identity and the critical tilt
    mpmath.mp.dps = 40
    rows_ok = True
    for u in (mpmath.mpf("1.2"), mpmath.mpf("1.5"), mpmath.mpf("1.8"), mpmath.mpf(3)):
        lam = 3**u / (2**u - 1)
        r1 = 3**u / (4**u - 1)
        r2 = 2**u * r1
        odd = 2**u / (2**u + 1)
        rows_ok = rows_ok and abs((r1 + r2) / 3 - lam / 3) < mpmath.mpf(10) ** -35
        rows_ok = rows_ok and abs(lam * (1 - 2**-u) - mpmath.mpf(1.5) ** u) < mpmath.mpf(10) ** -35
        rows_ok = rows_ok and abs(lam * odd - r2) < mpmath.mpf(10) ** -35
    checks["rows by residue are 0, 3^u/(4^u-1), 6^u/(4^u-1), with mean gamma_u and spine (3/2)^u"] = rows_ok

    log3 = mpmath.log(3) / mpmath.log(2)

    def mean_exponent(u: mpmath.mpf) -> mpmath.mpf:
        return 2**u / (2**u - 1)

    def entropy_gap(u: mpmath.mpf) -> mpmath.mpf:
        lam = 3**u / (2**u - 1)
        entropy = u * mpmath.log(2) * mean_exponent(u) - mpmath.log(2**u - 1)
        return mpmath.log(lam) - entropy

    star = mpmath.log(log3 / (log3 - 1), 2)
    tau = mpmath.log(3**star / (2**star - 1), 3)
    gamma = 3 ** (star - 1) / (2**star - 1)
    print(f"  critical tilt u*={mpmath.nstr(star, 12)}, tau={mpmath.nstr(tau, 12)}, gamma={mpmath.nstr(gamma, 12)}")
    checks["at u* with 2^u/(2^u-1)=log_2 3 the exponent entropy equals ln Lambda_u, 1<u*<2"] = (
        abs(mean_exponent(star) - log3) < mpmath.mpf(10) ** -35
        and abs(entropy_gap(star)) < mpmath.mpf(10) ** -35
        and 1 < star < 2
        and gamma < 1
    )
    checks["ln Lambda_u minus the entropy is negative below u* and positive above it"] = all(
        entropy_gap(star - h) < 0 < entropy_gap(star + h) for h in (mpmath.mpf("0.05"), mpmath.mpf("0.5"))
    )
    epsilon = 1539 * mpmath.log(2) - 971 * mpmath.log(3)
    checks["the 971/1539 cycle has 0<epsilon/K<1/(3*238670)<1/600000"] = (
        0 < epsilon / 971 < 1 / mpmath.mpf(3 * 238670) < 1 / mpmath.mpf(600000)
    )

    # complete-depth illustration at u*
    u = float(star)
    gamma_f = float(gamma)
    profiles = residue_profile(u, PROFILE_DEPTH, PROFILE_TOP)
    checks["the residue profile has Haar mean gamma^m to relative 10^(-9) for m<=11"] = all(
        abs(f.mean() / gamma_f ** (k + 1) - 1) < 1e-9 for k, f in enumerate(profiles)
    )
    checks["the profile is at least (3/2)^(um) at -1 and (3/4)^(um) at one for m<=11"] = all(
        f[-1] >= 1.5 ** (u * (k + 1)) and f[1] >= 0.75 ** (u * (k + 1)) for k, f in enumerate(profiles)
    )
    direct_ok = True
    for root in (1, 5, 7, 11, 13, 17, 19, 23, 3**5 - 1):
        direct = sum(
            float(mpmath.mpf(3) ** (u * m) / mpmath.mpf(2) ** (u * sum(word)))
            for word in words_from(root, m, 20)
        )
        value = profiles[m - 1][root % modulus]
        direct_ok = direct_ok and value * (1 - 1e-4) <= direct <= value * (1 + 1e-12)
    checks["at nine roots the depth-5 tree sums with exponents at most 20 agree with the profile"] = direct_ok
    even_ok = True
    for k, f in enumerate(profiles[1:], 2):
        mod = 3**k
        previous = profiles[k - 2]
        for y in range(1, 1000):
            if y % 3 == 1:
                expected = 2**u * f[y % mod]
            elif y % 3 == 2:
                expected = 2**u * (f[y % mod] - 1.5**u * previous[((2 * y - 1) // 3) % (mod // 3)])
            else:
                continue
            even_ok = even_ok and abs(f[(2 * y) % mod] - expected) <= 1e-9 * max(1.0, abs(expected))
    checks["T(2y)=2^u T(y) for y=1 mod 3 and 2^u(T(y)-(3/2)^u T(R_1 y)) for y=2 mod 3, y<1000"] = even_ok
    odd_shares = [class_bias(profiles[m - 1], u, 162)[0] for m in range(6, PROFILE_DEPTH + 1)]
    bias_162 = class_bias(profiles[5], u, 162)[1]
    print(f"  odd shares at Y=162, 6<=m<=11: {[round(s, 3) for s in odd_shares]}; bias sum at (162,6): {bias_162:.4f}")
    checks["odd roots below 162 carry 0.73 to 0.79 of the weight and the bias sum at (162,6) exceeds 1.35"] = (
        all(0.73 <= s <= 0.79 for s in odd_shares) and bias_162 > 1.35
    )
    sups = []
    for f in profiles:
        averages = np.cumsum(f) / np.arange(1, len(f) + 1)
        best = int(averages[1:].argmax()) + 1
        sups.append((float(averages[best]), best + 1))
    print(f"  sup_Y Phi_m(Y)/Y for m=8..11 at u*: {[(round(s, 4), y) for s, y in sups[7:]]}")
    lam_star = float(3**star / (2**star - 1))
    checks["sup_Y Phi_m(Y)/Y is at Y=3159 for m=9 and Y=396 for m=10, and the ratio minus lambda/1188 exceeds 1.08"] = (
        sups[8][1] == 3159 and sups[9][1] == 396 and sups[9][0] / sups[8][0] - lam_star / 1188 > 1.08
    )
    orbit, exponents = [27], []
    while len(orbit) < 17:
        w, e = 3 * orbit[-1] + 1, 0
        while w % 2 == 0:
            w //= 2
            e += 1
        orbit.append(w)
        exponents.append(e)
    tail_weight = (3**13 / 2 ** sum(exponents[3:])) ** u
    heavy = sorted(range(1, 1000, 2), key=lambda y: -profiles[10][y])[:6]
    print(f"  heaviest odd roots below 1000 at depth 11: {heavy}; orbit of 27: {orbit}")
    checks["593 is the 16th odd iterate of 27 with exponent sum 21, and T^11(593) exceeds its 11-step path weight"] = (
        orbit[16] == 593
        and sum(exponents) == 21
        and profiles[10][593] >= (3**11 / 2 ** sum(exponents[5:])) ** u
        and tail_weight > 36
    )
    tilt_worst = [worst_bias(profiles, u)]
    for tilt in BIAS_TILTS:
        tilt_worst.append(worst_bias(residue_profile(tilt, PROFILE_DEPTH, PROFILE_TOP), tilt))
    print(f"  largest bias sums at u*, then u={BIAS_TILTS}: {[round(w, 3) for w in tilt_worst]}")
    checks["at seven tilts some interval of 81 to 729 roots at depth 6 to 11 has bias sum above 1.15"] = all(
        w > 1.15 for w in tilt_worst
    )
    for depth in (6, 9, 11):
        f = profiles[depth - 1]
        sums = ", ".join(f"L={L}: {f[: 3**L].sum():.4g}" for L in range(1, 5))
        print(f"  zero-run sums at m={depth} (Haar mean {gamma_f**depth:.4g}): {sums}; at -1: {f[-1]:.4g}")
    return checks
