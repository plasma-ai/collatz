#!/usr/bin/env python3
"""Independent exact-arithmetic reproduction and refutation harness for lot 2.

This is deliberately structurally disjoint from the frozen evidence:

* the height dictionary is checked exhaustively over all bitmasks through
  length 11, rather than on a hand-picked word list;
* factor counts use a suffix automaton, rather than materializing a set of
  substrings;
* the 19/10 optimization is independently enumerated as an integer LP grid;
* the least-good-q attack uses rolling K-bit integer masks and scans upward
  from q=1, rather than beginning near a heuristic q0 and scanning only a
  bounded distance downward.

Only integers and Fraction are used.  A zero exit means that the surviving
identities reproduced and the three exhibited frozen-artifact defects fired.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction
import sys


CHECKS = 0
FAILURES = 0


def check(ok: bool, label: str, failing_input: str) -> None:
    """Record one check and name the exact input that would make it fail."""
    global CHECKS, FAILURES
    CHECKS += 1
    if not ok:
        FAILURES += 1
    print(
        f"{'PASS' if ok else 'FAIL'} {label} "
        f"-- failing input: {failing_input}"
    )


def bits(mask: int, n: int) -> tuple[int, ...]:
    return tuple((mask >> (n - 1 - i)) & 1 for i in range(n))


def prefix_coordinates(w: tuple[int, ...] | list[int]) -> tuple[list[int], list[Fraction]]:
    """Return O_N and H_N from the defining affine carry, for every prefix."""
    ones = [0]
    heights = [Fraction(1)]
    carry = 0
    odd_count = 0
    for j, bit in enumerate(w):
        if bit:
            carry = 3 * carry + (1 << j)
            odd_count += 1
        ones.append(odd_count)
        heights.append(Fraction(3**odd_count + carry, 1 << (j + 1)))
    return ones, heights


def all_window_multiplier(ones: list[int], n: int) -> Fraction:
    """max 3^{O_j-O_i}/2^{j-i} over 0 <= i <= j <= n, empty included."""
    best = Fraction(1)
    for i in range(n + 1):
        for j in range(i, n + 1):
            candidate = Fraction(3 ** (ones[j] - ones[i]), 1 << (j - i))
            if candidate > best:
                best = candidate
    return best


def exhaustive_dictionary() -> tuple[int, int]:
    words_checked = 0
    prefix_checks = 0
    for n in range(12):
        for mask in range(1 << n):
            w = bits(mask, n)
            ones, height = prefix_coordinates(w)
            h_star = Fraction(1)
            for j in range(n + 1):
                h_star = max(h_star, height[j])
                best = all_window_multiplier(ones, j)
                # Lemma 1, Lemma 1', Lemma 2', and Theorem D' in exact form.
                assert (
                    height[j] + 1
                    <= 2 * Fraction(3, 2) ** j
                ), ("universal ceiling", n, mask, j)
                assert (
                    h_star + 1
                    <= 2 * Fraction(3, 2) ** ones[j]
                ), ("ones ceiling", n, mask, j)
                assert h_star + 1 > best, ("FHI", n, mask, j, best, h_star)
                assert best / 2 <= h_star, ("dictionary lower", n, mask, j)
                assert h_star <= (1 + ones[j]) * best, (
                    "dictionary upper",
                    n,
                    mask,
                    j,
                )
                prefix_checks += 1
            words_checked += 1
    return words_checked, prefix_checks


print("== R1: exhaustive height/factor dictionary ==")
try:
    word_count, prefix_count = exhaustive_dictionary()
    exhaustive_ok = True
except AssertionError as exc:
    exhaustive_ok = False
    print(f"EXHAUSTIVE WITNESS {exc.args!r}")
    word_count = prefix_count = 0
check(
    exhaustive_ok and word_count == (1 << 12) - 1 and prefix_count > 0,
    "all binary words of lengths 0..11 satisfy Lemmas 1/1'/2' and both D' bounds",
    "a bitmask/prefix whose exact Fraction comparison violates one displayed bound",
)
print(f"EXHAUSTIVE_WORDS={word_count} PREFIX_CHECKS={prefix_count}")


print("== R2: 0^m1 routing regression and R convention ==")
regression_rows: list[tuple[int, Fraction, Fraction, Fraction]] = []
for m in range(3, 13):
    w = [0] * m + [1]
    ones, height = prefix_coordinates(w)
    best = all_window_multiplier(ones, len(w))
    h_star = max(height)
    regression_rows.append((m, height[-1], best / 2, h_star))
check(
    all(h_now < half_best <= h_star for _, h_now, half_best, h_star in regression_rows),
    "per-time all-window lower bound fails on every 0^m1 tested, while H* lower holds",
    "an m in 3..12 for which H_N >= 2^E/2 or H*_N < 2^E/2",
)
print(
    "REGRESSION_ROWS="
    + repr([(m, str(h), str(b), str(hs)) for m, h, b, hs in regression_rows])
)

r_cases = 0
r_ok = True
for n in range(1, 13):
    for mask in range(1 << n):
        w = bits(mask, n)
        for k in range(1, min(4, n) + 1):
            first: dict[tuple[int, ...], int] = {}
            for start in range(n - k + 1):
                first.setdefault(w[start : start + k], start)
            if len(first) == 1 << k:
                r = 1 + max(first.values())
                if not (len(first) <= r):
                    r_ok = False
                ones_start = first[(1,) * k]
                h = r + k
                if not (ones_start + k <= h):
                    r_ok = False
                r_cases += 1
check(
    r_ok and r_cases > 0,
    "R=1+max first-occurrence start gives p<=R and h=R+K contains 1^K",
    "a finite full-language word of length <=12 with p>R or the 1^K factor ending after h",
)
print(f"R_CONVENTION_FULL_LANGUAGE_CASES={r_cases}")


print("== R3: consequence-sentence counterexample E -> infinity but not DIV* ==")
# Infinite word: 1^i 0^(2i+2), i=1,2,... .  The exact proof is:
# every prefix after the i-th run contains 1^i, so 2^E >= (3/2)^i -> infinity;
# if H before the run is <=1, then H after it is <2(3/2)^i, and the following
# 2i+2 zeros leave H <= (1/2)(3/8)^i -> 0.
counter_word: list[int] = []
end_rows: list[tuple[int, Fraction, Fraction, Fraction]] = []
h = Fraction(1)
structure_ok = True
for i in range(1, 21):
    block_start = len(counter_word)
    counter_word.extend([1] * i)
    structure_ok = structure_ok and counter_word[block_start:] == [1] * i
    for _ in range(i):
        h = (3 * h + 1) / 2
    run_multiplier = Fraction(3, 2) ** i
    counter_word.extend([0] * (2 * i + 2))
    structure_ok = (
        structure_ok
        and counter_word[block_start + i :] == [0] * (2 * i + 2)
    )
    h /= 1 << (2 * i + 2)
    endpoint_bound = Fraction(1, 2) * Fraction(3, 8) ** i
    end_rows.append((i, run_multiplier, h, endpoint_bound))
check(
    structure_ok
    and all(
        end_rows[j][1] < end_rows[j + 1][1]
        and end_rows[j][2] <= end_rows[j][3]
        for j in range(len(end_rows) - 1)
    )
    and end_rows[-1][2] <= end_rows[-1][3],
    "exhibited word has unbounded prefix-max window multiplier but H has a subsequence to 0",
    "a block i for which 1^i is absent, (3/2)^i fails to increase, or H_end exceeds (1/2)(3/8)^i",
)
print(
    "E_NOT_DIV_ENDPOINTS_HEAD="
    + repr(
        [
            (i, str(multiplier), str(h_end), str(bound))
            for i, multiplier, h_end, bound in end_rows[:4]
        ]
    )
)
print(
    "E_NOT_DIV_ENDPOINTS_CHECKED=20 "
    f"LAST_MULTIPLIER={end_rows[-1][1]} LAST_BOUND={end_rows[-1][3]}"
)
print(
    "REFUTATION consequence `E_w(N) -> infinity implies DIV*(w)`: "
    "E is a prefix maximum and only forces H*_w(N) -> infinity"
)


print("== R4: strict 5/3 ceiling counterexample from the page's own extremal ==")


def extremal_schedule(d0: int, count: int) -> list[int]:
    out = [d0]
    for _ in range(count - 1):
        out.append((5 * out[-1] + 2) // 3)
    return out


ds = extremal_schedule(21, 24)
anchors: list[int] = []
pos = 0
for d in ds:
    anchors.append(pos)
    pos += d + 1
scores = [3 * d - 2 * r for d, r in zip(ds, anchors)]
drops = [scores[i] - scores[i + 1] for i in range(len(scores) - 1)]
equal_transitions = [
    (i, ds[i], ds[i + 1])
    for i in range(len(ds) - 1)
    if 3 * ds[i + 1] == 5 * ds[i] + 2
]
check(
    all(drop in (0, 1, 2) for drop in drops)
    and bool(equal_transitions)
    and all(ds[i] < ds[i + 1] for i in range(len(ds) - 1)),
    "boundary schedule has nonincreasing anchor scores and depths tending upward despite equality steps",
    "a transition with a score rise, no equality 3d_{i+1}=5d_i+2, or a non-increasing depth",
)
print(f"EQUALITY_TRANSITIONS_HEAD={equal_transitions[:5]} SCORE_DROPS_HEAD={drops[:12]}")
print(
    "REFUTATION strict H1 condition: nonincrease (<=), not strict decrease (<), "
    "is enough; equality occurs in the displayed W_{5/3} schedule"
)


print("== R5: 19/10 LP and suffix-automaton extremal count ==")


def ceil_div(a: int, b: int) -> int:
    return -(-a // b)


lp_ok = True
lp_minima: list[tuple[int, Fraction, tuple[int, int, int, int]]] = []
for length in (10, 20, 30, 40, 60, 80, 100, 120):
    best: tuple[int, tuple[int, int, int, int]] | None = None
    for u in range(0, length // 2 + 1):
        for w1 in range(u + 1, length + 1):
            for w2 in range(w1, length + 1):
                mass = max(
                    ceil_div(5 * u, 2),
                    ceil_div(3 * w1, 2),
                    ceil_div(3 * w2, 2) - w1,
                )
                if u <= length - w1:
                    objective = mass + length - w2
                else:
                    objective = mass - u + length - w1
                if 10 * objective < 9 * length:
                    lp_ok = False
                row = (objective, (u, w1, w2, mass))
                if best is None or row < best:
                    best = row
    assert best is not None
    lp_minima.append((length, Fraction(best[0], length), best[1]))
check(
    lp_ok,
    "independent integer-grid enumeration satisfies the LP floor F/L>=9/10",
    "integers L,u,w1,w2,m obeying all three mass constraints with 10F<9L",
)
print(
    "LP_MINIMA="
    + repr([(n, str(value), witness) for n, value, witness in lp_minima])
)


@dataclass
class State:
    length: int = 0
    link: int = -1
    next: dict[str, int] = field(default_factory=dict)


class SuffixAutomaton:
    def __init__(self) -> None:
        self.states = [State()]
        self.last = 0

    def extend(self, char: str) -> None:
        states = self.states
        current = len(states)
        states.append(State(length=states[self.last].length + 1))
        p = self.last
        while p >= 0 and char not in states[p].next:
            states[p].next[char] = current
            p = states[p].link
        if p < 0:
            states[current].link = 0
        else:
            q = states[p].next[char]
            if states[p].length + 1 == states[q].length:
                states[current].link = q
            else:
                clone = len(states)
                states.append(
                    State(
                        length=states[p].length + 1,
                        link=states[q].link,
                        next=dict(states[q].next),
                    )
                )
                while p >= 0 and states[p].next.get(char) == q:
                    states[p].next[char] = clone
                    p = states[p].link
                states[q].link = clone
                states[current].link = clone
        self.last = current

    def count_at_length(self, k: int) -> int:
        return sum(
            1
            for index, state in enumerate(self.states)
            if index != 0
            and self.states[state.link].length < k <= state.length
        )


def closed_extremal_count(k: int, schedule: list[int]) -> int:
    total = 1 + k
    for i in range(1, len(schedule)):
        if schedule[i] <= k - 2:
            total += min(schedule[i - 1], k - 2 - schedule[i]) + 1
    return total


sam_schedule = extremal_schedule(21, 16)
sam_word = "".join("1" * d + "0" for d in sam_schedule)
sam = SuffixAutomaton()
for char in sam_word:
    sam.extend(char)
sam_ks = (16, 23, 37, 61, 64, 101, 128, 167, 256, 279, 465, 512)
sam_rows = [
    (k, sam.count_at_length(k), closed_extremal_count(k, sam_schedule))
    for k in sam_ks
]
check(
    all(direct == formula for _, direct, formula in sam_rows),
    "suffix-automaton exact factor counts agree with the extremal closed form",
    "a listed K for which SAM_count(K) differs from 1+K+the displayed sum",
)
print(f"SUFFIX_AUTOMATON_ROWS={sam_rows}")

ratio_schedule = extremal_schedule(21, 40)
ratios = [
    Fraction(closed_extremal_count(ratio_schedule[i] + 2, ratio_schedule), ratio_schedule[i] + 2)
    for i in range(6, len(ratio_schedule))
]
check(
    all(ratios[i] <= ratios[i + 1] for i in range(len(ratios) - 1))
    and all(ratio < Fraction(19, 10) for ratio in ratios)
    and Fraction(19, 10) - ratios[-1] < Fraction(1, 10**8),
    "extremal ratios at K_i=d_i+2 rise from below to within 1e-8 of 19/10",
    "an index i>=6 with a decreasing ratio, a ratio >=19/10, or terminal deficit >=1e-8",
)
print(
    "EXTREMAL_RATIO_HEAD_TAIL="
    + repr([str(r) for r in ratios[:3] + ratios[-3:]])
)


print("== R6: independent rolling-mask least-good-q attack ==")


def good_q(k: int, q: int) -> bool:
    length = k * (k + 4) * (1 << k)
    x = 3**q + 1
    y = Fraction(1)
    ymax = Fraction(1)
    mask = (1 << k) - 1
    rolling = 0
    seen = 0
    for index in range(length):
        bit = x & 1
        x = (3 * x + 1) // 2 if bit else x // 2
        y = (3 * y + 1) / 2 if bit else y / 2
        ymax = max(ymax, y)
        rolling = ((rolling << 1) | bit) & mask
        if index + 1 >= k:
            seen |= 1 << rolling
    rich = seen == (1 << (1 << k)) - 1
    low = ymax <= Fraction(length) ** 6
    return rich and low


printed = {2: 3, 3: 3, 4: 73, 5: 658, 6: 2172, 7: 5968}
first_good: dict[int, int] = {}
for k, expected_cap in printed.items():
    first_good[k] = next(q for q in range(1, expected_cap + 1) if good_q(k, q))
least_rows = [(k, first_good[k], printed[k]) for k in sorted(printed)]
check(
    first_good == {2: 3, 3: 3, 4: 4, 5: 15, 6: 27, 7: 63},
    "upward q scan reproduces the actual first good q for K=2..7",
    "a K in 2..7 whose upward first satisfying q differs from the displayed verifier table",
)
check(
    all(first_good[k] < printed[k] for k in (4, 5, 6, 7)),
    "frozen least-good-q rows are refuted at K=4,5,6,7",
    "failure to find a good q below the frozen printed row at any of K=4..7",
)
print(f"LEAST_GOOD_Q_ROWS={least_rows}")
print(
    "REFUTATION reproducibility claim: the frozen search starts near q0 and "
    "checks at most 250 lower q, so its K=4..7 rows are not minima"
)


print("== R7: corrected cap-law scope ==")
cap_rows = []
for k in range(1, 13):
    p = 1 << k
    phi_at_p = 1 << p  # Phi(n)=2^n, gamma=h=1
    cap_rows.append((k, phi_at_p, (1 << k) + 2, phi_at_p > (1 << k) + 2))
check(
    cap_rows[0][1] == cap_rows[0][2]
    and all(row[3] for row in cap_rows[1:]),
    "cap law is eventual only: equality at K=1, strict non-firing for K>=2 in the control",
    "Phi(n)=2^n, p(K)=2^K failing equality at K=1 or strict dominance at a tested K>=2",
)
print(
    "CAP_ROWS="
    + repr([(k, phi, rhs, strict) for k, phi, rhs, strict in cap_rows[:4]])
)


print()
print(f"checks={CHECKS} failures={FAILURES}")
if FAILURES:
    print("LOT2_REPRODUCTION_VERDICT=unresolved")
    sys.exit(1)
print("LOT2_REPRODUCTION_VERDICT=refuted-as-stated")
