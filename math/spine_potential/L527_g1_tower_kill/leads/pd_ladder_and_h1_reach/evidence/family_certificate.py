#!/usr/bin/env python3
"""Exact certificates for the candidate W★ schedule-family theorem.

The mathematical proof is the schedule-family section of the parent lead's
`_index.md` ("The schedule family: W★ is one member of a continuum").  This
driver checks its load-bearing identities on five independently generated
family members:

* exact greedy boundary band and two-valued rotation coding;
* P_n >= 1 and an exact polynomial peak envelope;
* the eventual pd criterion, including every gap position;
* the 2L rotation-cylinder bound and exact prefix factor counts;
* an explicit exclusion-law firing depth for three hypothetical seeds;
* formula-level unboundedness witnesses for the D_i -> infinity clause, with
  a bounded (b+5-capped) schedule as a control that must FAIL them.

All verdicts use integers or Fraction.  Finite checks are evidence for the
proof's formulas, not a replacement for its asymptotic arguments -- except
the unboundedness witnesses, which certify the schedule FORMULA at explicit
far indices and therefore reject every bounded mutation of it.

Usage:
    python3 family_certificate.py [OUTPUT.json]

With no argument, OUTPUT.json defaults to family_certificate.json beside this
script.  The script writes no other file.
"""

from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "family_certificate.json"

CHECKS: list[dict[str, object]] = []
MUTATIONS: list[dict[str, object]] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    CHECKS.append({"name": name, "ok": bool(ok), "detail": detail})
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" -- {detail}" if detail else ""))


def mutation(name: str, rejected: bool, detail: str = "") -> None:
    MUTATIONS.append({"name": name, "rejected": bool(rejected), "detail": detail})
    check(f"MUTATION FIRED: {name}", rejected, detail)


def ceil_log2(n: int) -> int:
    assert n >= 1
    return (n - 1).bit_length()


def ceil_rational_log2(n: int, p: int, q: int) -> int:
    """ceil((p/q) log_2 n), exactly, for positive p,q,n."""
    assert n >= 1 and p >= 1 and q >= 1
    target = n**p
    lo, hi = 0, p * ceil_log2(n) // q + p + q + 2
    while lo < hi:
        mid = (lo + hi) // 2
        if (1 << (q * mid)) >= target:
            hi = mid
        else:
            lo = mid + 1
    assert (1 << (q * lo)) >= target
    if lo:
        assert (1 << (q * (lo - 1))) < target
    return lo


def q_of_d(d: int) -> int:
    """q_d=floor((d log2(3/2)-1)/(3-log2(3))), by power tests."""
    q = 0
    while (1 << (3 * (q + 1) + d + 1)) <= 3 ** (d + q + 1):
        q += 1
    assert (1 << (3 * q + d + 1)) <= 3 ** (d + q)
    assert 3 ** (d + q + 1) < (1 << (3 * q + d + 4))
    return q


def schedule_depth(i: int, p: int, q: int, b: int) -> int:
    return b + ceil_rational_log2(i + 2, p, q)


def capped_schedule_depth(i: int, p: int, q: int, b: int) -> int:
    """The silent-mutation control: the schedule capped at b+5.

    Bounded, hence outside Pi -- no finite-prefix nondecrease/growth check can
    see the difference, so the unboundedness witnesses below must reject it.
    """
    return min(b + ceil_rational_log2(i + 2, p, q), b + 5)


def unboundedness_witnesses(depth, p: int, q: int, b: int,
                            floor_depth: int) -> tuple[bool, list[tuple[int, int, int]]]:
    """Formula-level certificate for the D_i -> infinity clause of Pi.

    For each target t on a ladder above the built prefix's last depth, the
    witness index is i_t = 2^e with e = ceil(q(t-b)/p): then
    (i_t + 2)^p > 2^{pe} >= 2^{q(t-b)}, so ceil((p/q) log2(i_t + 2)) >= t - b
    and depth(i_t) >= t.  A schedule bounded by ANY finite cap fails every
    target above the cap, so this row is exit-determining for unboundedness:
    the b+5-capped control must (and does) go red here.
    """
    ok = True
    rows: list[tuple[int, int, int]] = []
    for j in range(1, 8):
        t = floor_depth + 2**j
        e = (q * (t - b) + p - 1) // p
        d = depth(1 << e)
        ok &= d >= t
        rows.append((t, e, d))
    return ok, rows


