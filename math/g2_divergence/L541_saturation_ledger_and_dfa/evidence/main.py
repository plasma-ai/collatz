#!/usr/bin/env python3
"""Exact evidence for L541's ledger, language, and DFA displays.

Certified here
--------------
* For every odd x < 2^20, two independent carry counts agree:
  (i) a column-by-column addition of 2x and x+1, and
  (ii) Kummer's digit-sum difference.  They satisfy

      s2(S(x)) = 2 s2(x) + 1 - v2(x+1) - c(x),

  where S is the next odd Syracuse point.
* The exact finite-prefix discounted identity, including its remainder, at
  every prefix of four 512-step reference orbits.
* The source's undefined seam string ``Om-Y=D+1-t`` has no survivor among the
  84 conventions enumerated here -- a recorded negative on THIS list only, not
  an obstruction.  Undefined symbols permit manufactured composite readings;
  clause (e) proves one distinguished reading without attributing it to the
  source.  The 84 candidates are tested on every odd x < 2^16.  This is a
  bounded convention audit, NOT a proof that no source definition exists.
* Length-n no-00 words are Fibonacci-counted for n <= 16, and
  0.694 < log2(phi) < 0.695 by exact rational root and power comparisons.
* No odd u has u,3u,9u,27u,81u all no-00.  A finite LSB-first product
  automaton is exhausted: exactly nine states are reachable and none accepts.
  Its implementation is cross-checked against direct multiplication below
  2^16, and a separate direct scan covers every odd u < 2^22.  The four-stream
  boundary has witness u=7.
* The decimal 0.415 lies below log2(4/3), by exact integer powers.

Not certified here
------------------
The registry row's Kummer-gauge Cesaro bound and the bridge identifying its
full-saturation predicate with the no-00 language are named external inputs.

Only Python integers and ``Fraction`` enter verdicts.  Deterministic; expected
runtime under half a minute.  Exit 0 means the checks above passed.
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction
from itertools import product
import sys
import time

from tools import Checker, evidence_parser


MULTIPLIERS = (1, 3, 9, 27, 81)


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def syracuse(x: int) -> int:
    y = 3 * x + 1
    return y >> v2(y)


def carry_count_kummer(x: int) -> int:
    """Carries in the binary addition 2x + (x+1), via digit sums."""
    return (2 * x).bit_count() + (x + 1).bit_count() - (3 * x + 1).bit_count()


def carry_count_columns(x: int) -> int:
    """Same carry count by an independent column-by-column simulation."""
    a, b = 2 * x, x + 1
    carry = 0
    count = 0
    while a or b or carry:
        total = (a & 1) + (b & 1) + carry
        carry = int(total >= 2)
        count += carry
        a >>= 1
        b >>= 1
    return count


def check_ledger(checker: Checker) -> None:
    agreement = True
    identity = True
    tested = 0
    for x in range(1, 1 << 20, 2):
        c1 = carry_count_kummer(x)
        c2 = carry_count_columns(x)
        agreement = agreement and c1 == c2
        identity = identity and (
            syracuse(x).bit_count()
            == 2 * x.bit_count() + 1 - v2(x + 1) - c1
        )
        tested += 1
    checker.check(
        f"Kummer and column carry counts agree on {tested} odd x < 2^20",
        agreement,
    )
    checker.check(
        f"per-step ledger identity on {tested} odd x < 2^20",
        identity,
    )


def check_discounted_prefixes(checker: Checker) -> None:
    for seed in (27, 26623, 82411, (1 << 20) - 1):
        x = seed
        weighted = Fraction(0)
        ok = True
        for i in range(512):
            term = v2(x + 1) + carry_count_kummer(x) - 1
            weighted += Fraction(term, 1 << (i + 1))
            x = syracuse(x)
            remainder = Fraction(x.bit_count(), 1 << (i + 1))
            ok = ok and Fraction(seed.bit_count()) == weighted + remainder
        checker.check(
            f"discounted ledger with exact remainder at 512 prefixes, seed {seed}",
            ok,
        )


def digit_features(x: int) -> dict[str, int]:
    bits = bin(x)[2:]
    depth = v2(x + 1)
    ones = bits.count("1")
    zeros = bits.count("0")
    zero_runs = sum(
        1
        for i, bit in enumerate(bits)
        if bit == "0" and (i == 0 or bits[i - 1] != "0")
    )
    adjacent_00 = sum(bits[i : i + 2] == "00" for i in range(len(bits) - 1))
    deletion_defect = sum(max(0, len(run) - 1) for run in bits.split("1"))
    return {
        "bit_length": len(bits),
        "one_count": ones,
        "zero_count": zeros,
        "carry_count": carry_count_kummer(x),
        "prefix_length_above_depth": len(bits) - depth,
        "ones_above_depth": ones - depth,
        # The trailing depth block consists only of ones.
        "zeros_above_depth": zeros,
        "adjacent_00_count": adjacent_00,
        "zero_run_count": zero_runs,
        "no00_deletion_defect": deletion_defect,
        "depth": depth,
    }


def check_seam_candidates(checker: Checker) -> None:
    """Bounded audit of explicitly enumerated natural readings.

    It would be dishonest to infer a global nonexistence statement from this
    scan.  Its sole conclusion is that none of THESE conventions may silently
    be selected to repair the undefined source notation.
    """

    omega_names = ("bit_length", "one_count", "carry_count")
    y_names = (
        "zero_count",
        "one_count",
        "zeros_above_depth",
        "ones_above_depth",
    )
    d_names = (
        "depth",
        "prefix_length_above_depth",
        "ones_above_depth",
        "zeros_above_depth",
        "adjacent_00_count",
        "zero_run_count",
        "no00_deletion_defect",
    )
    survivors: list[tuple[str, str, str]] = []
    first_witness: dict[tuple[str, str, str], int] = {}
    for omega_name, y_name, d_name in product(omega_names, y_names, d_names):
        candidate = (omega_name, y_name, d_name)
        for x in range(1, 1 << 16, 2):
            f = digit_features(x)
            if f[omega_name] - f[y_name] != f[d_name] + 1 - f["depth"]:
                first_witness[candidate] = x
                break
        else:
            survivors.append(candidate)

    checker.check(
        "each of the 84 conventions enumerated on this list has a counterexample "
        "among odd x < 2^16",
        len(first_witness) == 84 and not survivors,
    )
    print(
        "    seam convention audit: 84 listed candidates, 0 survivors "
        "(this list only; see clause (e))"
    )
    # Preserve the complete falsification ledger compactly and deterministically.
    for candidate in sorted(first_witness):
        print(
            "      "
            + "/".join(candidate)
            + f" first fails at x={first_witness[candidate]}"
        )


def fibonacci(n: int) -> list[int]:
    values = [0, 1]
    while len(values) <= n:
        values.append(values[-1] + values[-2])
    return values


def no00(n: int) -> bool:
    """No adjacent zero bits in the canonical binary expansion of n>0."""
    mask = (1 << n.bit_length()) - 1
    zeros = (~n) & mask
    return (zeros & (zeros >> 1)) == 0


def count_no00_words(length: int) -> int:
    if length == 0:
        return 1
    return sum("00" not in format(word, f"0{length}b") for word in range(1 << length))


def check_golden_mean(checker: Checker) -> None:
    fib = fibonacci(1100)
    checker.check(
        "length-n no-00 words equal F_(n+2), n=0..16",
        all(count_no00_words(n) == fib[n + 2] for n in range(17)),
    )

    # Consecutive Fibonacci ratios straddle the unique positive root phi of
    # z^2-z-1.  Polynomial signs verify the straddling without floats.
    r1 = Fraction(fib[101], fib[100])
    r2 = Fraction(fib[102], fib[101])
    lower, upper = min(r1, r2), max(r1, r2)
    checker.check(
        "exact rational bounds straddle phi",
        lower * lower - lower - 1 < 0 < upper * upper - upper - 1,
    )

    # phi^1000 = F_1000 phi + F_999.  Substitute the rational brackets.
    lower_power = fib[1000] * lower + fib[999]
    upper_power = fib[1000] * upper + fib[999]
    checker.check(
        "0.694 < log2(phi) < 0.695 by exact power comparisons",
        lower_power > 2**694 and upper_power < 2**695,
    )

    checker.check(
        "0.415 < log2(4/3) < 0.416 by exact integer powers",
        4**200 > 3**200 * 2**83 and 4**125 < 3**125 * 2**52,
    )


State = tuple[tuple[int, ...], tuple[int, ...], int]


def initial_state(multipliers: tuple[int, ...]) -> State:
    # u is odd, so its least-significant input bit is 1.  Every odd
    # multiplier emits output bit 1 at that column.
    return (
        tuple(multiplier // 2 for multiplier in multipliers),
        tuple(1 for _ in multipliers),
        1,
    )


def product_step(
    state: State, input_bit: int, multipliers: tuple[int, ...]
) -> State | None:
    carries, previous, _ = state
    next_carries: list[int] = []
    outputs: list[int] = []
    for multiplier, carry, prior in zip(multipliers, carries, previous):
        total = carry + multiplier * input_bit
        output = total & 1
        if prior == 0 and output == 0:
            return None
        next_carries.append(total >> 1)
        outputs.append(output)
    return (tuple(next_carries), tuple(outputs), input_bit)


def product_flush_accepts(state: State, multipliers: tuple[int, ...]) -> bool:
    """Terminate the canonical input and flush multiplier carries."""
    carries, previous, last_input = state
    if last_input != 1:
        return False  # a canonical finite binary input must end in a 1
    carries = list(carries)
    previous = list(previous)
    active = [True] * len(multipliers)
    while any(active):
        for i in range(len(multipliers)):
            if not active[i]:
                continue
            if carries[i] == 0:
                # Do not append an artificial leading zero after the product's
                # canonical most-significant bit.
                active[i] = False
                continue
            output = carries[i] & 1
            carries[i] >>= 1
            if previous[i] == 0 and output == 0:
                return False
            previous[i] = output
    return True


def automaton_accepts_integer(u: int, multipliers: tuple[int, ...]) -> bool:
    state = initial_state(multipliers)
    for position in range(1, u.bit_length()):
        next_state = product_step(state, (u >> position) & 1, multipliers)
        if next_state is None:
            return False
        state = next_state
    return product_flush_accepts(state, multipliers)


def exhaust_product_automaton(
    multipliers: tuple[int, ...],
) -> tuple[set[State], State | None]:
    start = initial_state(multipliers)
    queue: deque[State] = deque([start])
    reachable = {start}
    accepting: State | None = None
    while queue:
        state = queue.popleft()
        if product_flush_accepts(state, multipliers):
            accepting = state
            break
        for bit in (0, 1):
            next_state = product_step(state, bit, multipliers)
            if next_state is not None and next_state not in reachable:
                reachable.add(next_state)
                queue.append(next_state)
    return reachable, accepting


def check_dfa(checker: Checker) -> None:
    # Cross-check the transducer semantics against direct multiplication.
    crosscheck = True
    for u in range(1, 1 << 16, 2):
        direct = all(no00(multiplier * u) for multiplier in MULTIPLIERS)
        crosscheck = crosscheck and (
            automaton_accepts_integer(u, MULTIPLIERS) == direct
        )
    checker.check(
        "product-transducer acceptance matches direct products, odd u < 2^16",
        crosscheck,
    )

    reachable, accepting = exhaust_product_automaton(MULTIPLIERS)
    checker.check(
        "complete five-stream automaton has 9 reachable states and no acceptance",
        len(reachable) == 9 and accepting is None,
    )

    four = MULTIPLIERS[:-1]
    checker.check(
        "four-stream boundary witness u=7 survives through 27u but not 81u",
        all(no00(multiplier * 7) for multiplier in four) and not no00(81 * 7),
    )

    direct_scan = all(
        not all(no00(multiplier * u) for multiplier in MULTIPLIERS)
        for u in range(1, 1 << 22, 2)
    )
    checker.check("direct scan: no witness among odd u < 2^22", direct_scan)

    print(
        f"    DFA: {len(reachable)} reachable states, no accepting state; "
        "sharp four-stream witness u=7"
    )


def saturated_odd_words(maxlen: int) -> list[int]:
    """Every 00-free odd binary word of length 1..maxlen, generated not filtered."""
    out: list[int] = []

    def rec(value: int, length: int, last: int) -> None:
        if last == 1:
            out.append(value)
        if length == maxlen:
            return
        rec(value * 2 + 1, length + 1, 1)
        if last == 1:
            rec(value * 2, length + 1, 0)

    rec(1, 1, 1)
    return out


def three_x_plus_one_by_automaton(x: int) -> int:
    """3x+1 by the LSB-first carry automaton of _proof.md section 1."""
    bits, carry = [], 1
    for i in range(x.bit_length()):
        total = 3 * ((x >> i) & 1) + carry
        bits.append(total & 1)
        carry = total >> 1
    while carry:
        bits.append(carry & 1)
        carry >>= 1
    return sum(bit << i for i, bit in enumerate(bits))


def automaton_carry_states(x: int) -> set[int]:
    states, carry = set(), 1
    for i in range(x.bit_length()):
        carry = (3 * ((x >> i) & 1) + carry) >> 1
        states.add(carry)
    return states


def check_seam_clause(checker: Checker) -> None:
    """Clause (e): finite corroboration of its four equivalent forms."""
    maxlen = 30
    words = saturated_odd_words(maxlen)
    broken = [
        x
        for x in words
        if not (
            (3 * x + 1).bit_count() == (x).bit_count() - (x.bit_length() - (x).bit_count())
            and (3 * x + 1).bit_count() == 2 * (x).bit_count() - x.bit_length()
            and carry_count_columns(x) == x.bit_length() - v2(x + 1) + 1
            and carry_count_columns(x) - (x).bit_count()
            == (x.bit_length() - (x).bit_count()) + 1 - v2(x + 1)
            and (syracuse(x).bit_count()) == (x).bit_count() - (x.bit_length() - (x).bit_count())
        )
    ]
    checker.check(
        f"clause (e): all four seam forms on every 00-free odd word, <= {maxlen} bits",
        not broken and len(words) == 2178308,
        )
    checker.check(
        "clause (e): the proof's carry automaton computes 3x+1, all odd x < 2^16",
        all(
            three_x_plus_one_by_automaton(x) == 3 * x + 1
            for x in range(1, 1 << 16, 2)
        ),
    )
    checker.check(
        "clause (e): the carry never leaves {1,2} on the saturated stratum",
        all(
            automaton_carry_states(x) <= {1, 2}
            for x in words
            if x.bit_length() <= 22
        ),
    )
    checker.check(
        "clause (e) is sharp: x=9=1001 breaks every form once 00 appears",
        automaton_carry_states(9) == {0, 1, 2}
        and carry_count_columns(9) == 1
        and 9 .bit_length() - v2(10) + 1 == 4
        and (3 * 9 + 1).bit_count() == 3
        and (9).bit_count() - (9 .bit_length() - (9).bit_count()) == 0,
    )
    print(
        f"    clause (e): {len(words)} saturated words checked in four forms; "
        "sharpness witness x=9"
    )


def main() -> None:
    evidence_parser(
        "Verify L541's exact Kummer carry ledger, discounted prefixes, "
        "seam-convention solve, golden-mean arithmetic, the complete "
        "four-triplings product-DFA emptiness certificate, and finite "
        "corroboration of clause (e)'s seam identity through 30 bits."
    ).parse_args()
    checker = Checker()
    started = time.monotonic()

    check_ledger(checker)
    check_discounted_prefixes(checker)
    check_seam_candidates(checker)
    check_golden_mean(checker)
    check_dfa(checker)
    check_seam_clause(checker)

    print(f"L541 exact checks completed in {time.monotonic() - started:.3f}s")
    sys.exit(checker.finish())


if __name__ == "__main__":
    main()
