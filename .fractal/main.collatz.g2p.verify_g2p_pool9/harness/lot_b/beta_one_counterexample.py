#!/usr/bin/env python3
"""Exact boundary audit for frozen L645 at h=1, ell=1.

This is not a port of any frozen evidence driver.  It follows one closed-form
boundary trace, represents the cut 3*2^(beta-2) as a Fraction (so beta=1 is
not silently discarded), and checks the frozen statement directly.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction


class AuditFailure(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AuditFailure(message)


def p2(exponent: int) -> Fraction:
    if exponent >= 0:
        return Fraction(1 << exponent)
    return Fraction(1, 1 << -exponent)


def cut(value: int) -> Fraction:
    return 3 * p2(value.bit_length() - 2)


def margin(value: int) -> Fraction:
    return Fraction(value) - cut(value)


def deep(value: int) -> bool:
    return margin(value) <= 0


def least_gap(value: int) -> int:
    require(value > 0 and value % 3 != 0, "state is not a positive 3-unit")
    for gap in range(6):  # the powers of 2 modulo 9 have period six
        if (value * (1 << gap)) % 9 in (2, 8):
            return gap
    raise AuditFailure("no legal gap in a complete residue period")


def backstep(value: int) -> tuple[int, int]:
    gap = least_gap(value)
    numerator = (1 << (gap + 1)) * value - 1
    child, remainder = divmod(numerator, 3)
    require(remainder == 0 and child > 0 and child % 3 != 0,
            "backstep is not a positive 3-unit")
    return gap, child


def exponent_and_drift(x: int, y: int) -> tuple[int, Fraction]:
    exponent = y.bit_length() - x.bit_length()
    return exponent, Fraction(y, 1) / p2(exponent) - x


def frac(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else str(value)


def run(tamper_y2: int | None) -> dict[str, object]:
    head, level = 1, 1
    require(head & 1 == 1 and head % 3 != 0,
            "h=1 is not a legal odd unit head under the frozen statement")

    xs, ys = [head], [head << (2 * level)]
    a_word: list[int] = []
    b_word: list[int] = []
    for _ in range(3):
        a, xn = backstep(xs[-1])
        b, yn = backstep(ys[-1])
        a_word.append(a)
        b_word.append(b)
        xs.append(xn)
        ys.append(yn)

    require(xs == [1, 1, 1, 1], f"unexpected base trace {xs}")
    require(ys == [4, 5, 13, 17], f"unexpected companion trace {ys}")
    require(a_word == [1, 1, 1], f"unexpected base gaps {a_word}")
    require(b_word == [1, 2, 1], f"unexpected companion gaps {b_word}")

    if tamper_y2 is not None:
        # A discriminating-power tooth: altering the derived event state must
        # make the recurrence check fail, rather than still printing PASS.
        require(tamper_y2 == ys[2],
                f"tampered y_2={tamper_y2}, but the exact backstep gives {ys[2]}")

    mismatches = [deep(x) != deep(y) for x, y in zip(xs, ys)]
    require(mismatches[:3] == [False, False, True],
            f"first-mismatch pattern changed: {mismatches}")
    event_epoch = mismatches.index(True)
    require(event_epoch == 2, f"first event moved to epoch {event_epoch}")

    e = []
    eta = []
    for x, y in zip(xs, ys):
        ej, etaj = exponent_and_drift(x, y)
        e.append(ej)
        eta.append(etaj)

    # Recheck the pieces that remain valid; this isolates the defect to the
    # beta=1 parity/threshold step rather than to the transition definitions.
    for j in range(3):
        dx = xs[j].bit_length() + a_word[j] - xs[j + 1].bit_length()
        dy = ys[j].bit_length() + b_word[j] - ys[j + 1].bit_length()
        sigma = dy - dx
        require(dx == int(deep(xs[j])) and dy == int(deep(ys[j])),
                f"drop/deep identity failed at row {j}")
        require(e[j + 1] == e[j] + b_word[j] - a_word[j] - sigma,
                f"exponent ledger failed at row {j}")
        gt = (
            p2(a_word[j] + 1 + sigma) * eta[j]
            + (p2(a_word[j] + 1 + sigma) - p2(a_word[j] + 1)) * xs[j]
            + 1 - p2(-e[j + 1])
        ) / 3
        require(gt == eta[j + 1], f"GT failed at row {j}")

    j = event_epoch
    mx = margin(xs[j])
    require(mx == Fraction(-1, 2), f"event margin is {mx}, not -1/2")
    require(eta[j] == Fraction(5, 8), f"event drift is {eta[j]}, not 5/8")
    require(-eta[j] < mx <= 0, "T3 positive-arm interval does not hold")
    require(Fraction(margin(ys[j]), 1) / p2(e[j]) == mx + eta[j],
            "T2 companion-margin identity failed")

    zeta = Fraction(0)
    for gap in a_word[:j]:
        zeta = (p2(gap + 1) * zeta + 1) / 3
    require(zeta == Fraction(7, 9), f"zeta_2 is {zeta}, not 7/9")

    # These are the actual refutations.  The frozen T4 and its positive-arm
    # consequence require >=1 and >1 respectively; both fail at 5/8.
    t4_weak_holds = abs(eta[j]) >= 1
    t4_strict_holds = eta[j] > 1
    t5_event_consequence_holds = zeta > 1
    sign_hypothesis = all(e[i] >= 1 for i in range(1, j + 1))
    sign_strict_conclusion = eta[j] > 1

    require(not t4_weak_holds and not t4_strict_holds,
            "the h=1 row no longer refutes T4")
    require(not t5_event_consequence_holds,
            "the h=1 row no longer refutes T5's zeta>1 consequence")
    require(sign_hypothesis and not sign_strict_conclusion,
            "the h=1 row no longer refutes the sign consequence")

    # At the event row sigma=-1.  Frozen T8(a) says eta_{j+1}<0;
    # the exact next drift is instead +1/16.  Its companion-deep half survives.
    dx = xs[j].bit_length() + a_word[j] - xs[j + 1].bit_length()
    dy = ys[j].bit_length() + b_word[j] - ys[j + 1].bit_length()
    sigma = dy - dx
    require(sigma == -1, f"event orientation is sigma={sigma}, not -1")
    require(eta[j + 1] == Fraction(1, 16),
            f"post-event drift is {eta[j + 1]}, not 1/16")
    require(not (eta[j + 1] < 0) and deep(ys[j + 1]),
            "the h=1 row no longer isolates T8(a)'s false sign half")

    # T7 and T8'(ii) still agree exactly at the same row.
    psi_actual = 2 * eta[j + 1] + xs[j + 1]
    psi_free = (p2(a_word[j] + 1) * eta[j]
                + 1 - p2(1 - e[j + 1])) / 3
    require(psi_actual == psi_free, "T7 carrier identity failed")
    t = xs[j].bit_length() - 2
    D = abs(mx)
    persistence_criterion = (
        p2(a_word[j] + 1) * D + 1
        < 3 * p2(a_word[j] + t - 1)
    )
    actual_persistence = deep(xs[j + 1]) != deep(ys[j + 1])
    require(persistence_criterion == actual_persistence == False,
            "T8'(ii) does not correctly predict healing at the boundary row")

    return {
        "status": "counterexample-confirmed",
        "arithmetic": "Python int and fractions.Fraction only",
        "map": "3*x_(j+1)=2^(a_j+1)*x_j-1, least legal mod-9 gap",
        "head": head,
        "level": level,
        "x": xs,
        "y": ys,
        "a": a_word,
        "b": b_word,
        "first_event_epoch": event_epoch,
        "e": e,
        "eta": [frac(v) for v in eta],
        "m_event": frac(mx),
        "zeta_event": frac(zeta),
        "refutes": [
            "T4 weak and positive-arm strict threshold",
            "T5 positive-arm event consequence zeta_J>1",
            "SIGN CONSEQUENCE strict conclusion",
            "T8(a) unconditional eta_(j+1)<0",
            "T8'(iii) Case-A deduction |m_j|=1",
        ],
        "same_row_survivors": [
            "T0/GT and exponent/drop ledger",
            "T2 companion-margin identity",
            "T3 event criterion",
            "T7 carrier identity",
            "T8'(ii) exact persistence criterion",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tamper-y2", type=int)
    args = parser.parse_args()
    try:
        print(json.dumps(run(args.tamper_y2), indent=2, sort_keys=True))
        return 0
    except AuditFailure as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