def eventual_unit_index(p: int, q: int) -> int:
    """First I with a*log2((i+3)/(i+2))<1 for all i>=I."""
    i = 0
    while (i + 3) ** p >= (1 << q) * (i + 2) ** p:
        i += 1
    # The ratio (i+3)/(i+2) strictly decreases, so this one certificate is
    # an all-later certificate, not a finite-prefix extrapolation.
    return i


def build_member(p: int, q: int, b: int, min_letters: int) -> dict[str, object]:
    word = bytearray()
    blocks: list[tuple[int, int]] = []
    starts: list[int] = []
    ostarts: list[int] = []
    pow3_o = 1
    N = O = i = 0
    greedy_maximality = True
    down_mutation_breaks_band = False

    while len(word) < min_letters:
        d = schedule_depth(i, p, q, b)
        lhs = pow3_o * 3**d
        rhs = 1 << (N + d + 1)
        assert lhs >= rhs, (i, d, N, O)
        m = 0
        while lhs * 3 >= rhs * 8:
            lhs *= 3
            rhs *= 8
            m += 1
        greedy_maximality &= lhs * 3 < rhs * 8

        starts.append(N)
        ostarts.append(O)
        blocks.append((d, m))
        word.extend(b"\x01" * d)
        word.append(0)
        word.extend(b"\x01\x00\x00" * m)
        N += d + 1 + 3 * m
        O += d + m
        pow3_o *= 3 ** (d + m)

        # Replacing m by m-1 raises the new boundary beta by gamma and must
        # violate the strict upper band.  One witness suffices for the mutation.
        if m > 0 and not down_mutation_breaks_band:
            N_bad = N - 3
            O_bad = O - 1
            down_mutation_breaks_band = not (3 ** (O_bad + 1) < (1 << (N_bad + 3)))
        i += 1

    return {
        "word": bytes(word),
        "blocks": blocks,
        "starts": starts,
        "ostarts": ostarts,
        "greedy_maximality": greedy_maximality,
        "down_mutation_breaks_band": down_mutation_breaks_band,
    }


def depth_profile(word: bytes) -> list[int]:
    v = [0] * len(word)
    run = 0
    for k in range(len(word) - 1, -1, -1):
        run = run + 1 if word[k] else 0
        v[k] = run
    return v


def exact_pd_set(word: bytes) -> tuple[set[int], list[int]]:
    v = depth_profile(word)
    suffix = -(1 << 62)
    pd: set[int] = set()
    for k in range(len(word) - 1, -1, -1):
        score = 3 * v[k] - 2 * k
        if score >= suffix:
            pd.add(k)
        suffix = max(suffix, score)
    return pd, v


def factor_counts(word: bytes, limit: int, ks: list[int]) -> dict[int, int]:
    prefix = word[:limit]
    return {
        K: len({prefix[t : t + K] for t in range(0, len(prefix) - K + 1)})
        for K in ks
    }


def envelope_constant(b: int, exponent: int) -> Fraction:
    # P_peak < (8/3)(3/2)^D, D <= b + exponent*ceil(log2(i+2)),
    # and 2^ceil(log2 n) < 2n.
    return Fraction(8, 3) * Fraction(3, 2) ** b * (1 << exponent)


def phi_bound(n: int, M: int, b: int, exponent: int) -> Fraction:
    C = envelope_constant(b, exponent)
    return C * (n + 2) ** exponent * (M + Fraction(n, 3)) + 1


def first_firing_depth(M: int, b: int, exponent: int) -> int:
    K = 1
    while True:
        n = 256 * (K + 1) ** 2
        if (1 << K) + 2 > phi_bound(n, M, b, exponent):
            return K
        K += 1
        if K > 20_000:
            raise RuntimeError("firing search guard reached")


