#!/usr/bin/env python3
"""Disjoint exact-arithmetic reproduction and attack for pinned W★.

The frozen drivers choose each greedy gap length by a forward incrementing
search, count factors as byte slices, find cylinder representatives by forward
T-lifts, and test four isolated M values.  This leg instead:

* computes q_d from its exact power characterization and chooses between the
  two rotation-code values q_d and q_d+1 in one comparison;
* counts factors with a rolling binary integer;
* composes the affine numerator symbolically and solves one modular inverse for
  each cylinder;
* reduces the exclusion inequality to the worst M in each bit-length class and
  proves a finite cutoff plus an exact tail bound.

All decisions use Python integers or Fraction.  There is no floating point.

# rerun:
# .fractal/main.collatz.verify_wstar_chain/tmp/venv/bin/python \
#   .fractal/main.collatz.verify_wstar_chain/harness/lot3/wstar_rotation_affine_reproduction.py \
#   --letters 600000 --cylinder-depth 4096 --max-constant-k 5000
#
# mutation rerun:
# .fractal/main.collatz.verify_wstar_chain/tmp/venv/bin/python \
#   .fractal/main.collatz.verify_wstar_chain/harness/lot3/wstar_rotation_affine_reproduction.py \
#   --letters 600000 --cylinder-depth 4096 --max-constant-k 5000 \
#   --mutate-first-m
"""

from __future__ import annotations

import argparse
from fractions import Fraction


def ceil_log2(n: int) -> int:
    if n < 1:
        raise ValueError("ceil_log2 input must be positive")
    return (n - 1).bit_length()


