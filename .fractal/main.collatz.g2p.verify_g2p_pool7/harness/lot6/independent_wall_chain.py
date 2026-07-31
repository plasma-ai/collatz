#!/usr/bin/env python3
"""Forward-first exact audit of the frozen L643--L646 chain.

The author batteries walk backward heads.  This leg instead starts from
event coordinates ``3*2^t+m``, follows the forward Syracuse map, and admits a
head only when every reverse steering congruence is independently legal.
"""

from __future__ import annotations

import argparse
import itertools
from fractions import Fraction


class AuditFailure(RuntimeError):
    pass


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--t-max", type=int, default=14)
    parser.add_argument("--family-t-max", type=int, default=48)
    parser.add_argument(
        "--mutate-event-epoch",
        action="store_true",
        help="replace the witnessed first-event epoch 6 by 7; must fail",
    )
    args = parser.parse_args()
    if not 4 <= args.t_max <= 24:
        parser.error("--t-max must lie in 4..24")
    if not 4 <= args.family_t_max <= 200:
        parser.error("--family-t-max must lie in 4..200")
    return args


def v2_nonzero(n: int) -> int:
    if n == 0:
        raise AuditFailure("v2(0) is undefined")
    n = abs(n)
    return (n & -n).bit_length() - 1


def pow2_fraction(exponent: int) -> Fraction:
    if exponent >= 0:
        return Fraction(1 << exponent)
    return Fraction(1, 1 << (-exponent))


def steer(x: int) -> int:
    if x % 3 == 0:
        raise AuditFailure("steering requires a unit modulo 3")
    residue = x % 9
    for gap in range(6):
        if residue * pow(2, gap, 9) % 9 in (2, 8):
            return gap
    raise AuditFailure("mod-9 steering search exceeded its complete period")


def backstep(x: int) -> tuple[int, int]:
    gap = steer(x)
    numerator = (x << (gap + 1)) - 1
    if numerator % 3:
        raise AuditFailure("nonintegral backstep")
    child = numerator // 3
    if not (child & 1) or child % 3 == 0:
        raise AuditFailure("backstep child is not an odd unit")
    return gap, child


def forward_odd(x: int) -> tuple[int, int]:
    numerator = 3 * x + 1
    valuation = v2_nonzero(numerator)
    child = numerator // (1 << valuation)
    if not (child & 1) or child % 3 == 0:
        raise AuditFailure("forward child is not an odd unit")
    return child, valuation


def margin(x: int) -> int:
    return x - 3 * (1 << (x.bit_length() - 2))


def deep(x: int) -> bool:
    return margin(x) <= 0


def normalized_drift(x: int, y: int) -> tuple[int, Fraction]:
    exponent = y.bit_length() - x.bit_length()
    return exponent, Fraction(y) / pow2_fraction(exponent) - x


def dual_trace(head: int, level: int, epochs: int):
    x, y = head, head << (2 * level)
    rows = []
    for epoch in range(epochs + 1):
        exponent, eta = normalized_drift(x, y)
        rows.append(
            {
                "epoch": epoch,
                "x": x,
                "y": y,
                "e": exponent,
                "eta": eta,
                "mismatch": deep(x) != deep(y),
            }
        )
        if epoch < epochs:
            a, x = backstep(x)
            b, y = backstep(y)
            rows[-1]["a"] = a
            rows[-1]["b"] = b
    return rows


def compared_rows(head: int, level: int) -> int:
    """Directly execute the deficit burn defining the compared window."""
    value = head << (2 * level)
    deficit = value.bit_length() - 1
    rows = 0
    while deficit > 0:
        gap = steer(value)
        shifted = value << gap
        child = (2 * shifted - 1) // 3
        drop = shifted.bit_length() - child.bit_length()
        if drop not in (0, 1):
            raise AuditFailure("illegal deficit drop")
        rows += 1
        if deficit - (drop + 1) < 0:
            break
        deficit -= drop + 1
        value = child
    return rows