def verify_member(name: str, p: int, q: int, b: int) -> dict[str, object]:
    built = build_member(p, q, b, 70_000)
    word = built["word"]
    blocks: list[tuple[int, int]] = built["blocks"]  # type: ignore[assignment]
    starts: list[int] = built["starts"]  # type: ignore[assignment]
    ostarts: list[int] = built["ostarts"]  # type: ignore[assignment]
    I = eventual_unit_index(p, q)
    exponent = (p + q - 1) // q

    prefix = f"{name}: "
    check(prefix + "at least 70,000 letters built", len(word) >= 70_000)
    ub_ok, ub_rows = unboundedness_witnesses(
        lambda idx: schedule_depth(idx, p, q, b), p, q, b, blocks[-1][0])
    check(prefix + "D_i nondecreasing; unbounded by formula-level witnesses "
          "at explicit far indices",
          all(blocks[j][0] <= blocks[j + 1][0] for j in range(len(blocks) - 1))
          and ub_ok,
          f"D={blocks[0][0]}..{blocks[-1][0]}, blocks={len(blocks)}, "
          f"(t, log2 i_t, D(i_t)) tail={ub_rows[-3:]}")
    check(prefix + "eventual unit-step threshold is exact",
          (I + 3) ** p < (1 << q) * (I + 2) ** p
          and all(blocks[j + 1][0] - blocks[j][0] in (0, 1)
                  for j in range(I, len(blocks) - 1)),
          f"I={I}")
    check(prefix + "greedy m+1 is inadmissible at every block",
          bool(built["greedy_maximality"]))

    band = all(
        3**O >= (1 << N) and 3 ** (O + 1) < (1 << (N + 3))
        for N, O in zip(starts, ostarts)
    )
    check(prefix + "boundary band 1 <= P < 8/3", band,
          f"{len(starts)} boundaries")

    q_two_values = True
    m_lower_upper = True
    for d, m in blocks:
        qd = q_of_d(d)
        q_two_values &= m in (qd, qd + 1)
        # Integer-safe forms of (2/5)d-2 < m < (5/12)d+1.
        m_lower_upper &= 5 * (m + 2) > 2 * d and 12 * (m - 1) < 5 * d
    check(prefix + "m_i in {q_d,q_d+1}", q_two_values)
    check(prefix + "2d/5-2 < m_i < 5d/12+1", m_lower_upper)

    pow3 = 1
    floor_ok = True
    for k, bit in enumerate(word):
        if pow3 < (1 << k):
            floor_ok = False
            break
        if bit:
            pow3 *= 3
    check(prefix + "P_k >= 1 at every generated position", floor_ok,
          f"{len(word)} positions")

    C = envelope_constant(b, exponent)
    O = 0
    peak_ok = True
    for (d, m), s in zip(blocks, starts):
        k = s + d
        Op = O + d
        peak_ok &= Fraction(3**Op, 1 << k) < C * (k + 2) ** exponent
        O = Op + m
    check(prefix + "exact polynomial peak envelope", peak_ok,
          f"degree={exponent}, C={C.numerator}/{C.denominator}")

    pd, v = exact_pd_set(word)
    criterion_ok = gaps_ok = anchors_ok = True
    h_values: list[int] = []
    off_by_one_witness = False
    # The final block lacks its infinite continuation; stop two blocks early.
    for i in range(I, len(blocks) - 2):
        d, m = blocks[i]
        d2 = blocks[i + 1][0]
        s = starts[i]
        s2 = starts[i + 1]
        anchors_ok &= 3 * d - 2 * s > 3 * d2 - 2 * s2
        h = 3 * d2 - 6 * m - 2
        h_values.append(h)
        bound = 5 * d - 3 * d2 + 6 * m + 2
        for j in range(d):
            criterion_ok &= ((s + j) in pd) == (5 * j <= bound)
        for k in range(s + d, s2):
            gaps_ok &= k not in pd
        jmut = bound // 5 + 1
        if jmut < d:
            off_by_one_witness |= (s + jmut) not in pd
    check(prefix + "anchor scores decrease on the unit-step tail", anchors_ok)
    check(prefix + "exact pd run criterion at every certified tail block",
          criterion_ok, f"{len(h_values)} blocks")
    check(prefix + "no gap position is pd on the certified tail", gaps_ok)
    check(prefix + "H1 driver h_i > D_i/2-8 (lower envelope), divergent by the "
          "unboundedness witnesses",
          all(2 * h > d - 16 for h, (d, _) in zip(h_values, blocks[I:]))
          and ub_ok,
          f"h head={h_values[:3]} tail={h_values[-3:]}")

    # Rotation-cylinder check on every actual constant-d stretch.
    cylinder_ok = True
    cylinder_cases = 0
    j = 0
    while j < len(blocks):
        d = blocks[j][0]
        e = j + 1
        while e < len(blocks) and blocks[e][0] == d:
            e += 1
        ms = [m for _, m in blocks[j:e]]
        for L in (2, 4, 8, 16):
            if len(ms) >= L:
                count = len({tuple(ms[t : t + L]) for t in range(len(ms) - L + 1)})
                cylinder_ok &= count <= 2 * L
                cylinder_cases += 1
        j = e
    check(prefix + "rotation cylinders have at most 2L names", cylinder_ok,
          f"{cylinder_cases} stretch/length cases")

    ks = [8, 16, 32, 64, 128, 256]
    counts = factor_counts(word, 60_000, ks)
    check(prefix + "exact prefix factors lie below 256(K+1)^2",
          all(counts[K] <= 256 * (K + 1) ** 2 for K in ks),
          str(counts))

    firing: list[dict[str, int]] = []
    minimality_mutations = True
    for M in (1, 1 << 20, 1 << 100):
        K = first_firing_depth(M, b, exponent)
        n = 256 * (K + 1) ** 2
        assert Fraction((1 << K) + 2, 1) > phi_bound(n, M, b, exponent)
        if K > 1:
            nprev = 256 * K**2
            minimality_mutations &= Fraction((1 << (K - 1)) + 2, 1) <= phi_bound(
                nprev, M, b, exponent
            )
        firing.append({"M_bits": M.bit_length(), "K": K, "complexity_n": n})
    check(prefix + "exclusion law fires exactly for three seed scales", True,
          str(firing))

    mutation(prefix + "m-1 violates the upper boundary band",
             bool(built["down_mutation_breaks_band"]))
    mutation(prefix + "pd threshold +5 admits a false checkpoint",
             off_by_one_witness)
    mutation(prefix + "minimal firing depth minus one does not fire",
             minimality_mutations)
    cap_ok, cap_rows = unboundedness_witnesses(
        lambda idx: capped_schedule_depth(idx, p, q, b), p, q, b, blocks[-1][0])
    mutation(prefix + "b+5-capped bounded schedule FAILS the unboundedness "
             "witnesses",
             not cap_ok,
             f"capped D at far indices={[r[2] for r in cap_rows]} vs "
             f"targets={[r[0] for r in cap_rows]}")

    return {
        "name": name,
        "a": f"{p}/{q}",
        "b": b,
        "eventual_unit_index": I,
        "letters": len(word),
        "blocks": len(blocks),
        "D_head_tail": [blocks[0][0], blocks[-1][0]],
        "word_sha256_60k": hashlib.sha256(word[:60_000]).hexdigest(),
        "factor_counts_60k": {str(k): v for k, v in counts.items()},
        "h_head_tail": [h_values[:5], h_values[-5:]],
        "firing": firing,
    }


