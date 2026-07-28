#!/usr/bin/env python3
"""Probe C: the borrow-machine/quiet-window bridge at D=7153.

The single anchor is b0 = 13^{-1} mod 7153, the plus hover anchor at the
(19,12) rung.  One complete B_D orbit is computed in Python exact integers.

Checks
------
(i) For every prefix of the complete period, the emitted word w_n satisfies
    b0 + D*w_n = 2^n*b_n, hence w_n == -b0/D (mod 2^n).  At every cyclic
    offset, the number of following zero digits equals v_2(b_t).
(ii) On every integer b in (0,D), B_D agrees with
     T_(1,+D)(b) = b/2 for b even and (b+D)/2 for b odd, and the section is
     invariant.  Unit status is also invariant.
(iii) For every one of all 1705 cyclic offsets, ten concrete lengths
      (1,2,3,4,8,16,32,64,128,129), and a nonvacuous family of fixed and
      window-adapted floors, the direct coset event
      min{b0*2^{-t} mod D : t in W} >= F is checked in both implication
      directions against "the B_D run does not visit a register below F".

The +1 sign-site is the odd transition's +D carry.  The script counts and
checks every such carry.  Mod D that carry vanishes, so (iii) deliberately
compares direct quotient residues with their section representatives rather
than claiming quotient rotation alone controls size.

The finite run proves only these identifications at D=7153 and at the stated
windows; it cannot prove the missing all-conductor lower bound.  Exit 0 means
all three identifications ran to completion and their verdicts were printed.
"""

from __future__ import annotations

from math import gcd


def verdict(name: str, ok: bool, detail: str = "") -> bool:
    suffix = f" -- {detail}" if detail else ""
    print(f"{'PASS' if ok else 'FAIL'} {name}{suffix}")
    return ok


def require(ok: bool, message: str) -> None:
    if not ok:
        raise RuntimeError(message)


def v2(n: int) -> int:
    require(n > 0, "v2 called outside positive integers")
    return (n & -n).bit_length() - 1


def b_step(b: int, d_mod: int) -> tuple[int, int]:
    digit = b & 1
    return digit, (b + digit * d_mod) // 2


def t_one_plus_d(b: int, d_mod: int) -> int:
    return b // 2 if b % 2 == 0 else (b + d_mod) // 2


D = abs(2**19 - 3**12)
D_PREV = abs(2**8 - 3**5)
require(D == 7153 and D_PREV == 13, "conductor recomputation failed")
b0 = pow(D_PREV, -1, D)
require(b0 * D_PREV % D == 1, "anchor is not D_prev inverse")
print(f"CONDUCTOR D={D}, D_prev={D_PREV}, anchor b0={b0}")


states: list[int] = []
digits: list[int] = []
seen: dict[int, int] = {}
b = b0
while b not in seen:
    seen[b] = len(states)
    states.append(b)
    digit, b = b_step(b, D)
    digits.append(digit)

period = len(states)
require(b == b0 and seen[b] == 0, "machine orbit did not first close at b0")
require(all(0 < state < D for state in states), "orbit left finite section")
print(
    f"MACHINE period={period}, odd carries={sum(digits)}, "
    f"minimum register={min(states)}, maximum register={max(states)}"
)


# (i): 2-adic word identity, checked independently at every prefix.
word = 0
prefix_identity = True
for t, digit in enumerate(digits):
    word += digit << t
    next_state = states[(t + 1) % period]
    prefix_identity &= b0 + D * word == 2 ** (t + 1) * next_state
    prefix_identity &= (D * word + b0) % (2 ** (t + 1)) == 0

full_period_identity = (
    b0 + D * word == 2**period * b0
    and D * word == b0 * (2**period - 1)
)

zero_run_identity = True
max_run = 0
for start, state in enumerate(states):
    length = 0
    while digits[(start + length) % period] == 0:
        length += 1
        require(length <= period, "all-zero cyclic output encountered")
    zero_run_identity &= length == v2(state)
    max_run = max(max_run, length)

verdict(
    "C(i) output is the 2-adic expansion of -b0/D",
    prefix_identity and full_period_identity,
    f"all {period} prefixes plus full-period identity",
)
verdict(
    "C(i) zero-run length equals v2(b_t)",
    zero_run_identity,
    f"all {period} cyclic offsets; maximum={max_run}",
)


# (ii): equality with T_(1,+D), section invariance, and unit invariance.
map_equality = True
section_invariant = True
unit_invariant = True
carry_exact = True
for state in range(1, D):
    digit, image = b_step(state, D)
    map_equality &= image == t_one_plus_d(state, D)
    section_invariant &= 0 < image < D
    unit_invariant &= (gcd(state, D) == 1) == (gcd(image, D) == 1)
    if digit:
        carry_exact &= 2 * image - state == D
    else:
        carry_exact &= 2 * image - state == 0

verdict("C(ii) B_D = T_(1,+D) on (0,D)", map_equality)
verdict("C(ii) finite section (0,D) is invariant", section_invariant)
verdict("C(ii) unit section is invariant", unit_invariant)
verdict(
    "C sign-site: every odd transition consumes exactly +D",
    carry_exact and sum(digits) > 0,
    f"{sum(digits)} odd carries on the anchor period",
)


# (iii): quotient residues are recomputed directly rather than recycled from
# the machine array.  The adaptive floors M-1,M,M+1 guarantee both true and
# false event instances, preventing a vacuous implication check.
lengths = (1, 2, 3, 4, 8, 16, 32, 64, 128, 129)
fixed_floors = (1, 2, 3, 11, 13, 549, D // 8, D // 4, D // 2, D - 1)
bridge_forward = True
bridge_backward = True
state_residue_identity = True
event_true = 0
event_false = 0
event_cases = 0
for start in range(period):
    for length in lengths:
        direct_values = [
            (b0 * pow(2, -(start + j), D)) % D for j in range(length)
        ]
        machine_values = [states[(start + j) % period] for j in range(length)]
        state_residue_identity &= direct_values == machine_values
        coset_minimum = min(direct_values)
        floors = set(fixed_floors)
        floors.update(
            {
                max(1, coset_minimum - 1),
                coset_minimum,
                min(D - 1, coset_minimum + 1),
            }
        )
        for floor in floors:
            coset_event = coset_minimum >= floor
            quiet_event = all(register >= floor for register in machine_values)
            bridge_forward &= (not coset_event) or quiet_event
            bridge_backward &= (not quiet_event) or coset_event
            event_true += int(coset_event)
            event_false += int(not coset_event)
            event_cases += 1

verdict(
    "C(iii) quotient orbit equals B_D section orbit",
    state_residue_identity,
    f"all {period} offsets and {len(lengths)} lengths",
)
verdict(
    "C(iii) windowed minimum => quiet-window visitation",
    bridge_forward,
    f"{event_cases} thresholded windows",
)
verdict(
    "C(iii) quiet-window visitation => windowed minimum",
    bridge_backward,
    f"true cases={event_true}, false cases={event_false}",
)

require(event_true > 0 and event_false > 0, "bridge check was vacuous")
print("COMPLETED Probe C")
