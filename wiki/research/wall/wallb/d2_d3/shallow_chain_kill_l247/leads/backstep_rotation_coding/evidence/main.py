#!/usr/bin/env python3
"""Probe for the backstep rotation coding lead.

Exact test, no floats on any claim-bearing path: with mu(v) = v/2^(b-1)
in [1,2) and s = log2 mu, the deep backstep multiplies mu by 4/3 minus an
O(2^-(a+b)) correction and the shallow backstep by 2/3 minus the same-order
correction, so the deep/shallow itinerary is the coding of the rotation by
log2(4/3) = 2 - log2 3 with cut log2(3/2), perturbed by O(2^-b) per step.

Legs (all exact integers/Fractions):
  L1 branch identity + exact maps: deep <=> mu <= 3/2 <=> 2v <= 3*2^(b-1)
     (no logarithm), and both normalized maps hold exactly, with
     mu' in [1,2), on every legal odd backstep with v < 40000.
  L2 rational shadow: (4/3)^2 = 16/9 < 2 permits deep pairs,
     (4/3)^3 = 64/27 > 2 forbids deep triples, and the card's constant is
     27/32 = 2/(64/27).
  L3 word test in the constructor's own regime: under mod-9 unit-child
     steering (<= 3 doublings) at the 2^200 scale, the realized 20-symbol
     deep/shallow word equals the pure rotation surrogate's word at every
     testable odd start; starts with no legal steering are skipped and
     counted, never asserted away.
  L4 max deep run: 2, both realized (L3's words) and over 200000
     pure-rotation words of length 40.

A computation record for a lead — it prints its counts and exits 0; the
pinned counts fail loudly if any regression changes them. It gates no claim.
"""

from __future__ import annotations

import json
from fractions import Fraction


def mu(v: int) -> Fraction:
    """Return the normalized mantissa ``v / 2^(bit_length(v) - 1)`` in ``[1, 2)``."""
    return Fraction(v, 1 << (v.bit_length() - 1))


def deep(v: int) -> bool:
    """Return whether ``v`` takes a deep backstep (``mu(v) <= 3/2``)."""
    # mu(v) <= 3/2 <=> 2v <= 3*2^(b-1); exact, valid at every b >= 1.
    return 2 * v <= 3 * (1 << (v.bit_length() - 1))


def odd_backstep(v: int) -> int | None:
    """Return the unique odd Collatz predecessor ``(2v - 1) / 3`` when ``v == 2 mod 3``."""
    if v % 3 != 2:
        return None
    u, rem = divmod(2 * v - 1, 3)
    if rem != 0 or not (u & 1):
        raise AssertionError(f'unexpected odd_backstep({v}): u={u}, rem={rem}')
    return u


def steer(v: int) -> int | None:
    """Double ``v`` up to three times until hitting residue 2 or 8 modulo 9."""
    # The constructor's unit-child steering: double until w == 2, 8 mod 9.
    for _ in range(4):
        if v % 9 in (2, 8):
            return v
        v *= 2
    return None


def surrogate(m: Fraction, n: int) -> str:
    """Generate the ``n``-letter pure rotation coding from mantissa ``m``."""
    # The pure rotation: multiply by 4/3 below the cut, else by 2/3 (the
    # wrap); the O(2^-b) corrections are dropped, which is the point.
    w = []
    for _ in range(n):
        if m <= Fraction(3, 2):
            w.append('D')
            m = Fraction(4, 3) * m
        else:
            w.append('S')
            m = Fraction(2, 3) * m
    return ''.join(w)


def realized(v0: int, n: int) -> str | None:
    """Generate the realized ``n``-letter steered backstep coding from ``v0``."""
    v: int | None = v0
    w = []
    for _ in range(n):
        if v is None:
            return None
        v = steer(v)
        if v is None:
            return None
        w.append('D' if deep(v) else 'S')
        v = odd_backstep(v)
        if v is None:
            raise AssertionError('steered residue 2 or 8 mod 9 must have odd backstep')
    return ''.join(w)


def max_deep_run(word: str) -> int:
    """Return the longest contiguous run of ``'D'`` in ``word``."""
    run = mx = 0
    for ch in word:
        run = run + 1 if ch == 'D' else 0
        mx = max(mx, run)
    return mx


def main() -> None:
    """Run legs L1 through L4 and emit the JSON summary."""
    # -- L1: branch identity and both exact maps on every legal backstep.
    instances = 0
    for v in range(5, 40000):
        u = odd_backstep(v)
        if u is None:
            continue
        b = v.bit_length()
        if not (deep(v) == (mu(v) <= Fraction(3, 2)) == (2 * v <= 3 * (1 << (b - 1)))):
            raise AssertionError(f'branch identity failed at v={v}')
        m, m2 = mu(v), mu(u)
        if deep(v):
            if m2 != Fraction(4, 3) * m - Fraction(4, 3 * (1 << b)):
                raise AssertionError(f'deep map mismatch at v={v}')
        elif m2 != Fraction(2, 3) * m - Fraction(2, 3 * (1 << b)):
            raise AssertionError(f'shallow map mismatch at v={v}')
        if not (Fraction(1) <= m2 < 2):
            raise AssertionError(f'mu(u) out of [1, 2) at v={v}: {m2}')
        instances += 1
    if instances != 13332:
        raise AssertionError(f'expected 13332 L1 instances, got {instances}')

    # -- L2: the rational shadow of the run bound.
    shadow = {
        '(4/3)^2 = 16/9 < 2': Fraction(16, 9) < 2,
        '(4/3)^3 = 64/27 > 2': Fraction(64, 27) > 2,
        '27/32 = 2/(64/27)': Fraction(27, 32) == 2 / Fraction(64, 27),
    }
    if not all(shadow.values()):
        raise AssertionError(f'rational shadow check failed: {shadow}')

    # -- L3: realized word vs pure surrogate in the steered regime at 2^200.
    N = 20
    agree = disagree = skipped = 0
    realized_max_run = 0
    for v0 in range((1 << 200) + 1, (1 << 200) + 801, 2):
        rw = realized(v0, N)
        if rw is None:
            skipped += 1
            continue
        realized_max_run = max(realized_max_run, max_deep_run(rw))
        if rw == surrogate(mu(v0), N):
            agree += 1
        else:
            disagree += 1
    if (agree, disagree, skipped) != (267, 0, 133):
        raise AssertionError(
            f'unexpected L3 counts: agree={agree}, disagree={disagree}, skipped={skipped}'
        )

    # -- L4: max deep run over pure-rotation words.
    pure_max_run = 0
    for v0 in range(1 << 30, (1 << 30) + 200000):
        pure_max_run = max(pure_max_run, max_deep_run(surrogate(mu(v0), 40)))
    if not (realized_max_run == pure_max_run == 2):
        raise AssertionError(
            f'unexpected max deep runs: realized={realized_max_run}, pure={pure_max_run}'
        )

    print(
        json.dumps(
            {
                'L1_exact_map_instances': instances,
                'L2_rational_shadow': {k: bool(v) for k, v in shadow.items()},
                'L3_word_test': {
                    'scale': '2^200',
                    'word_length': N,
                    'agree': agree,
                    'disagree': disagree,
                    'skipped_no_steer': skipped,
                },
                'L4_max_deep_run': {
                    'realized': realized_max_run,
                    'pure_rotation_words': pure_max_run,
                },
                'VERDICT': "rotation coding facts hold on every leg; a lead's "
                'computation record, not a proof of any open clause',
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == '__main__':
    main()