def recurrence_word_sweep() -> int:
    """Exact Fraction sweep of T1/T5/T6 over abstract finite words."""
    checked = 0
    choices = tuple(itertools.product(range(4), (-2, 0, 1, 3)))
    for length in range(1, 5):
        for letters in itertools.product(choices, repeat=length):
            eta = Fraction(0)
            zeta = Fraction(0)
            for gap, exponent in letters:
                eta = (
                    (1 << (gap + 1)) * eta
                    + 1
                    - pow2_fraction(-exponent)
                ) / 3
                zeta = ((1 << (gap + 1)) * zeta + 1) / 3
                if not eta < zeta:
                    raise AuditFailure("word envelope failed")
            if all(gap == 0 for gap, _ in letters):
                expected = 1 - Fraction(2, 3) ** length
                if zeta != expected or not zeta < 1:
                    raise AuditFailure("gap-zero envelope failed")
            # T3 itself is strict only on the eta>0 arm.  On eta<0 it gives
            # 0<m<=-eta, hence only |eta|>=1; this deliberately does not
            # smuggle L645(T4)'s stronger (and unproved there) conclusion.
            for m in range(-13, 14):
                if m == 0 or m % 3 == 0:
                    continue
                event = (-eta < m <= 0) if eta > 0 else (0 < m <= -eta)
                if event and eta > 0 and not abs(eta) > 1:
                    raise AuditFailure("positive-drift event threshold failed")
                if event and eta < 0 and not abs(eta) >= 1:
                    raise AuditFailure("negative-drift weak threshold failed")
            checked += 1
    return checked


def carry(carry_value: int, gap: int, epoch: int) -> int:
    return (1 << (gap + 1)) * carry_value + 3**epoch


