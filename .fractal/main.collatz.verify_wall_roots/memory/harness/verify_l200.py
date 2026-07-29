#!/usr/bin/env python3
"""Disjoint reproduction and consequence-sentence attack for frozen L200.

No forward Collatz iterator is used.  Window words and endpoints are obtained
by composing the affine numerator identity

    2^i x_i = A_i x_0 + C_i

one parity bit at a time.  The counterexample classes then add four endpoint
bits beyond the scheduled word, forcing every U_PRIMARY response and every
gamma residue used by m in {0,2,4}.
"""

from __future__ import annotations

import argparse


PIN = "5a653c701af5d55cf8c7e46b001febf8b2d43c72"
FORMS = ((1, 0), (1, 1), (1, -1), (1, 3), (3, 1))


def schedule_c2(x: int) -> int:
    """floor(2 log2 x), certified by the exact square bracket."""
    if x < 1:
        raise ValueError(x)
    square = x * x
    k = square.bit_length() - 1
    if not ((1 << k) <= square < (1 << (k + 1))):
        raise AssertionError(("schedule bracket", x, k))
    return k


def affine_word(x0: int, k: int) -> tuple[tuple[int, ...], int, int, int]:
    """Return (word, endpoint, odd_count, C_k) without iterating T."""
    a, c = 1, 0
    bits: list[int] = []
    for i in range(k):
        numerator = a * x0 + c
        if numerator % (1 << i):
            raise AssertionError(("affine divisibility", x0, i, a, c))
        bit = (numerator >> i) & 1
        bits.append(bit)
        if bit:
            a, c = 3 * a, 3 * c + (1 << i)
    numerator = a * x0 + c
    if numerator % (1 << k):
        raise AssertionError(("endpoint divisibility", x0, k, a, c))
    endpoint = numerator >> k
    odd_count = sum(bits)
    if a != pow(3, odd_count) or (endpoint << k) != a * x0 + c or c < 0:
        raise AssertionError(("affine endpoint identity", x0, k))
    return tuple(bits), endpoint, odd_count, c


def nu2_by_division(n: int) -> int:
    if n == 0:
        raise ValueError("nu2(0)")
    n = abs(n)
    value = 0
    while n % 2 == 0:
        n //= 2
        value += 1
    return value


def response(x0: int, endpoint: int) -> tuple[int, ...]:
    return tuple(
        nu2_by_division(c0 * endpoint + a0)
        - nu2_by_division(c0 * x0 + a0)
        for c0, a0 in FORMS
    )


def alternating(length: int) -> tuple[int, ...]:
    return tuple(1 if j % 2 == 0 else 0 for j in range(length))


def scale_member(t: int) -> tuple[int, int, tuple[int, ...], tuple[int, ...]]:
    """A scheduled start in [2^t,2^(t+1)) whose endpoint is 2."""
    if t % 2:
        x0 = 1 << t
        k = 2 * t
        expected_word = (0,) * t + alternating(t)
        expected_d = (1 - t, 0, 0, 0, 0)
    else:
        # floor(2 log2(3*2^(t-1))) = 2t+1 because 8 < 3^2 < 16.
        x0 = 3 * (1 << (t - 1))
        k = 2 * t + 1
        expected_word = (
            (0,) * (t - 1)
            + (1, 1, 0, 0, 0)
            + alternating(t - 3)
        )
        expected_d = (2 - t, 0, 0, 0, 0)
    if schedule_c2(x0) != k:
        raise AssertionError(("scheduled length", t, x0, schedule_c2(x0), k))
    return x0, k, expected_word, expected_d


def check_committed_exhibit() -> tuple[tuple[int, ...], ...]:
    b = 30
    r = (1 << b) + 12345
    words: list[tuple[int, ...]] = []
    lengths: list[int] = []
    for i in (1, 3, 5):
        x0 = r + i * (1 << b)
        k = schedule_c2(x0)
        word, _, _, _ = affine_word(x0, k)
        words.append(word)
        lengths.append(k)
    if not all(62 <= k <= 65 for k in lengths):
        raise AssertionError(("exhibit lengths", lengths))
    if len({word[:b] for word in words}) != 1:
        raise AssertionError("exhibit lost the 30 guaranteed letters")
    divergence = next(
        (
            j
            for j in range(b, min(map(len, words)))
            if len({word[j] for word in words}) > 1
        ),
        None,
    )
    if divergence != 31 or len({word[30] for word in words}) != 1:
        raise AssertionError(("exhibit divergence", divergence))
    return tuple(words)


