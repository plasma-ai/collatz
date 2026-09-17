#!/usr/bin/env python3
"""Exact audit of the repaired L645 transition law.

This is deliberately independent of the author gate.  It checks the law on
three surfaces:

* the concrete h=137, ell=2 counterexample and a second realized transition
  with the same proposed head-free input tuple;
* every first margin event and four following rows in the original
  unit-head-through-13-bits corpus;
* a forward-from-event-state sweep at least as wide as the earlier batch's verifier.

Only Python integers and ``fractions.Fraction`` enter verdicts.  The output
path is an argument so a verifier can rerun without overwriting this run.
"""

from __future__ import annotations

import argparse
import json
import platform
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path


class CheckFailure(RuntimeError):
    pass


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("event_law_results.json"),
    )
    parser.add_argument(
        "--mutate-omit-drop",
        action="store_true",
        help="replace the general law's drop mismatch by zero; must fail",
    )
    parser.add_argument("--head-bits", type=int, default=13)
    parser.add_argument("--forward-t-max", type=int, default=14)
    parser.add_argument("--post-event-rows", type=int, default=4)
    args = parser.parse_args()
    if not 6 <= args.head_bits <= 16:
        parser.error("--head-bits must lie in 6..16")
    if not 4 <= args.forward_t_max <= 20:
        parser.error("--forward-t-max must lie in 4..20")
    if not 1 <= args.post_event_rows <= 10:
        parser.error("--post-event-rows must lie in 1..10")
    return args


def p2(exponent: int) -> Fraction:
    if exponent >= 0:
        return Fraction(1 << exponent)
    return Fraction(1, 1 << (-exponent))


def steer(value: int) -> int:
    """Least legal unit-child steering gap; mod 9 has period six."""
    if value <= 0 or value % 3 == 0:
        raise CheckFailure("steering requires a positive unit modulo 3")
    for gap in range(6):
        if (value << gap) % 9 in (2, 8):
            return gap
    raise CheckFailure("complete mod-9 steering search failed")


def backstep(value: int) -> tuple[int, int]:
    gap = steer(value)
    numerator = (value << (gap + 1)) - 1
    child, remainder = divmod(numerator, 3)
    if remainder or child <= 0 or not (child & 1) or child % 3 == 0:
        raise CheckFailure("illegal steered backstep")
    return gap, child


def v2_nonzero(value: int) -> int:
    if value == 0:
        raise CheckFailure("v2(0) is undefined")
    value = abs(value)
    return (value & -value).bit_length() - 1


def forward_odd(value: int) -> tuple[int, int]:
    numerator = 3 * value + 1
    valuation = v2_nonzero(numerator)
    child = numerator // (1 << valuation)
    if child <= 0 or not (child & 1) or child % 3 == 0:
        raise CheckFailure("illegal forward odd step")
    return child, valuation


def margin(value: int) -> int:
    return value - 3 * (1 << (value.bit_length() - 2))


def deep(value: int) -> bool:
    return margin(value) <= 0


def normalized_drift(x: int, y: int) -> tuple[int, Fraction]:
    exponent = y.bit_length() - x.bit_length()
    return exponent, Fraction(y) / p2(exponent) - x


@dataclass(frozen=True)
class Transition:
    x: int
    y: int
    x_next: int
    y_next: int
    a: int
    b: int
    e: int
    e_next: int
    eta: Fraction
    eta_next: Fraction
    drop_x: int
    drop_y: int
    sigma: int


def make_transition(x: int, y: int) -> Transition:
    e, eta = normalized_drift(x, y)
    a, x_next = backstep(x)
    b, y_next = backstep(y)
    e_next, eta_next = normalized_drift(x_next, y_next)
    drop_x = x.bit_length() + a - x_next.bit_length()
    drop_y = y.bit_length() + b - y_next.bit_length()
    if drop_x not in (0, 1) or drop_y not in (0, 1):
        raise CheckFailure("a bit-length drop is not binary")
    sigma = drop_y - drop_x
    return Transition(
        x=x,
        y=y,
        x_next=x_next,
        y_next=y_next,
        a=a,
        b=b,
        e=e,
        e_next=e_next,
        eta=eta,
        eta_next=eta_next,
        drop_x=drop_x,
        drop_y=drop_y,
        sigma=sigma,
    )


def old_rhs(row: Transition) -> Fraction:
    return (
        p2(row.a + 1) * row.eta + 1 - p2(-row.e_next)
    ) / 3