def check_event_from_state(
    t: int,
    m: int,
    states: list[int],
    valuations: list[int],
    depth: int,
    level: int,
) -> None:
    head = states[depth]
    trace = dual_trace(head, level, depth)
    first = next((row["epoch"] for row in trace if row["mismatch"]), None)
    if first != depth or trace[-1]["x"] != states[0]:
        raise AuditFailure("forward candidate is not the asserted first event")
    event = trace[-1]
    eta = event["eta"]
    if margin(event["x"]) != m:
        raise AuditFailure("event margin changed")
    criterion = (-eta < m <= 0) if eta > 0 else (0 < m <= -eta)
    if not criterion or not abs(eta) > 1:
        raise AuditFailure("L645 exact event criterion/threshold failed")

    # T1 is valid only on the agreed prefix; check every such recurrence.
    for epoch in range(depth):
        row, next_row = trace[epoch], trace[epoch + 1]
        rhs = (
            (1 << (row["a"] + 1)) * row["eta"]
            + 1
            - pow2_fraction(-next_row["e"])
        ) / 3
        if rhs != next_row["eta"]:
            raise AuditFailure("pre-event drift recurrence failed")

    # L644 (I), P1 and C1, from direct carries on this itinerary.
    c = cp = 0
    A = [0]
    base_gap_sum = 0
    for epoch in range(depth):
        row = trace[epoch]
        c = carry(c, row["a"], epoch)
        cp = carry(cp, row["b"], epoch)
        base_gap_sum += row["a"]
        A.append(A[-1] + row["a"] + 1)
    zeta = Fraction(c, 3**depth)
    zeta_prime = Fraction(cp, 3**depth)
    defect = zeta - zeta_prime * pow2_fraction(-event["e"])
    if defect != eta or not eta < zeta:
        raise AuditFailure("L644 defect identity failed")
    term_sum = Fraction(0)
    for k in range(depth):
        term_sum += (
            (1 - pow2_fraction(-trace[k + 1]["e"]))
            * (1 << (A[-1] - A[k + 1]))
            / 3 ** (depth - k)
        )
    if term_sum != eta:
        raise AuditFailure("L644 term-by-term identity failed")
    if all(trace[k]["e"] >= 1 for k in range(1, depth + 1)):
        if not (eta >= zeta / 2 and m < 0):
            raise AuditFailure("L644 P1 failed")
    if m > 0:
        if not any(trace[k]["e"] <= 0 for k in range(1, depth + 1)):
            raise AuditFailure("positive-margin event did not spend its lead")
        if base_gap_sum < 2 * level:
            raise AuditFailure("L644 C1 failed")

    # L643 G1--G4 from the forward event chain, without head enumeration.
    Q = [0]
    for valuation in valuations[:depth]:
        Q.append(Q[-1] + valuation)
    C = [0]
    N = [m]
    for k in range(depth):
        C.append(3 * C[-1] + (1 << Q[k]))
        N.append(3 ** (k + 1) * m + C[-1])
    for k in range(depth + 1):
        if 3**k * states[0] != (1 << Q[k]) * states[k] - C[k]:
            raise AuditFailure("L643 G1 carry identity failed")
    ms = [m]
    ws = []
    Qm = [0]
    for _ in range(depth + 1):
        numerator = 3 * ms[-1] + 1
        valuation = v2_nonzero(numerator)
        ws.append(valuation)
        ms.append(numerator // (1 << valuation))
        Qm.append(Qm[-1] + valuation)
    gate = next(k for k in range(depth + 1) if ws[k] >= t - Qm[k])
    for k in range(min(gate, depth)):
        if valuations[k] != ws[k]:
            raise AuditFailure("L643 G2 valuation governance failed")
    for k in range(min(gate, depth) + 1):
        if N[k] != ms[k] * (1 << Q[k]):
            raise AuditFailure("L643 G2 deviation governance failed")
    if m < 0:
        if not gate < depth or not N[depth] > 0:
            raise AuditFailure("L643 G3 post-gate sign failed")
        if any(N[k] >= 0 for k in range(gate + 1)):
            raise AuditFailure("L643 G3 governed sign failed")
        d = Q[-1] - t
        if Q[gate + 1] < t or not gate + 1 <= depth <= gate + 1 + d:
            raise AuditFailure("L643 G4 boundary layer failed")

    # L646 W: compare the exact stage burn with the cancelled ledger law.
    window = compared_rows(head, level)
    beta = states[0].bit_length()
    in_window_by_stage = depth < window
    in_window_by_law = Q[-1] <= beta + 2 * level - 2
    if in_window_by_stage != in_window_by_law:
        raise AuditFailure("L646 window cancellation failed")


def forward_event_box(t_max: int) -> tuple[int, int]:
    candidates = 0
    events = 0
    margins = (-11, -7, -5, -1, 1, 5, 7)
    for t in range(2, t_max + 1):
        for m in margins:
            event_state = 3 * (1 << t) + m
            if (
                event_state < 2
                or not (event_state & 1)
                or event_state % 3 == 0
                or event_state.bit_length() != t + 2
            ):
                continue
            states = [event_state]
            valuations: list[int] = []
            legal = True
            for depth in range(1, t + 9):
                child, valuation = forward_odd(states[-1])
                states.append(child)
                valuations.append(valuation)
                legal = legal and steer(child) == valuation - 1
                if not legal:
                    break
                candidates += 1
                for level in (1, 2):
                    trace = dual_trace(child, level, depth)
                    first = next(
                        (row["epoch"] for row in trace if row["mismatch"]),
                        None,
                    )
                    if first == depth:
                        check_event_from_state(
                            t, m, states, valuations, depth, level
                        )
                        events += 1
    if events == 0:
        raise AuditFailure("forward event box found no genuine events")
    return candidates, events


def family_check(t_max: int) -> int:
    members = 0
    for t in range(4, t_max + 1, 4):
        state = 3 * (1 << t) - 1
        states = [state]
        valuations: list[int] = []
        # Reach the last odd state.  The published head may be an even
        # intermediate on the final Syracuse division, so treat that last
        # valuation separately rather than silently replacing it by its odd
        # part.
        for _ in range(t + 1):
            child, valuation = forward_odd(states[-1])
            states.append(child)
            valuations.append(valuation)
            if steer(child) != valuation - 1:
                raise AuditFailure("family retrace legality failed")
        for k in range(t):
            if states[k] != 3 ** (k + 1) * (1 << (t - k)) - 1:
                raise AuditFailure("family spine formula failed")
        V = v2_nonzero(3 ** (t + 1) - 1)
        if V != 1 or valuations[t - 1] - 1 != V:
            raise AuditFailure("family gate valuation failed")
        if valuations[t] - 1 != v2_nonzero(t + 2):
            raise AuditFailure("family post-gate valuation failed")
        head = (3 ** (t + 3) + 5) // 16
        odd_head, full_valuation = forward_odd(states[-1])
        head_shift = v2_nonzero(head)
        if odd_head != head // (1 << head_shift):
            raise AuditFailure("family head formula failed")
        if head_shift + steer(head) != full_valuation - 1:
            raise AuditFailure("family even-head variant law failed")
        for level, should_be_inside in ((1, False), (2, True)):
            trace = dual_trace(head, level, t + 2)
            first = next(
                (row["epoch"] for row in trace if row["mismatch"]), None
            )
            if first != t + 2:
                raise AuditFailure("family did not fire at the stated epoch")
            inside = (t + 2) < compared_rows(head, level)
            if inside != should_be_inside:
                raise AuditFailure("family window placement failed")
        if compared_rows(head, 2) != t + 3:
            raise AuditFailure("family event is not the last compared row")
        members += 1
    return members


def exhibit_t1_counterexample(mutate_epoch: bool) -> None:
    rows = dual_trace(137, 2, 7)
    first = next(row["epoch"] for row in rows if row["mismatch"])
    expected_epoch = 7 if mutate_epoch else 6
    if first != expected_epoch:
        raise AuditFailure(
            f"first event epoch {first} != expected {expected_epoch}"
        )
    row, next_row = rows[6], rows[7]
    claimed = (
        (1 << (row["a"] + 1)) * row["eta"]
        + 1
        - pow2_fraction(-next_row["e"])
    ) / 3
    if not (
        row["x"] == 47
        and row["y"] == 24625
        and row["eta"] == Fraction(561, 512)
        and next_row["x"] == 31
        and next_row["y"] == 32833
        and next_row["e"] == 11
        and next_row["eta"] == Fraction(-30655, 2048)
        and claimed == Fraction(6535, 6144)
        and next_row["eta"] != claimed
    ):
        raise AuditFailure("exact L645 T1 counterexample did not reproduce")
    print(
        "[FINDING] L645 T1 is false after its first margin event: "
        "head=137, l=2, j=6 has eta_6=561/512, a_6=0 and e_7=11; "
        "the stated recurrence predicts 6535/6144, but direct normalization "
        "gives eta_7=-30655/2048"
    )


def main() -> int:
    args = parse_args()
    try:
        exhibit_t1_counterexample(args.mutate_event_epoch)
        words = recurrence_word_sweep()
        print(
            "[GAP] L645 T4 does not follow from T3 on eta<0: its interval is "
            "0<m<=-eta (non-strict); for the abstract recurrence "
            "a_0=0,e_1=-2 gives eta_1=-1 and m=1 meets T3. "
            "Additional realizability algebra would be needed for strictness."
        )
        candidates, events = forward_event_box(args.t_max)
        members = family_check(args.family_t_max)
        print(
            "[PASS] surviving local fragments: "
            f"{words} exact recurrence words; {candidates} legal forward "
            f"event-state prefixes with {events} genuine events; "
            f"{members} direct m=-1 family members"
        )
        print("LOT6_FORWARD_FIRST_AUDIT_PASS")
        return 0
    except (AuditFailure, ValueError) as exc:
        print(f"[FAIL] {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