def q_of_d(d: int) -> int:
    """Exact q=floor(((log2 3)-1)d-1)/(3-log2 3)."""
    q = max(0, (2 * d) // 5 - 3)
    while (1 << (3 * (q + 1) + d + 1)) <= 3 ** (d + q + 1):
        q += 1
    while not (1 << (3 * q + d + 1)) <= 3 ** (d + q):
        q -= 1
    if not (1 << (3 * q + d + 1)) <= 3 ** (d + q):
        raise AssertionError(f"q-lower input=d:{d},q:{q}")
    if not 3 ** (d + q + 1) < (1 << (3 * q + d + 4)):
        raise AssertionError(f"q-upper input=d:{d},q:{q}")
    return q


def build_rotation_word(
    minimum_letters: int, mutate_first_m: bool
) -> tuple[bytes, list[tuple[int, int]], list[int]]:
    """Build by the q_d/two-arc alternative, not an incremental m search."""
    word = bytearray()
    blocks: list[tuple[int, int]] = []
    starts: list[int] = []
    n = o = 0
    pow2_n = pow3_o = 1
    i = 0
    while len(word) < minimum_letters:
        d = ceil_log2(i + 2) + 20
        q = q_of_d(d)

        def admissible(m: int) -> bool:
            return pow3_o * 3 ** (d + m) >= pow2_n << (d + 1 + 3 * m)

        if not admissible(q):
            raise AssertionError(f"rotation-lower input=block:{i},d:{d},q:{q}")
        m = q + 1 if admissible(q + 1) else q
        if admissible(q + 2):
            raise AssertionError(f"rotation-upper input=block:{i},d:{d},q:{q}")
        if i == 0 and mutate_first_m:
            m += 1
        if not admissible(m) or admissible(m + 1):
            raise AssertionError(
                f"greedy-maximality input=block:{i},d:{d},q:{q},m:{m}"
            )

        starts.append(n)
        blocks.append((d, m))
        word.extend(b"\x01" * d)
        word.append(0)
        word.extend(b"\x01\x00\x00" * m)
        n += d + 1 + 3 * m
        o += d + m
        pow3_o *= 3 ** (d + m)
        pow2_n <<= d + 1 + 3 * m
        if not pow3_o >= pow2_n:
            raise AssertionError(f"boundary-floor input=block:{i},N:{n},O:{o}")
        if not 3 * pow3_o < 8 * pow2_n:
            raise AssertionError(f"boundary-cap input=block:{i},N:{n},O:{o}")
        i += 1
    return bytes(word), blocks, starts


def rolling_factor_count(word: bytes, k: int) -> int:
    """Count factors as rolling base-two integers, never byte slices."""
    if not 1 <= k <= len(word):
        raise ValueError(f"factor input K={k}, length={len(word)}")
    value = 0
    for bit in word[:k]:
        value = (value << 1) | bit
    seen = {value}
    mask = (1 << k) - 1
    for bit in word[k:]:
        value = ((value << 1) & mask) | bit
        seen.add(value)
    return len(seen)


def exhaustive_pd_ladder(bits: int = 15) -> int:
    """Exhaust all finite words followed by 0^infinity."""
    checked_pairs = 0
    for code in range(1 << bits):
        word = [(code >> j) & 1 for j in range(bits)]
        # One explicit zero beyond the finite word suffices; the later scores
        # are 0-2k and strictly decrease.
        word.append(0)
        v = [0] * len(word)
        run = 0
        for k in range(len(word) - 1, -1, -1):
            run = run + 1 if word[k] else 0
            v[k] = run
        score = [3 * v[k] - 2 * k for k in range(len(word))]
        suffix = -(1 << 60)
        pd_rev: list[int] = []
        for k in range(len(word) - 1, -1, -1):
            if score[k] >= suffix:
                pd_rev.append(k)
            suffix = max(suffix, score[k])
        pd = list(reversed(pd_rev))
        for k, k2 in zip(pd, pd[1:]):
            g = k2 - k
            checked_pairs += 1
            if not 3 * v[k2] <= 3 * v[k] + 2 * g:
                raise AssertionError(
                    f"pd-upper input=word:{code:0{bits}b},k:{k},k2:{k2}"
                )
            if v[k] >= 2 and g >= 2:
                if not 3 * v[k2] > 3 * v[k] + 2 * g - 5:
                    raise AssertionError(
                        f"pd-lower input=word:{code:0{bits}b},k:{k},k2:{k2}"
                    )
    return checked_pairs


def check_block_formulas(
    blocks: list[tuple[int, int]], starts: list[int], max_d: int = 10_000
) -> tuple[int, int]:
    """Check exact anchor/H1 formulas and the asymptotic q driver."""
    min_driver = 1 << 60
    for i in range(len(blocks) - 1):
        d, m = blocks[i]
        d2, _ = blocks[i + 1]
        ai = 3 * d - 2 * starts[i]
        ai2 = 3 * d2 - 2 * starts[i + 1]
        if not ai2 < ai:
            raise AssertionError(f"anchor-decrease input=block:{i}")
        if not 6 * m + 3 < 3 * d2:
            raise AssertionError(f"gap-one input=block:{i},d2:{d2},m:{m}")
        driver = 3 * d2 - 6 * m - 2
        min_driver = min(min_driver, driver)
        # The displayed exact criterion has a nonempty pd prefix.
        jmax = (5 * d - 3 * d2 + 6 * m + 2) // 5
        if not 0 <= jmax < d:
            raise AssertionError(
                f"pd-criterion input=block:{i},d:{d},d2:{d2},m:{m},jmax:{jmax}"
            )
    # This is a bounded counterexample hunt; the proof uses the exact log
    # inequality recorded in the report.
    worst_margin = 1 << 60
    for d in range(21, max_d + 1):
        margin = 3 * d - 6 * (q_of_d(d) + 1) - 2
        worst_margin = min(worst_margin, margin)
        if 2500 * margin < 1299 * d - 20_000:
            raise AssertionError(f"h1-linear-bound input=d:{d},margin:{margin}")
    if not 3 ** 21_201 < 2 ** 33_603:
        raise AssertionError("log-bracket input=3^21201<2^33603")
    return min_driver, worst_margin


def symbolic_cylinder_residues(
    word: bytes, depth: int
) -> tuple[list[int], int, int]:
    """Solve 3^O M+C == 0 mod 2^N after symbolic affine composition."""
    if depth > len(word):
        raise ValueError("cylinder depth exceeds word length")
    c = 0
    pow3 = 1
    reps = [0]
    jumps = 0
    last_jump = -1
    for n, bit in enumerate(word[:depth]):
        if bit:
            c = 3 * c + (1 << n)
            pow3 *= 3
        modulus = 1 << (n + 1)
        r = (-c * pow(pow3, -1, modulus)) % modulus
        prior = reps[-1]
        if r - prior not in (0, 1 << n):
            raise AssertionError(
                f"cylinder-nesting input=N:{n+1},prior:{prior},current:{r}"
            )
        if r != prior:
            jumps += 1
            last_jump = n
        reps.append(r)
    return reps, jumps, last_jump


def t_step(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def replay_prefix(seed: int, length: int) -> bytes:
    out = bytearray()
    for _ in range(length):
        out.append(seed & 1)
        seed = t_step(seed)
    return bytes(out)


def exclusion_attack(max_t: int = 4096) -> tuple[int, Fraction]:
    """Search the worst M=2^t-1 in each bit-length class exactly."""
    smallest_cross_margin: int | None = None
    for t in range(1, max_t + 1):
        m = (1 << t) - 1
        k = 130 + 2 * t
        n = 13 * k * k + 130 * k + 10
        lhs = (1 << 70) * (n + 2) ** 3 * (3 * m + n) ** 5
        rhs = 243 * (1 << (5 * k))
        margin = rhs - lhs
        if margin <= 0:
            raise AssertionError(
                f"general-M input=t:{t},M:{m},K:{k},lhs:{lhs},rhs:{rhs}"
            )
        if smallest_cross_margin is None or margin < smallest_cross_margin:
            smallest_cross_margin = margin

    # Tail certificate: n+2 < 244002 t^2 < 2^(t-1) at t=40, and the
    # polynomial/exponential comparison propagates.
    t0 = 40
    k0 = 130 + 2 * t0
    n0 = 13 * k0 * k0 + 130 * k0 + 10
    if not n0 + 2 < 244_002 * t0 * t0 < (1 << (t0 - 1)):
        raise AssertionError(f"tail-base input=t:{t0},n:{n0}")
    ratio = Fraction((t0 + 1) ** 2, t0**2)
    if not ratio < 2:
        raise AssertionError(f"tail-ratio input=t:{t0},ratio:{ratio}")
    if not 77 + 8 * t0 < 650 + 10 * t0:
        raise AssertionError("tail-exponent input=t:40")
    return int(smallest_cross_margin or 0), ratio


def check_lemma_e_constants(max_k: int) -> tuple[int, tuple[int, ...]]:
    """Hunt a failure of 3 sbar Lmax <= 3.57K+13.45d+24."""
    max_signed = -(1 << 60)
    max_row: tuple[int, ...] = ()
    qs = {d: q_of_d(d) for d in range(21, max_k + 6)}
    for k in range(23, max_k + 1):
        for d in range(21, k + 6):
            q = qs[d]
            lmin = d + 1 + 3 * q
            lmax = d + 4 + 3 * q
            sbar = (k + lmin - 1) // lmin + 1
            signed = 300 * sbar * lmax - (
                357 * k + 1345 * d + 2400
            )
            if signed > max_signed:
                max_signed = signed
                max_row = (k, d, q, lmin, lmax, sbar)
            if signed > 0:
                raise AssertionError(
                    "lemma-E-local input="
                    f"K:{k},d:{d},q:{q},Lmin:{lmin},Lmax:{lmax},sbar:{sbar}"
                )
    return max_signed, max_row


def evidence_semantic_attacks() -> tuple[bool, bool, bool]:
    """Exhibit three frozen checks that do not test their advertised clause."""
    # Four increasing finite values do not prove an unbounded sequence.
    bounded_lower = [1, 2, 3, 4]
    div_check_accepts_bounded = all(
        a < b for a, b in zip(bounded_lower, bounded_lower[1:])
    )

    # Positivity plus one late-average increase does not prove divergence.
    bounded_driver = [1] * 50 + [2] * 50
    h1_check_accepts_bounded = (
        all(g > 0 for g in bounded_driver)
        and Fraction(sum(bounded_driver[-50:]), 50)
        > Fraction(sum(bounded_driver[:50]), 50)
    )

    # The frozen factor guard has +130K+10 slack absent from p(K)<=13K^2.
    k = 512
    synthetic_count = 13 * k * k + 1
    factor_guard_accepts_theorem_violation = (
        synthetic_count <= 13 * k * k + 130 * k + 10
        and synthetic_count > 13 * k * k
    )
    return (
        div_check_accepts_bounded,
        h1_check_accepts_bounded,
        factor_guard_accepts_theorem_violation,
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--letters", type=int, default=600_000)
    parser.add_argument("--cylinder-depth", type=int, default=4096)
    parser.add_argument("--max-constant-k", type=int, default=5000)
    parser.add_argument("--mutate-first-m", action="store_true")
    args = parser.parse_args()
    if args.letters < 10_000:
        raise SystemExit("--letters must be at least 10000")
    if args.cylinder_depth < 512:
        raise SystemExit("--cylinder-depth must be at least 512")
    if not 23 <= args.max_constant_k <= 10_000:
        raise SystemExit("--max-constant-k must lie in [23,10000]")

    try:
        word, blocks, starts = build_rotation_word(
            max(args.letters, args.cylinder_depth),
            mutate_first_m=args.mutate_first_m,
        )
        word = word[: args.letters]
        print(
            "PASS rotation-route W★ build: "
            f"blocks={len(blocks)} letters_used={len(word)} "
            f"head={blocks[:6]} tail={blocks[-2:]}"
        )

        pd_pairs = exhaustive_pd_ladder()
        print(
            "PASS exhaustive pd ladder: "
            f"all 2^15 finite words followed by 0^infinity; pairs={pd_pairs}"
        )

        min_driver, worst_margin = check_block_formulas(blocks, starts)
        print(
            "PASS H1 formulas: anchors decrease, gap ones lose, exact q_d "
            f"driver checked through d=10000; built_min_driver={min_driver}, "
            f"worst_linear_margin={worst_margin}"
        )

        factor_ks = list(range(1, 23)) + [32, 64, 128, 256, 512, 1024, 2048]
        factor_ks = [k for k in factor_ks if k <= len(word)]
        counts = {k: rolling_factor_count(word, k) for k in factor_ks}
        for k, count in counts.items():
            if count > 13 * k * k:
                raise AssertionError(
                    f"factor-count input=K:{k},count:{count},bound:{13*k*k}"
                )
            if k <= 22 and count > 2 * k + 3:
                raise AssertionError(
                    f"small-factor input=K:{k},count:{count},bound:{2*k+3}"
                )
        print(
            "PASS large-K factor-count attack (finite-prefix lower bounds): "
            + ", ".join(f"p_{len(word)}({k})={counts[k]}" for k in factor_ks)
        )

        e_signed, e_row = check_lemma_e_constants(args.max_constant_k)
        print(
            "PASS Lemma-E constant hunt: "
            f"K<= {args.max_constant_k}; max 100*(lhs-rhs)={e_signed} "
            f"at (K,d,q,Lmin,Lmax,sbar)={e_row}"
        )

        depth = min(args.cylinder_depth, len(word))
        reps, jumps, last_jump = symbolic_cylinder_residues(word, depth)
        final = reps[-1]
        replay_depth = min(depth, 1024)
        if replay_prefix(final, replay_depth) != word[:replay_depth]:
            raise AssertionError(
                f"affine-cylinder-replay input=N:{replay_depth},R:{final}"
            )
        if last_jump < depth - 128:
            raise AssertionError(
                f"realizer-candidate input=N:{depth},last_jump:{last_jump},"
                f"terminal_rep:{final}"
            )
        print(
            "PASS nonnegative-realizer hunt by symbolic affine cylinders: "
            f"N={depth}, jumps={jumps}, last_jump={last_jump}, "
            f"R_N_bits={final.bit_length()}, R_N_ones={final.bit_count()}; "
            "no terminal stabilization certificate"
        )

        margin, ratio = exclusion_attack()
        print(
            "PASS general-M exclusion attack: exact worst-class endpoints "
            f"t=1..4096; minimum rhs-lhs={margin}; tail starts t=40 with "
            f"(41/40)^2={ratio}<2"
        )

        semantic = evidence_semantic_attacks()
        if semantic != (True, True, True):
            raise AssertionError(f"semantic-attack construction input={semantic}")
        print(
            "REFUTED frozen evidence coverage: finite increasing marks pass the "
            "advertised DIV-unbounded check; a positive bounded H1 driver with "
            "one average increase passes; synthetic p(512)=13*512^2+1 passes "
            "the frozen +130K+10 guard while violating the theorem"
        )
        print(
            "FAIL-INPUTS: a q_d candidate outside {q,q+1}; nonmaximal first "
            "gap (the mutation); any enumerated pd-ladder violation; a "
            "nondecreasing anchor or winning gap one; p_prefix(K)>13K^2 "
            "(or >2K+3 for K<=22); a positive Lemma-E local signed margin; "
            "a stabilized affine cylinder verified by direct replay; or a "
            "general-M endpoint with lhs>=rhs"
        )
        return 0
    except AssertionError as exc:
        print(f"FAIL {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