def check_counterexample_family(min_t: int, max_t: int) -> int:
    checked = 0
    for t in range(min_t, max_t + 1):
        x0, k, expected_word, expected_d = scale_member(t)
        word, endpoint, odd_count, _ = affine_word(x0, k)
        expected_o = (t + 1) // 2 if t % 2 else t // 2 + 1
        if word != expected_word or endpoint != 2:
            raise AssertionError(("symbolic scheduled window", t, endpoint))
        if odd_count != expected_o:
            raise AssertionError(("odd count", t, odd_count, expected_o))
        if response(x0, endpoint) != expected_d:
            raise AssertionError(("base response", t, response(x0, endpoint)))
        if not ((1 << t) <= x0 < (1 << (t + 1))):
            raise AssertionError(("scale membership", t, x0))

        # Add d=4 endpoint bits to the word's k bits.  The resulting class
        # pins the full word, endpoint mod 16, U_PRIMARY response, and gamma
        # endpoints for every m in {0,2,4}.
        class_bits = k + 4
        modulus = 1 << class_bits
        if not (
            x0 - modulus < (1 << t)
            <= x0
            < (1 << (t + 1))
            <= x0 + modulus
        ):
            raise AssertionError(("singleton block intersection", t))
        base_residues = tuple(
            (x0 % (1 << m), endpoint % (1 << m)) for m in (0, 2, 4)
        )
        base_form_depths = tuple(
            nu2_by_division(c0 * x0 + a0) for c0, a0 in FORMS
        )
        end_form_depths = tuple(
            nu2_by_division(c0 * endpoint + a0) for c0, a0 in FORMS
        )
        if max(base_form_depths) >= class_bits or max(end_form_depths) >= 4:
            raise AssertionError(("insufficient class bits", t))

        for lift in (1, 2, 7):
            lifted = x0 + lift * modulus
            lifted_word, lifted_endpoint, lifted_o, _ = affine_word(lifted, k)
            if lifted_word != word or lifted_o != odd_count:
                raise AssertionError(("class word", t, lift))
            expected_shift = pow(3, odd_count) * lift * 16
            if lifted_endpoint - endpoint != expected_shift:
                raise AssertionError(("endpoint lift law", t, lift))
            if lifted_endpoint % 16 != endpoint:
                raise AssertionError(("endpoint residue", t, lift))
            if response(lifted, lifted_endpoint) != expected_d:
                raise AssertionError(("class-forced response", t, lift))
            lifted_residues = tuple(
                (lifted % (1 << m), lifted_endpoint % (1 << m))
                for m in (0, 2, 4)
            )
            if lifted_residues != base_residues:
                raise AssertionError(("class-forced gamma endpoints", t, lift))
        checked += 1
    return checked


