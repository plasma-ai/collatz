#!/usr/bin/env python3
"""Three-state right transducers for x -> 2x and even x -> x/2 in base 3/2."""
import argparse
import csv
from fractions import Fraction as F
from pathlib import Path


def digits(n):
    """Canonical base-3/2 digits, least significant first."""
    assert n >= 0
    out = []
    while n:
        a = (2 * n) % 3
        out.append(a)
        n = (2 * n - a) // 3
    return out


def normalize(ds):
    ds = list(ds)
    while ds and ds[-1] == 0:
        ds.pop()
    return ds


def value(ds):
    return sum((F(a, 2) * F(3, 2) ** k for k, a in enumerate(ds)), F(0))


def double_transition(c, a):
    """N'_k=2N_k+c; input a is a digit of N and output b of N'."""
    b = (2 * (a + c)) % 3
    num = 2 * c + 2 * a - b
    assert num % 3 == 0
    return b, num // 3


def half_transition(c, b):
    """Inverse transition: input b is a digit of N'=2N, output a of N."""
    a = (2 * b - c) % 3
    num = 2 * c + 2 * a - b
    assert num % 3 == 0
    return a, num // 3


def twice(ds, seen=None):
    c, out = 0, []
    for a in ds:
        if seen is not None:
            seen.add(c)
        b, c = double_transition(c, a)
        out.append(b)
    if seen is not None:
        seen.add(c)
    # Finite final output: the canonical expansion of the terminal carry.
    out.extend(digits(c))
    return normalize(out)


def half_even(ds, seen=None):
    c, out = 0, []
    for b in ds:
        if seen is not None:
            seen.add(c)
        a, c = half_transition(c, b)
        out.append(a)
    if seen is not None:
        seen.add(c)
    assert c == 0, "input is outside the canonical even-integer domain"
    return normalize(out)


def inverse_relation(ds):
    """Outputs accepted by the five-state inverse of the doubling transducer.

    The three carry states use the swapped main transitions.  Its terminal
    gadget consumes digits(c) on the input tape and epsilon on the output tape;
    this adds one intermediate state (for c=2) and one accept state.  We
    restrict the output tape to canonical L_{3/2} words, the stated domain.
    """
    c, out, accepted = 0, [], []
    for k in range(len(ds) + 1):
        if list(ds[k:]) == digits(c) and (not out or out[-1] != 0):
            accepted.append(tuple(out))
        if k < len(ds):
            a, c = half_transition(c, ds[k])
            out.append(a)
    return sorted(set(accepted))


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


ap = argparse.ArgumentParser()
ap.add_argument("--max-small", type=int, required=True)
ap.add_argument("--samples-per-band", type=int, required=True)
ap.add_argument("--orbit-steps", type=int, required=True)
ap.add_argument("--out-dir", type=Path, required=True)
args = ap.parse_args()
assert args.max_small >= 40
args.out_dir.mkdir(parents=True, exist_ok=True)

# Sanity and value-map round trips, including the brief's mandatory 1..40.
double_states, half_states = set(), set()
for n in range(args.max_small + 1):
    ds = digits(n)
    assert value(ds) == n
    assert twice(ds, double_states) == digits(2 * n)
    assert half_even(digits(2 * n), half_states) == ds
    assert inverse_relation(digits(2 * n)) == [tuple(ds)]

# Exhaustive transition closure from the initial carry state.
def closure(step):
    reached, frontier = {0}, [0]
    while frontier:
        c = frontier.pop()
        for a in range(3):
            _, d = step(c, a)
            if d not in reached:
                reached.add(d)
                frontier.append(d)
    return reached


double_closure = closure(double_transition)
half_closure = closure(half_transition)
assert double_closure == half_closure == {0, 1, 2}
assert double_states <= double_closure and half_states <= half_closure

with (args.out_dir / "transition_table.tsv").open("w", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["machine", "carry", "input_digit", "output_digit", "next_carry"])
    for name, step in (("double", double_transition), ("half", half_transition)):
        for c in sorted(closure(step)):
            for a in range(3):
                b, d = step(c, a)
                w.writerow([name, c, a, b, d])
    w.writerow(["double_terminal", 0, "eps", "eps", "accept"])
    w.writerow(["double_terminal", 1, "eps", 2, "accept"])
    w.writerow(["double_terminal", 2, "eps", 1, "terminal_aux"])
    w.writerow(["double_terminal", "terminal_aux", "eps", 2, "accept"])
    w.writerow(["half_terminal_inverse", 0, "eps", "eps", "accept"])
    w.writerow(["half_terminal_inverse", 1, 2, "eps", "accept"])
    w.writerow(["half_terminal_inverse", 2, 1, "eps", "terminal_aux"])
    w.writerow(["half_terminal_inverse", "terminal_aux", 2, "eps", "accept"])

# Replay the route utility's sample generation verbatim.
bands = [8, 16, 24, 32, 48, 64, 96, 128]
size_count = 0
for bits in bands:
    lo = 1 << (bits - 1)
    span = (1 << (bits - 1)) - 1
    for i in range(args.samples_per_band):
        m = lo + span * (2 * i + 1) // (2 * args.samples_per_band)
        m |= 1
        assert twice(digits(m)) == digits(2 * m)
        assert half_even(digits(2 * m)) == digits(m)
        assert inverse_relation(digits(2 * m)) == [tuple(digits(m))]
        size_count += 1

orbit_count = 0
for seed in (27, 703, 26623):
    x = seed
    for _ in range(args.orbit_steps):
        if x % 2 == 0:
            assert half_even(digits(x)) == digits(x // 2)
            assert inverse_relation(digits(x)) == [tuple(digits(x // 2))]
            orbit_count += 1
        x = T(x)

assert args.samples_per_band == 25 and size_count == 200
assert args.orbit_steps == 250 and orbit_count == 345
print("base-3/2 value round trips 1..40: PASS")
print("small exhaustive integer checks", args.max_small + 1)
print("doubling reachable carry states", sorted(double_closure), "state_count", len(double_closure))
print("halving reachable carry states", sorted(half_closure), "state_count", len(half_closure))
print("pure two-tape transducer states", 5, "(3 carry + terminal_aux + accept)")
print("doubling final outputs", {c: digits(c) for c in sorted(double_closure)})
print("route size-band replays", size_count, "bands", bands)
print("route even-orbit replays", orbit_count, "seeds", [27, 703, 26623])
print("PASS finite-state doubling and inverse halving on every tested input")
