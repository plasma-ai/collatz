#!/usr/bin/env python3
"""Independent bounded attack on the five-control-state decidability proof.

This is deliberately *not* a proof of the unbounded theorem.  It exhausts all
5^6 transition-table shapes containing HALT and all starts with each counter at
most MAX_COUNTER.  An orbit is accepted only if it halts or if a pair of
visits to the same control state satisfies the page's recurrence-certificate
criterion, including the "no intervening zero event" condition recorded by
zero-event counters.

All arithmetic is exact Python integer arithmetic.
"""

import argparse
from itertools import product

# Control states: 0=INC0, 1=INC1, 2=DEC0, 3=DEC1, 4=HALT.


def advance(
    targets: tuple[int, ...],
    state: int,
    x: int,
    y: int,
    zero0: int,
    zero1: int,
) -> tuple[int, int, int, int, int]:
    if state == 0:
        return targets[0], x + 1, y, zero0, zero1
    if state == 1:
        return targets[1], x, y + 1, zero0, zero1
    if state == 2:
        if x:
            return targets[2], x - 1, y, zero0, zero1
        return targets[3], x, y, zero0 + 1, zero1
    if state == 3:
        if y:
            return targets[4], x, y - 1, zero0, zero1
        return targets[5], x, y, zero0, zero1 + 1
    return state, x, y, zero0, zero1


def orbit_is_decided(
    targets: tuple[int, ...], start: tuple[int, int, int], cap: int
) -> tuple[bool, str, int]:
    state, x, y = start
    zero0 = zero1 = 0
    seen: list[list[tuple[int, int, int, int]]] = [[] for _ in range(5)]
    for step_number in range(cap):
        if state == 4:
            return True, "halt", step_number
        for old_x, old_y, old_zero0, old_zero1 in seen[state]:
            counter0_certified = (
                x == old_x or (x > old_x and zero0 == old_zero0)
            )
            counter1_certified = (
                y == old_y or (y > old_y and zero1 == old_zero1)
            )
            if counter0_certified and counter1_certified:
                return True, "recurrence-certificate", step_number
        seen[state].append((x, y, zero0, zero1))
        state, x, y, zero0, zero1 = advance(
            targets, state, x, y, zero0, zero1
        )
    return False, "cap", cap


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-counter", type=int, required=True)
    parser.add_argument("--cap", type=int, required=True)
    args = parser.parse_args()
    if args.max_counter < 0 or args.cap <= 0:
        parser.error("bounds must satisfy max-counter >= 0 and cap > 0")

    shapes = 0
    halt_containing_shapes = 0
    orbits = 0
    unresolved: list[tuple[tuple[int, ...], tuple[int, int, int]]] = []
    for targets in product(range(5), repeat=6):
        shapes += 1
        if 4 not in targets:
            continue
        halt_containing_shapes += 1
        witness = None
        for state in range(4):
            for x in range(args.max_counter + 1):
                for y in range(args.max_counter + 1):
                    orbits += 1
                    decided, _, _ = orbit_is_decided(
                        targets, (state, x, y), args.cap
                    )
                    if not decided:
                        witness = (state, x, y)
                        break
                if witness is not None:
                    break
            if witness is not None:
                break
        if witness is not None:
            unresolved.append((targets, witness))

    assert shapes == 5**6 == 15_625
    assert halt_containing_shapes == 5**6 - 4**6 == 11_529
    assert not unresolved, unresolved[:10]
    print(
        "PASS bounded five-state attack:",
        {
            "shapes": shapes,
            "halt_containing_shapes": halt_containing_shapes,
            "starts_checked": orbits,
            "cap": args.cap,
            "max_counter": args.max_counter,
            "unresolved_halt_containing_shapes": len(unresolved),
        },
    )


if __name__ == "__main__":
    main()