def general_rhs(row: Transition, mutate_omit_drop: bool = False) -> Fraction:
    sigma = 0 if mutate_omit_drop else row.sigma
    return (
        p2(row.a + 1 + sigma) * row.eta
        + (p2(row.a + 1 + sigma) - p2(row.a + 1)) * row.x
        + 1
        - p2(-row.e_next)
    ) / 3


def check_transition(row: Transition, mutate_omit_drop: bool = False) -> None:
    # The bit-length ledger is the exact reason the old cancellation can fail.
    if row.e_next != row.e + row.b - row.a - row.sigma:
        raise CheckFailure("bit-length/drop ledger failed")
    if row.drop_x != int(deep(row.x)) or row.drop_y != int(deep(row.y)):
        raise CheckFailure("a bit-length drop disagrees with the deep cut")
    if row.sigma != int(deep(row.y)) - int(deep(row.x)):
        raise CheckFailure("drop mismatch is not the cut-side mismatch")
    if general_rhs(row, mutate_omit_drop) != row.eta_next:
        raise CheckFailure(
            "general transition identity failed"
            + (" under the registered mutation" if mutate_omit_drop else "")
        )
    if row.sigma == 0 and old_rhs(row) != row.eta_next:
        raise CheckFailure("equal-drop specialization failed")
    if row.sigma != 0:
        if old_rhs(row) == row.eta_next:
            raise CheckFailure("unequal-drop row accidentally passed old T1")
        if row.eta > 0 and row.sigma != -1:
            raise CheckFailure("positive-drift event has wrong drop orientation")
        if row.eta < 0 and row.sigma != 1:
            raise CheckFailure("negative-drift event has wrong drop orientation")


def event_criterion(x: int, y: int) -> None:
    exponent, eta = normalized_drift(x, y)
    m = margin(x)
    if Fraction(margin(y)) / p2(exponent) != m + eta:
        raise CheckFailure("companion margin identity failed")
    mismatch = deep(x) != deep(y)
    criterion = (-eta < m <= 0) if eta > 0 else (0 < m <= -eta)
    if mismatch != criterion:
        raise CheckFailure("exact event interval failed")
    # Corrected threshold: weak in absolute value, strict only for eta > 0.
    if mismatch:
        if abs(eta) < 1:
            raise CheckFailure("corrected weak event threshold failed")
        if eta > 0 and not eta > 1:
            raise CheckFailure("positive-arm strict event threshold failed")


def threshold_and_gap_zero_checks() -> dict:
    # The earlier batch's abstract equality witness: it is not asserted realizable, but
    # it proves T1+T3 alone cannot yield a strict negative-arm threshold.
    eta_equal = (2 * Fraction(0) + 1 - p2(2)) / 3
    if eta_equal != -1:
        raise CheckFailure("negative-arm equality witness changed")
    m = 1
    if not (0 < m <= -eta_equal and abs(eta_equal) == 1):
        raise CheckFailure("negative-arm weak endpoint was not exercised")

    zeta = Fraction(0)
    for j in range(1, 61):
        zeta = (2 * zeta + 1) / 3
        if zeta != 1 - Fraction(2, 3) ** j or not zeta < 1:
            raise CheckFailure("gap-zero closed envelope failed")
    crossing_sups = {
        a: (Fraction(1 << (a + 1)) + 1) / 3 for a in range(6)
    }
    if crossing_sups[0] != 1 or any(
        crossing_sups[a] <= 1 for a in range(1, 6)
    ):
        raise CheckFailure("positive-threshold crossing bounds failed")
    return {
        "negative_arm_equality_witness": {
            "a_0": 0,
            "e_1": -2,
            "eta_1": str(eta_equal),
            "m": m,
            "scope": "abstract recurrence/event data; not claimed realizable",
        },
        "gap_zero_zeta_checked_j": [1, 60],
        "gap_zero_formula": "1-(2/3)^j < 1",
        "positive_crossing_sups": {
            str(a): str(value) for a, value in crossing_sups.items()
        },
    }


def trace(head: int, level: int, epochs: int) -> list[tuple[int, int]]:
    x, y = head, head << (2 * level)
    rows = [(x, y)]
    for _ in range(epochs):
        _, x = backstep(x)
        _, y = backstep(y)
        rows.append((x, y))
    return rows


