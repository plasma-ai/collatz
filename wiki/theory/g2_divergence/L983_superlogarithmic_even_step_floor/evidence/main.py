"""Exact finite checks of the interfaces of L983's proof; --quick shortens.

Run from the repository root with uv run --no-sync python and this path.
Uses exact integers and tools.Checker; writes no files. The default run
takes a few seconds and --quick under one. For every start below 2^12
(2^8 with --quick) it checks the seed identity
x_s = -sum_(t<L) w_t 2^t 3^(-O_(t+1)) mod 2^L at L = 128 for the first odd
point x_s, the run bound used for the alternation (a maximal run of k odd
steps starting at value v has 2^k dividing v + 1) on the first 400 steps
after s, and E_t >= N(t) - 1 for every t <= 400; a mutated seed exponent
must fail on every start. The asymptotic statement rests on the proof and
on L823.
"""

from __future__ import annotations

from tools import Checker, evidence_parser

SEED_BITS = 128
HORIZON = 400


def parity_word(x: int, length: int) -> list[int]:
    """Return the first ``length`` parity bits of the shortcut orbit of x."""
    word = []
    for _ in range(length):
        word.append(x & 1)
        x = (3 * x + 1) >> 1 if x & 1 else x >> 1
    return word


def seed_residue(word: list[int], bits: int, *, shift: int = 1) -> int:
    """Return -sum_(t<bits) w_t 2^t 3^(-O_(t+shift)) modulo 2^bits."""
    modulus = 1 << bits
    total = 0
    ones = 0
    for t in range(bits):
        if word[t]:
            exponent = ones + 1 if shift == 1 else ones
            total += pow(2, t, modulus) * pow(3, -exponent, modulus)
            ones += 1
    return (-total) % modulus


def run_bound_holds(x: int, length: int) -> bool:
    """Return whether every maximal odd run within ``length`` steps obeys 2^k | v+1."""
    values = []
    for _ in range(length + 1):
        values.append(x)
        x = (3 * x + 1) >> 1 if x & 1 else x >> 1
    t = 0
    while t < length:
        if values[t] & 1:
            start = t
            while t < length and values[t] & 1:
                t += 1
            if t == length:
                break
            if (values[start] + 1) % (1 << (t - start)) != 0:
                return False
        else:
            t += 1
    return True


def main() -> int:
    """Run the L983 interface checks and return the exit code."""
    args = evidence_parser(__doc__).parse_args()
    checks = Checker()
    start_bound = 1 << (8 if args.quick else 12)
    seed_ok = alternation_ok = floor_ok = True
    mutation_failures = 0
    failure = ''
    for x0 in range(1, start_bound):
        # first odd point x_s
        x, s = x0, 0
        while x % 2 == 0:
            x >>= 1
            s += 1
        word = parity_word(x, max(SEED_BITS, HORIZON))
        if seed_residue(word, SEED_BITS) != x % (1 << SEED_BITS):
            seed_ok = False
            failure = failure or f'seed at x0={x0}'
        if seed_residue(word, SEED_BITS, shift=0) != x % (1 << SEED_BITS):
            mutation_failures += 1
        if not run_bound_holds(x, HORIZON):
            alternation_ok = False
            failure = failure or f'run bound at x0={x0}'
        # E_t >= N(t) - 1 on the original orbit for t <= HORIZON
        full = parity_word(x0, HORIZON + 1)
        evens = runs = 0
        for t in range(HORIZON + 1):
            is_start = full[t] == 1 and (t == 0 or full[t - 1] == 0)
            runs += is_start
            if evens < runs - 1:
                floor_ok = False
                failure = failure or f'floor at x0={x0}, t={t}'
            evens += full[t] == 0
    count = start_bound - 1
    checks.check(
        f'seed identity x_s = nu(w) mod 2^{SEED_BITS} for x_0 < {start_bound}',
        seed_ok,
        failure,
    )
    checks.check(
        f'2^k divides v + 1 for each maximal odd run within {HORIZON} steps',
        alternation_ok,
        failure,
    )
    checks.check(f'E_t >= N(t) - 1 for t <= {HORIZON}', floor_ok, failure)
    checks.check(
        'MUTATION exponent O_t in place of O_(t+1) fails on every start',
        mutation_failures == count,
        f'{mutation_failures} of {count}',
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
