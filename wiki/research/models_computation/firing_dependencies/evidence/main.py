"""Exact finite evidence for cyclic firing dependencies and native successors.

Run from the repository root:
uv run --no-sync python wiki/research/models_computation/firing_dependencies/evidence/main.py

Uses integers and Fraction arithmetic, the local fixtures.json, local helpers,
and tools.Checker. No private files, PDFs, network, or optional packages.
Checks actual input-labeled FIFO executions in two orders; legal regions,
omitted pockets, reverse quotas/heights; the central schedule counterexamples;
all native inputs and stable fibers of six small fixtures; one larger
nondyadic unit-return fiber; phase credit and full binary conjugacy; and
two-site finite counting observations through input 600. Expected runtime:
about a minute or less on an ordinary workstation. There is no quick mode.
These are finite witnesses and construction checks, not a cycle-exclusion
proof, universal enumeration, or independent mathematical review.
"""

import json
from collections import defaultdict
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path

from tools import Checker, evidence_parser
from util.networks import (
    apply_l,
    binary_layout,
    binary_stabilize,
    colored,
    count_two,
    decode,
    fiber_label,
    fifo_execution,
    finite_period,
    inverse,
    native_data,
    periodic_states,
    reachable,
    reverse_height,
    script_region,
    stabilize,
    successor,
    thresholds,
)


def check_execution(check, fixture, k, expected=None):
    name, m, q = fixture["name"], fixture["m"], thresholds(fixture["a"])
    source = tuple(qi + k - 1 for qi in q)
    final, u = stabilize(source, q, m)
    e = tuple(qi - 1 - fi for qi, fi in zip(q, final))
    prefix = f"{name}, input {k}"
    first = fifo_execution(q, m, k)
    second = fifo_execution(q, m, k, reverse_order=True)
    check.check(prefix + ": FIFO graphs and endpoints agree in two orders",
                first[:3] == second[:3] and first[1:3] == (u, final))
    # Check conservation of individually labeled initial and external tokens.
    for input_first in (False, True):
        graph, counts, state, _, _ = fifo_execution(q, m, k, input_first=input_first)
        consumed = [token for packet in graph.values() for token in packet]
        check.check(prefix + f": unique consumed tokens, input_first={input_first}",
                    len(consumed) == len(set(consumed)) and counts == u and state == final)
        check.check(prefix + f": original source labels, input_first={input_first}",
                    all((t[0] != "U" or 0 <= t[2] < k)
                        and (t[0] != "P" or 0 <= t[2] < q[t[1]] - 1)
                        for t in consumed))
    legal = reachable(source, q, m, u)
    raw = script_region(source, q, m)
    check.check(prefix + ": legal prefixes equal bounded balance region",
                legal == script_region(source, q, m, u))
    pocket_source = tuple(fi + m - qi for fi, qi in zip(final, q))
    pocket = script_region(pocket_source, q, m)
    translated = {tuple(ui + 1 + hi for ui, hi in zip(u, h)) for h in pocket}
    check.check(prefix + ": exact disjoint omitted pocket",
                raw == legal | translated and not legal & translated)
    reverse = reachable(final, q, m, u, reverse=True)
    check.check(prefix + ": independently constructed reverse region is dual",
                reverse == {tuple(ui - vi for ui, vi in zip(u, v)) for v in legal})
    height = max(first[3].values(), default=0)
    check.check(prefix + ": independent reverse DAG has the same height",
                reverse_height(final, q, m, u) == height)
    for cut in range(len(q)):
        weights = [0] * len(q)
        start = (cut + 1) % len(q)
        weights[start] = m ** len(q)
        i = start
        while i != cut:
            j = (i + 1) % len(q)
            numerator = weights[i] * q[i]
            if numerator % m:
                raise RuntimeError("cut weight lost integrality")
            weights[j] = numerator // m
            i = j
        determinant = prod(q) - m ** len(q)
        check.check(prefix + f": cut {cut} is weighted balance",
                    sum(wi * ei for wi, ei in zip(weights, e)) + k * sum(weights)
                    == m * determinant * u[cut])
    if expected:
        check.check(prefix + ": exact retained counts and height",
                    (len(legal), len(raw), height)
                    == (expected["prefixes"], expected["raw"], expected["height"]))
    if fixture["name"] in ("plus5_13", "plus5_17"):
        missing = sum(tuple(ui - vi for ui, vi in zip(u, v)) not in legal for v in legal)
        check.check(prefix + ": forward reflection fails",
                    missing == (200 if name == "plus5_13" else 72))
    return final, u