def main() -> int:
    # Exact rational fences used in the proof.
    check("2/5 < lambda/gamma (3^7 > 2^11)", 3**7 > 2**11)
    check("lambda/gamma < 5/12 (3^17 < 2^27)", 3**17 < 2**27)
    check("lambda < gamma (3 < 4)", 3 < 4)
    check("generic combinatorial count <= 256(K+1)^2",
          all(33 * K * K + 293 * K + 633 <= 256 * (K + 1) ** 2
              for K in range(1, 10_001)))
    mutation("quadratic constant 256 -> 32 is rejected",
             any(33 * K * K + 293 * K + 633 > 32 * (K + 1) ** 2
                 for K in range(1, 100)))

    samples = [
        ("a=1/2,b=20", 1, 2, 20),
        ("a=1,b=20 (W-star)", 1, 1, 20),
        ("a=3/2,b=20", 3, 2, 20),
        ("a=7/3,b=25", 7, 3, 25),
        ("a=3,b=20", 3, 1, 20),
    ]
    reports = [verify_member(*row) for row in samples]

    hashes = [r["word_sha256_60k"] for r in reports]
    check("sampled parameters produce distinct words", len(set(hashes)) == len(hashes))
    wstar = reports[1]
    # Independent cold-build pin to the filed W★ head.
    wb = build_member(1, 1, 20, 2_000)["blocks"]
    check("W-star head cross-pin",
          wb[:6] == [(21, 7), (22, 9), (22, 8), (23, 9), (23, 9), (23, 9)],
          str(wb[:6]))

    failures = [c for c in CHECKS if not c["ok"]]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(
        json.dumps(
            {
                "result": "PASS" if not failures else "FAIL",
                "checks": len(CHECKS),
                "failures": [c["name"] for c in failures],
                "mutation_controls": MUTATIONS,
                "samples": reports,
            },
            indent=2,
        )
        + "\n"
    )
    print(f"\nchecks={len(CHECKS)} failures={len(failures)} output={OUT}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