def first_event_epoch(rows: list[tuple[int, int]]) -> int | None:
    return next(
        (epoch for epoch, (x, y) in enumerate(rows) if deep(x) != deep(y)),
        None,
    )


def concrete_and_collision(mutate_omit_drop: bool) -> dict:
    # The earlier batch's counterexample.
    rows = trace(137, 2, 7)
    if first_event_epoch(rows) != 6:
        raise CheckFailure("h=137,l=2 first-event epoch changed")
    counter = make_transition(*rows[6])
    if not (
        (counter.x, counter.y) == (47, 24625)
        and (counter.x_next, counter.y_next) == (31, 32833)
        and counter.e == 9
        and counter.e_next == 11
        and counter.eta == Fraction(561, 512)
        and counter.eta_next == Fraction(-30655, 2048)
        and old_rhs(counter) == Fraction(6535, 6144)
        and counter.sigma == -1
    ):
        raise CheckFailure("the exact h=137 counterexample did not reproduce")
    check_transition(counter, mutate_omit_drop)

    # Two realized first-event transitions have identical
    # (a,e,e_next,eta,sigma) but different x and eta_next.  Therefore no
    # function of the tuple requested in the plan can govern all epochs.
    collision_specs = ((77, 2, 8), (137, 1, 6))
    collisions: list[Transition] = []
    for head, level, epoch in collision_specs:
        event_rows = trace(head, level, epoch + 1)
        if first_event_epoch(event_rows) != epoch:
            raise CheckFailure("collision row is not a genuine first event")
        row = make_transition(*event_rows[epoch])
        check_transition(row, mutate_omit_drop)
        collisions.append(row)
    left, right = collisions
    left_tuple = (left.a, left.e, left.e_next, left.eta, left.sigma)
    right_tuple = (right.a, right.e, right.e_next, right.eta, right.sigma)
    expected_tuple = (0, 6, 8, Fraction(65, 64), -1)
    if left_tuple != expected_tuple or right_tuple != expected_tuple:
        raise CheckFailure("head-free collision input tuple changed")
    if not (
        left.x == 191
        and right.x == 47
        and left.eta_next == Fraction(-16127, 256)
        and right.eta_next == Fraction(-3839, 256)
        and left.eta_next != right.eta_next
    ):
        raise CheckFailure("head-free collision outputs did not separate")

    return {
        "counterexample": {
            "head": 137,
            "level": 2,
            "epoch": 6,
            "x": counter.x,
            "y": counter.y,
            "e": counter.e,
            "eta": str(counter.eta),
            "a": counter.a,
            "drop_x": counter.drop_x,
            "drop_y": counter.drop_y,
            "sigma": counter.sigma,
            "x_next": counter.x_next,
            "y_next": counter.y_next,
            "e_next": counter.e_next,
            "old_rhs": str(old_rhs(counter)),
            "actual_eta_next": str(counter.eta_next),
            "general_rhs": str(general_rhs(counter)),
        },
        "head_free_collision": {
            "common_tuple_a_e_e_next_eta_sigma": [
                expected_tuple[0],
                expected_tuple[1],
                expected_tuple[2],
                str(expected_tuple[3]),
                expected_tuple[4],
            ],
            "left": {
                "head": 77,
                "level": 2,
                "epoch": 8,
                "x": left.x,
                "eta_next": str(left.eta_next),
            },
            "right": {
                "head": 137,
                "level": 1,
                "epoch": 6,
                "x": right.x,
                "eta_next": str(right.eta_next),
            },
        },
    }