def check_binary(check, fixture, k):
    m, q = fixture["m"], thresholds(fixture["a"])
    name = f"{fixture['name']}, input {k}"
    source = tuple(qi + k - 1 for qi in q)
    final, u = stabilize(source, q, m)
    virtual, unext = stabilize(tuple(si + 1 for si in source), q, m)
    lower, vlower = colored(q, m, k, False)
    upper, vupper = colored(q, m, k, True)
    check.check(name + ": lower color retains original input",
                vlower == u and lower == tuple(fi // 2 for fi in final))
    check.check(name + ": upper color carries exactly one extra input",
                vupper == unext and upper == tuple(fi // 2 for fi in virtual))
    lengths, offsets, production = binary_layout(q, m)
    initial = [1] * len(production)
    for start in offsets:
        initial[start] += k
    runs = [binary_stabilize(initial, production, order) for order in (False, True)]
    check.check(name + ": binary orders have the same bits and counts",
                runs[0][:2] == runs[1][:2])
    for bits, counts, last in runs:
        collapsed = tuple(counts[start + length - 1]
                          for start, length in zip(offsets, lengths))
        check.check(name + ": binary execution decodes literally",
                    decode(bits, lengths, offsets) == final and collapsed == u)
        check.check(name + ": last-firing condition at every native edge",
                    all(last[i] < last[(i + 1) % len(last)]
                        for i, pi in enumerate(production) if pi >= 3))


def check_native(check, q, m, name, expected_length, full=True):
    native, by_input = native_data(q, m)
    b = tuple(qi - 1 for qi in q)
    determinant, weights = fiber_label(q, m)
    x = inverse(q, m, (1,) * len(q))
    check.check(name + ": native cube injectivity and size", len(native) == m ** len(q))
    fixed = []
    for c, (r, _) in native.items():
        partner = tuple(m - 1 - ri for ri in r)
        cp = by_input[partner][0]
        if cp == c:
            fixed.append(c)
    center = by_input[((m - 1) // 2,) * len(q)][0]
    check.check(name + ": unique native-complement fixed point", fixed == [center])
    if m == 3:
        check.check(name + ": production-three center is literal one",
                    center == (1,) * len(q))
    fibers = defaultdict(list)
    b_label = sum(wi * bi for wi, bi in zip(weights, b)) % determinant
    for c in product(*(range(qi) for qi in q)):
        label = sum(wi * ci for wi, ci in zip(weights, c)) % determinant
        if full or label == b_label:
            fibers[label].append(c)
    if full:
        stable, tau, rec = periodic_states(q, m)
        check.check(name + ": native image equals actual nonperiodic states",
                    set(native) == stable - rec and len(rec) == determinant)
        check.check(name + ": exact fixed-point count",
                    sum(tau[c] == c for c in stable)
                    == (determinant if all(xi.denominator == 1 for xi in x) else 0))
    ordered_fibers = {}
    for label, states in fibers.items():
        ordered = sorted(states, key=lambda c: sum(inverse(q, m, c)), reverse=True)
        ordered_fibers[label] = ordered
        ok = ordered[0] not in native and all(c in native for c in ordered[1:])
        for c, cp in zip(ordered, ordered[1:]):
            difference = inverse(q, m, tuple(ci - cpi for ci, cpi in zip(c, cp)))
            nxt = successor(c, q, m, native, by_input)
            ok = ok and nxt is not None and nxt[0] == cp and nxt[1] == difference
            ok = ok and all(wi.denominator == 1 and wi >= 1 for wi in difference)
            ok = ok and gcd(*(int(wi) for wi in difference)) == 1
        ok = ok and successor(ordered[-1], q, m, native, by_input) is None
        check.check(name + f": complete ordered fiber {label}", ok)
    path = ordered_fibers[b_label]
    check.check(name + ": retained b-fiber length", len(path) == expected_length)
    if m == 3 and all(xi.denominator == 1 for xi in x):
        middle = len(path) // 2
        check.check(name + ": central unit pair and zero endpoint",
                    path[middle - 1] == tuple(bi - 1 for bi in b)
                    and path[middle] == (1,) * len(q) and path[-1] == (0,) * len(q))
        # Actually execute successive quotas from the original unit source.
        counts, chips = [0] * len(q), list(q)
        for c in path[1:middle]:
            z = inverse(q, m, tuple(bi - ci for bi, ci in zip(b, c)))
            cap = tuple(int(zi) for zi in z)
            while tuple(counts) != cap:
                enabled = [i for i in range(len(q))
                           if counts[i] < cap[i] and chips[i] >= q[i]]
                if not enabled:
                    raise RuntimeError("canonical first-half quota is not legal")
                i = enabled[0]
                chips[i] -= q[i]
                chips[(i + 1) % len(q)] += m
                counts[i] += 1
            check.check(name + ": actual canonical unit-prefix endpoint",
                        tuple(chips) == tuple(ci + 1 for ci in c))
        check.check(name + ": first-half total is the one unit avalanche",
                    tuple(counts) == x)
    return native, by_input, path


def check_conjugacy(check, fixture, native, by_input, path):
    q, m = thresholds(fixture["a"]), fixture["m"]
    lengths, offsets, p = binary_layout(q, m)
    bin_native, bins_by_input = {}, {}
    ok = True
    for r in by_input:
        initial = [0] * len(p)
        for start, ri in zip(offsets, r):
            initial[start] = ri
        bits, counts, _ = binary_stabilize(initial, p)
        ok = ok and decode(bits, lengths, offsets) == by_input[r][0]
        ok = ok and tuple(counts[start + length - 1]
                         for start, length in zip(offsets, lengths)) == by_input[r][1]
        bin_native[bits] = tuple(initial)
        bins_by_input[tuple(initial)] = bits
    for bits, initial in bin_native.items():
        partner = tuple(p[i - 1] - 1 - ri for i, ri in enumerate(initial))
        other = bins_by_input[partner]
        r = native[decode(bits, lengths, offsets)][0]
        ok = ok and decode(other, lengths, offsets) == by_input[tuple(m - 1 - ri for ri in r)][0]
        ok = ok and decode(tuple(1 - bi for bi in bits), lengths, offsets) == tuple(
            qi - 1 - ci for qi, ci in zip(q, decode(bits, lengths, offsets)))
    binary_path = [(1,) * len(p)]
    for _ in range(prod(q)):
        comp = tuple(1 - bi for bi in binary_path[-1])
        if comp not in bin_native:
            break
        initial = bin_native[comp]
        partner = tuple(p[i - 1] - 1 - ri for i, ri in enumerate(initial))
        binary_path.append(bins_by_input[partner])
    else:
        raise RuntimeError("binary complement path did not terminate")
    check.check(fixture["name"] + ": every native G pair and F commute with decoding", ok)
    check.check(fixture["name"] + ": full H-chain conjugacy",
                [decode(bits, lengths, offsets) for bits in binary_path] == path)


def check_transfers(check):
    q, m, w = (4, 2, 4), 3, (6, 10, 8)
    check.check("odd-residual parity witness",
                stabilize(q, q, m) == ((3, 1, 1), (7, 11, 9))
                and stabilize((3, 3, 3), q, m)[1] == w)
    meet = (3, 2, 3)
    check.check("two legal sources do not give their minimum source",
                w in reachable(q, q, m, w)
                and w in reachable((3, 3, 3), q, m, w)
                and w not in reachable(meet, q, m, w)
                and stabilize(meet, q, m) == ((3, 1, 2), (3, 5, 4)))
    central = (4, 6, 5)
    check.check("central meet dependency circuit",
                all(-(-(q[i] * central[i] - meet[i]) // 3) == central[i - 1]
                    for i in range(3)))
    q, w = (8, 2, 2), (18, 30, 48)
    source, warm, meet = (12, 6, 6), (7, 7, 7), (7, 6, 6)
    check.check("cleared-return meet failure retains all five inputs",
                stabilize(source, q, 3) == ((7, 1, 1), (19, 31, 49))
                and w in reachable(source, q, 3, w)
                and w in reachable(warm, q, 3, w)
                and w not in reachable(meet, q, 3, w)
                and stabilize(meet, q, 3) == ((7, 1, 1), (15, 25, 40)))
    for q in ((8, 2, 2), (4, 2, 4)):
        d = lcm(*(xi.denominator for xi in inverse(q, 3, (1,) * len(q))))
        candidates = [tuple(qi - 2 + (i == j) for i, qi in enumerate(q))
                      for j, qj in enumerate(q) if qj >= 4]
        check.check(f"{q}: high single-boundary recurrence supplier is false",
                    all(stabilize(tuple(ci + d for ci in c), q, 3)[0] != c
                        for c in candidates))
    for a, c, expected in (
        ((1, 3), (5, 0), (0, 1)),
        ((1, 1, 1, 1, 4), (10, 1, 1, 1, 0), (15, 0, 1, 0, 1)),
    ):
        q = thresholds(a)
        native, by_input = native_data(q, 3)
        check.check(f"{a}: retained monotonicity counterexample",
                    successor(c, q, 3, native, by_input)[0] == expected)


def check_counting(check):
    for a, m, expected_period in (((1, 3), 3, 56), ((1, 4), 5, 16)):
        q = thresholds(a)
        x = inverse(q, m, (1, 1))
        d = lcm(*(xi.denominator for xi in x))
        counts, corrections = [], []
        for k in range(601):
            source = tuple(qi + k - 1 for qi in q)
            u = stabilize(source, q, m)[1]
            count = count_two(q, m, k, u)
            upper = [int(1 + (k + m - 1) * xi) for xi in x]
            counts.append(count)
            corrections.append(count_two(q, m, k, upper) - count)
            if k <= 5:
                check.check(f"{a}, {k}: floor sum agrees with independent BFS",
                            count == len(reachable(source, q, m, u)))
        check.check(f"{a}: finite quadratic period observation through 600",
                    finite_period(counts, 100) == expected_period)
        check.check(f"{a}: omitted correction has return period",
                    all(corrections[i] == corrections[i + d]
                        for i in range(len(corrections) - d)))
        third = counts
        for _ in range(3):
            third = [third[i + d] - third[i] for i in range(len(third) - d)]
        check.check(f"{a}: return period does not kill third differences", any(third))
        if m == 5:
            check.check("retained first six period-one counts", counts[1:7] == [6, 11, 17, 23, 30, 37])


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads((Path(__file__).parent / "assets" / "fixtures.json").read_text())
    check = Checker()
    for negative in data["negative"]:
        q = thresholds(negative["a"])
        check.check("negative control fails positive conductor",
                    prod(q) < 3 ** len(q)
                    and apply_l(q, 3, negative["orbit"]) == (-1,) * len(q))
    for fixture in data["positive"]:
        q, m = thresholds(fixture["a"]), fixture["m"]
        x = inverse(q, m, (1,) * len(q))
        d = lcm(*(xi.denominator for xi in x))
        check.check(fixture["name"] + ": exact affine denominator",
                    apply_l(q, m, x) == (1,) * len(q) and d == fixture["d"])
        for k in range(1, 3 * d + 1):
            final, u = stabilize(tuple(qi + k - 1 for qi in q), q, m)
            returned = final == tuple(qi - 1 for qi in q)
            check.check(fixture["name"] + f", {k}: literal return iff denominator divides input",
                        returned == (k % d == 0)
                        and (not returned or u == tuple(k * xi for xi in x)))
        expected = fixture if "prefixes" in fixture else None
        final, u = check_execution(check, fixture, 1, expected)
        check.check(fixture["name"] + ": retained unit state",
                    u == tuple(fixture["unit_odometer"])
                    and tuple(qi - 1 - fi for qi, fi in zip(q, final))
                    == tuple(fixture["unit_residual"]))
        for item in data["cleared"]:
            if item["name"] == fixture["name"]:
                check_execution(check, fixture, item["k"], item)
        for k in sorted({1, d}):
            check_binary(check, fixture, k)
        native, by_input, path = check_native(check, q, m, fixture["name"], fixture["fiber"])
        check_conjugacy(check, fixture, native, by_input, path)
    control = data["nondyadic"]
    q, x = tuple(control["q"]), tuple(control["x"])
    check.check("nondyadic control: positive conductor and exact unit return",
                prod(q) - 3 ** len(q) == control["determinant"]
                and apply_l(q, 3, x) == (1,) * len(q)
                and stabilize(q, q, 3) == (tuple(qi - 1 for qi in q), x))
    _, _, path = check_native(check, q, 3, "nondyadic", control["fiber"], full=False)
    first = inverse(q, 3, tuple(ci - cpi for ci, cpi in zip(path[0], path[1])))
    check.check("nondyadic control: thirteen legal chunks and retained first chunk",
                len(path) // 2 - 1 == control["first_half_chunks"]
                and first == tuple((xi + 1) // 2 for xi in x))
    check.check("nondyadic control: same exact color phase credit",
                colored(q, 3, 1, False)[1] == x
                and colored(q, 3, 1, True)[1] == tuple(2 * xi for xi in x))
    check_transfers(check)
    check_counting(check)
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
