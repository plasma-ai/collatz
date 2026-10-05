#!/usr/bin/env python3
"""Independent exact-arithmetic reproduction of BARRIER's finite-modulus ray.

This does not use the author's k-step forward probe.  It first constructs one
universal normalized sequence b_i, then obtains every modulus-k ray by the
scaling d_i^(k) = 2^(k+1) b_i - 1.  All checks use Python integers.
"""

from __future__ import annotations

import argparse


def normalized_prefix(steps: int) -> tuple[list[int], list[int]]:
    """Return b_0..b_steps and controls eps_0..eps_(steps-1)."""

    values = [1]
    controls: list[int] = []
    for _ in range(steps):
        b = values[-1]
        eps = b & 1
        b_next = (3 * b + 1) // 2  # ceil(3b/2)
        if 2 * b_next != 3 * b + eps:
            raise AssertionError("normalized affine identity failed")
        if b_next <= b:
            raise AssertionError("normalized sequence did not increase")
        values.append(b_next)
        controls.append(eps)
    return values, controls


def verify_ray(k: int, values: list[int], controls: list[int]) -> int:
    modulus = 1 << k
    c1 = modulus + 1
    last = -1
    for index, (b, b_next, eps) in enumerate(
        zip(values[:-1], values[1:], controls, strict=True)
    ):
        d = (1 << (k + 1)) * b - 1
        d_next = (1 << (k + 1)) * b_next - 1
        if d % (1 << (k + 1)) != (1 << (k + 1)) - 1:
            raise AssertionError(f"k={k} i={index}: scaling residue failed")
        if d % 2 != 1 or d_next % 2 != 1:
            raise AssertionError(f"k={k} i={index}: parity coherence failed")
        odd_base = (3 * d + 1) // 2
        if d_next != odd_base + modulus * eps:
            raise AssertionError(f"k={k} i={index}: transported recurrence failed")
        if (d_next - odd_base) % modulus:
            raise AssertionError(f"k={k} i={index}: Ax5_k failed")
        twice_error = abs(2 * d_next - 3 * d)
        if twice_error != 1 + 2 * modulus * eps:
            raise AssertionError(f"k={k} i={index}: drift identity failed")
        if twice_error > 2 * c1:
            raise AssertionError(f"k={k} i={index}: Ax2 bound failed")
        if d_next <= d:
            raise AssertionError(f"k={k} i={index}: ray did not increase")
        last = d_next
    return last


def mutation_controls_are_detected() -> None:
    """Negative controls for the two algebraic invariants used above."""

    b = 1
    correct_eps = b & 1
    b_next = (3 * b + 1) // 2
    wrong_eps = correct_eps ^ 1
    if 2 * b_next == 3 * b + wrong_eps:
        raise AssertionError("control-bit mutation escaped normalized identity")

    k = 3
    d = (1 << (k + 1)) * b - 1
    wrong_jump = (1 << (k - 1)) * correct_eps
    if ((3 * d + 1) // 2 + wrong_jump - (3 * d + 1) // 2) % (1 << k) == 0:
        raise AssertionError("half-modulus mutation escaped Ax5_k")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, required=True)
    parser.add_argument("--max-k", type=int, required=True)
    args = parser.parse_args()
    if not 1 <= args.steps <= 100_000:
        raise SystemExit("--steps must lie in [1, 100000]")
    if not 1 <= args.max_k <= 256:
        raise SystemExit("--max-k must lie in [1, 256]")

    values, controls = normalized_prefix(args.steps)
    mutation_controls_are_detected()
    digits = {}
    for k in range(1, args.max_k + 1):
        digits[k] = len(str(verify_ray(k, values, controls)))

    prefix = "".join(str(bit) for bit in controls[:32])
    print(
        "PASS scaling-normalization: "
        f"steps={args.steps} k=1..{args.max_k}; "
        "d_i^(k)=2^(k+1)b_i-1; eps_i=b_i mod 2; "
        "all rays odd, strictly increasing, Ax5_k-exact, and within "
        "C1=2^k+1"
    )
    print(f"control-prefix={prefix}")
    print(
        "boundary k=1 included; final decimal digits "
        f"k=1:{digits[1]} k={args.max_k}:{digits[args.max_k]}"
    )
    print("PASS negative controls: flipped epsilon and half-modulus jump detected")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