def original_head_corpus(
    head_bits: int, post_event_rows: int, mutate_omit_drop: bool
) -> dict:
    unit_heads = 0
    traces = 0
    events = 0
    positive_drift_events = 0
    negative_drift_events = 0
    checked_transitions = 0
    checked_post_event_transitions = 0
    old_law_failures = 0
    for bits in range(3, head_bits + 1):
        for head in range(1 << (bits - 1), 1 << bits):
            if head % 3 == 0:
                continue
            unit_heads += 1
            for level in (1, 2):
                traces += 1
                x, y = head, head << (2 * level)
                zeta = Fraction(0)
                first_event: int | None = None
                horizon = 3 * bits
                stop = horizon + post_event_rows
                for epoch in range(stop + 1):
                    event_criterion(x, y)
                    _, eta = normalized_drift(x, y)
                    mismatch = deep(x) != deep(y)
                    if first_event is None:
                        if epoch > 0 and not eta < zeta:
                            raise CheckFailure("agreed-prefix word envelope failed")
                        if mismatch:
                            first_event = epoch
                            events += 1
                            if eta > 0:
                                positive_drift_events += 1
                                if not zeta > 1:
                                    raise CheckFailure(
                                        "positive-arm event lacks zeta>1"
                                    )
                            else:
                                negative_drift_events += 1
                    # Match the frozen 243-event corpus exactly: a trace with
                    # no event by 3*bitlen is not searched farther merely to
                    # obtain post-event coverage.  Only traces that fired in
                    # the original horizon receive the extra rows.
                    if first_event is None and epoch == horizon:
                        break
                    if epoch == stop:
                        break
                    row = make_transition(x, y)
                    check_transition(row, mutate_omit_drop)
                    checked_transitions += 1
                    if row.sigma and old_rhs(row) != row.eta_next:
                        old_law_failures += 1
                    if first_event is not None and epoch >= first_event:
                        checked_post_event_transitions += 1
                        if epoch >= first_event + post_event_rows - 1:
                            break
                    if first_event is None:
                        zeta = (p2(row.a + 1) * zeta + 1) / 3
                    x, y = row.x_next, row.y_next
    if head_bits == 13 and events != 243:
        raise CheckFailure(f"original corpus event count {events} != 243")
    if checked_post_event_transitions < events * post_event_rows:
        raise CheckFailure("not every event received the requested post rows")
    return {
        "head_bits": head_bits,
        "unit_heads": unit_heads,
        "dual_traces": traces,
        "first_events": events,
        "positive_drift_events": positive_drift_events,
        "negative_drift_events": negative_drift_events,
        "all_transitions_checked": checked_transitions,
        "post_event_transitions_checked": checked_post_event_transitions,
        "old_law_unequal_drop_failures": old_law_failures,
        "post_event_rows_per_event": post_event_rows,
    }


def forward_event_sweep(t_max: int, mutate_omit_drop: bool) -> dict:
    legal_prefixes = 0
    events = 0
    successor_transitions = 0
    margins = (-11, -7, -5, -1, 1, 5, 7)
    for t in range(2, t_max + 1):
        for m in margins:
            event_state = 3 * (1 << t) + m
            if (
                event_state <= 0
                or not (event_state & 1)
                or event_state % 3 == 0
                or event_state.bit_length() != t + 2
            ):
                continue
            states = [event_state]
            legal = True
            for depth in range(1, t + 9):
                child, valuation = forward_odd(states[-1])
                states.append(child)
                legal = legal and steer(child) == valuation - 1
                if not legal:
                    break
                legal_prefixes += 1
                head = child
                for level in (1, 2):
                    event_rows = trace(head, level, depth + 1)
                    if first_event_epoch(event_rows) != depth:
                        continue
                    if event_rows[depth][0] != event_state:
                        raise CheckFailure("forward sweep failed to retrace state")
                    row = make_transition(*event_rows[depth])
                    event_criterion(*event_rows[depth])
                    check_transition(row, mutate_omit_drop)
                    successor_transitions += 1
                    events += 1
    if t_max == 14 and (legal_prefixes, events) != (501, 55):
        raise CheckFailure(
            f"forward sweep {(legal_prefixes, events)} != (501, 55)"
        )
    if successor_transitions != events:
        raise CheckFailure("a forward event lacks a checked successor")
    return {
        "t_max": t_max,
        "margins": list(margins),
        "legal_prefixes": legal_prefixes,
        "genuine_first_events": events,
        "event_successor_transitions_checked": successor_transitions,
    }


def main() -> int:
    args = parse_args()
    result: dict = {
        "status": "running",
        "arithmetic": "Python int and fractions.Fraction only",
        "python": platform.python_version(),
        "mutation_omit_drop": args.mutate_omit_drop,
    }
    try:
        result["exact_witnesses"] = concrete_and_collision(
            args.mutate_omit_drop
        )
        result["threshold_and_gap_zero"] = threshold_and_gap_zero_checks()
        result["original_head_corpus"] = original_head_corpus(
            args.head_bits, args.post_event_rows, args.mutate_omit_drop
        )
        result["forward_event_sweep"] = forward_event_sweep(
            args.forward_t_max, args.mutate_omit_drop
        )
        result["status"] = "pass"
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except (CheckFailure, AssertionError, ValueError) as exc:
        result["status"] = "fail"
        result["failure"] = str(exc)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
