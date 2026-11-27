"""All positive offsets optimized exactly at each tested power of three.

For each exponent a, enumerating dyadic valuations K and the least positive
offset at that exact K optimizes over every positive odd offset c. Only the
power-of-three exponent is truncated; the written asymptotic proof is separate.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

MODULE_DIR = Path(__file__).resolve().parent
BASE = MODULE_DIR.parent / 'output'
BASE.mkdir(exist_ok=True)
CHECKS = 0


def check(ok: bool, label: str) -> None:
    global CHECKS
    CHECKS += 1
    if not ok:
        raise AssertionError(label)


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def ratio(a: int, c: int, k: int, kap: Fraction) -> Fraction:
    exponent = kap.denominator * k - kap.numerator * a
    if exponent >= 0:
        return Fraction(1 << exponent, c ** kap.denominator)
    return Fraction(1, (c ** kap.denominator) << -exponent)


def priced(m: int, a_max: int, kap: Fraction) -> tuple[Fraction, tuple[int, int, int]]:
    # a=0,c=1 guarantees score >= 1, so offsets c>=3^a*m never improve it.
    best = Fraction(1)
    witness = (0, 1, v2(m + 1))
    q = m
    for a in range(a_max + 1):
        power = 2
        for k in range(1, q.bit_length() + 1):
            c = (power - q) % (2 * power)
            check(c > 0 and c % 2 == 1 and v2(q + c) == k, "least exact offset")
            candidate = ratio(a, c, k, kap)
            if candidate > best:
                best, witness = candidate, (a, c, k)
            power *= 2
        q *= 3
    return best, witness


def inverse_exponents(d: int):
    h = 2 ** (d - 1)
    pole = d + h
    period = 2 * 3 ** (pole - 1)
    return h, pole, period


def main() -> None:
    rows = []
    kap = Fraction(1, 2)
    # Positive and negative rational limit families with the same denominator.
    for n in (16, 32, 64, 128):
        for c in (-1, 1):
            m = 2**n + c
            val, witness = priced(m, 100, kap)
            check(val >= 1, "positive potential")
            if c == -1:
                check(val == Fraction(1 << (2*n)), "negative-pole exact first test")
                check(witness == (0, 1, n), "negative-pole witness")
            rows.append({"family": "negative_pole" if c < 0 else "positive_limit",
                         "N": n, "a_max": 100, "witness": witness,
                         "score_ratio_bits": val.numerator.bit_length()-val.denominator.bit_length()})
    # Both signs of the proposed reset drift.
    d = 2
    for length in (29, 83, 191):
        const = 2**(d+1) + 3**d
        n = length + d + 2
        m0, r0 = divmod(2**n - const, 3**(2*d))
        m1, r1 = divmod(2**(length+1) - 1, 3**d)
        check(not r0 and not r1, "upward-jump integer banks")
        v0, w0 = priced(m0, 100, kap)
        v1, w1 = priced(m1, 100, kap)
        predicted0 = ratio(2*d, const, n, kap)
        predicted1 = ratio(d, 1, length+1, kap)
        # Small parameters need not yet be past the ineffective asymptotic threshold.
        check(v0 >= predicted0 and v1 >= predicted1, "resonant lower values")
        rows.append({"family": "upward_reset", "d": d, "L": length,
                     "before_witness": w0, "after_witness": w1,
                     "before_matches_pole": v0 == predicted0,
                     "after_matches_pole": v1 == predicted1,
                     "a_max": 100})
    for d in (2, 3):
        h, pole, period = inverse_exponents(d)
        for repeats in (1, 2):
            length = period * repeats
            m0, r0 = divmod(2**length - 1, 3**pole)
            m1, r1 = divmod(2**(length-d-1) + (3**h-1)//2**(d+1), 3**h)
            check(not r0 and not r1 and m0 % 2 == m1 % 2 == 1,
                  "downward-jump integer banks")
            check(3**d*m0+1 == 2**(d+1)*m1, "fixed-depth actual reset")
            check(v2(3**d*m0-1) == 1, "gap is one")
            v0, w0 = priced(m0, 24, kap)
            v1, w1 = priced(m1, 24, kap)
            check(v0 >= ratio(pole, 1, length, kap), "initial high resonance")
            rows.append({"family": "downward_reset", "d": d, "L": length,
                         "before_witness": w0, "after_witness": w1,
                         "a_max": 24, "before_ratio_bits": v0.numerator.bit_length()-v0.denominator.bit_length(),
                         "after_ratio_bits": v1.numerator.bit_length()-v1.denominator.bit_length()})
    # An arbitrary number of fixed-depth resets, all at the same original bank.
    for d, resets in ((2, 2), (2, 3), (3, 2)):
        A, B = 3**d, 2**(d+1)
        carries = [0]
        for j in range(1, resets+2):
            carries.append(A*carries[-1] + B**(j-1))
        modulus = A**(resets+1)
        target = carries[resets+1]*pow(B**resets,-1,modulus) % modulus
        value, length = 1, 0
        while value != target:
            length += 1
            value = 2*value % modulus
            check(length <= 2*3**(d*(resets+1)-1), "constant-chain residue exists")
        if length < 10:
            length += 2*3**(d*(resets+1)-1)
        banks = []
        for j in range(resets+1):
            s = resets-j
            m, rem = divmod(B**s*2**length-carries[s+1],A**(s+1))
            check(not rem and m>0 and m%2==1,"constant-chain bank is positive odd integer")
            banks.append(m)
        for j in range(resets):
            check(A*banks[j]+1 == B*banks[j+1], "complete constant-depth recurrence")
            check(v2(A*banks[j]-1)==1, "constant chain gap one")
        # The fixed-power all-offset test is enough to check the claimed poles;
        # their eventual global optimality is supplied by (B14), not the scan.
        before, wb = priced(banks[0], d*(resets+1)+2, kap)
        after, wa = priced(banks[-1], d*(resets+1)+2, kap)
        check(before >= ratio(d*(resets+1),carries[resets+1],length+(d+1)*resets,kap),
              "original-bank pole belongs to exact family")
        check(after >= ratio(d,1,length,kap), "terminal-bank pole belongs to exact family")
        rows.append({"family":"constant_depth_chain", "d":d,"resets":resets,
                     "L":length,"before_witness":wb,"after_witness":wa,
                     "a_max":d*(resets+1)+2})
    for n in (8, 16, 32, 64):
        c = 2**n - 1
        check(Fraction(2**(2*n), c) > 2**n, "subcritical half-log price diverges at M=1")
    out = {"checks": CHECKS, "kappa": str(kap), "rows": rows,
           "scope": "All offsets at the stated exponent cutoff; no inferred all-exponent upper bound."}
    (BASE / "priced_resonance_results.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