def check_two_parameter_response(
    min_t: int, max_t: int, max_w: int
) -> int:
    """A genuinely nondegenerate symbolic-in-(t,w) scheduled family."""
    checked = 0
    for t in range(min_t, max_t + 1):
        if t % 2 == 0:
            continue
        for w in range(1, max_w + 1):
            z = ((1 << (2 * w)) - 1) // 3
            if 3 * z != (1 << (2 * w)) - 1 or z % 2 != 1:
                raise AssertionError(("preimage parameter", t, w, z))
            x0 = (1 << t) * z
            scale = t + 2 * w - 2
            k = 2 * t + 4 * w - 4
            expected_word = (
                (0,) * t
                + (1,)
                + (0,) * (2 * w - 1)
                + alternating(t + 2 * w - 4)
            )
            if not ((1 << scale) <= x0 < (1 << (scale + 1))):
                raise AssertionError(("two-parameter scale", t, w, x0, scale))
            if schedule_c2(x0) != k or k != 2 * scale:
                raise AssertionError(("two-parameter schedule", t, w, k))
            word, endpoint, odd_count, _ = affine_word(x0, k)
            expected_d = (1 - t, 0, 0, 0, 0)
            expected_o = (t + 2 * w - 1) // 2
            if (
                word != expected_word
                or endpoint != 2
                or odd_count != expected_o
                or response(x0, endpoint) != expected_d
            ):
                raise AssertionError(("two-parameter response", t, w))

            modulus = 1 << (k + 4)
            lifted = x0 + modulus
            lifted_word, lifted_endpoint, lifted_o, _ = affine_word(lifted, k)
            if (
                lifted_word != word
                or lifted_o != odd_count
                or lifted_endpoint - endpoint != pow(3, odd_count) * 16
                or response(lifted, lifted_endpoint) != expected_d
            ):
                raise AssertionError(("two-parameter class lift", t, w))
            checked += 1
    return checked


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-t", type=int, required=True)
    parser.add_argument("--max-t", type=int, required=True)
    parser.add_argument("--max-w", type=int, required=True)
    args = parser.parse_args()
    if args.min_t < 5 or args.max_t < args.min_t or args.max_w < 1:
        raise SystemExit("require 5 <= --min-t <= --max-t and --max-w >= 1")

    words = check_committed_exhibit()
    checked = check_counterexample_family(args.min_t, args.max_t)
    checked_tw = check_two_parameter_response(
        args.min_t, args.max_t, args.max_w
    )

    # Negative control for the exhibit comparator.
    corrupted = list(words)
    altered = list(corrupted[0])
    altered[30] ^= 1
    corrupted[0] = tuple(altered)
    if len({word[30] for word in corrupted}) == 1:
        raise AssertionError("negative control failed")

    print(f"PIN: {PIN}")
    print("L200 COMMITTED EXHIBIT REPRODUCED BY AFFINE COMPOSITION")
    print(
        "  B=30; exact scheduled lengths in [62,65]; positions 0..30 "
        "agree; first divergence=31."
    )
    print(
        "  DISJOINTNESS: author evidence iterates the shortcut map and the "
        "proof invokes L199; this leg never iterates T or enumerates residue "
        "bijections, but composes 2^i*x_i=A_i*x0+C_i."
    )
    print("L200 CONSEQUENCE-SENTENCE COUNTEREXAMPLE FAMILY CONFIRMED")
    print(
        f"  every_scale_t={args.min_t}..{args.max_t}; cases={checked}; "
        "exact integers only."
    )
    print(
        "  odd t: x_t=2^t, k=2t, endpoint=2, "
        "o=(t+1)/2, D=(1-t,0,0,0,0)."
    )
    print(
        "  even t: x_t=3*2^(t-1), k=2t+1, endpoint=2, "
        "o=t/2+1, D=(2-t,0,0,0,0)."
    )
    print(
        "  C_t={x == x_t (mod 2^(k+4))} has exactly the displayed member "
        "in [2^t,2^(t+1)); it pins the full scheduled word, endpoint mod 16, "
        "all U_PRIMARY D fields, and h0/h1 for m=0,2,4."
    )
    print(
        "  NONDEGENERATE (t,w) FAMILY: for odd t and w>=1, "
        "z_w=(2^(2w)-1)/3 and x_(t,w)=2^t*z_w lie at scale "
        "s=t+2w-2, have scheduled k=2s, endpoint 2, and "
        "o=(t+2w-1)/2, D=(1-t,0,0,0,0)."
    )
    print(
        f"  checked_two_parameter_cases={checked_tw}; "
        f"w=1..{args.max_w}; each modulus 2^(k+4) also forces the response."
    )
    print(
        "  This does not contradict the true budget law (here B=k+4>k and "
        "the scale intersection is sporadic); it contradicts L200's literal "
        "consequences (i) and (ii), which do not exclude such one-class-per-"
        "scale singleton families."
    )
    print(
        "  WOULD_FAIL_IF: the exhibit does not diverge first at 31, either "
        "piecewise or (t,w) family misses its exact c=2 "
        "schedule/word/endpoint, a class lift changes D or gamma residues, "
        "or the class contains a second member of its scale block."
    )
    print(
        "  NEGATIVE_CONTROL: corrupting the coincidental exhibit letter at "
        "position 30 is detected."
    )
    print("HARNESS VERDICT: frozen L200 is refuted-as-stated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
