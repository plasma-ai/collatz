"""Exact finite examination of the three frozen L765 inputs.

Python standard library only; no repository modules or author code are imported.
Default: 16384 parity bits, 80 recurrence values, first 20 blocks checked
against a 22-block finite future. --quick uses 2048 bits. Runtime is normally
seconds, not an infinite proof. No files are written.

The seed route composes inverse shortcut branches backward. Carrier exponents
come from binary powering in Z[X]/(X^5-X-1); finite future maxima use a segment
tree. These differ from the author's forward carry, monomial iteration and
suffix scan. --fault selects a deliberate bad input/calculation and must exit
nonzero; every obligation remains active under python -O.
"""

import sys
from pathlib import Path

# An editable installation can insert the checkout even with python -I.
_cwd = Path.cwd().resolve()
sys.path[:] = [p for p in sys.path if p and Path(p).resolve() != _cwd]

import argparse
from bisect import bisect_right
import json
from time import perf_counter


class VerificationFailure(Exception):
    pass


CHECKS = 0
FAULTS = (
    "none", "determinant", "polynomial", "primitive", "matrix", "rows", "cone",
    "sign", "normalization", "carrier_shift", "tail", "clearance",
)


def require(label, condition):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise VerificationFailure(label)


def ring_product(a, b):
    """Polynomial multiplication followed by X^5=X+1, over the integers."""
    raw = [0] * 9
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            raw[i + j] += x * y
    for degree in range(8, 4, -1):
        coefficient = raw[degree]
        raw[degree - 5] += coefficient
        raw[degree - 4] += coefficient
    return tuple(raw[:5])


def x_power(exponent):
    result, base = (1, 0, 0, 0, 0), (0, 1, 0, 0, 0)
    while exponent:
        if exponent & 1:
            result = ring_product(result, base)
        base = ring_product(base, base)
        exponent //= 2
    return result


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def apply(matrix, column):
    return tuple(dot(row, column) for row in matrix)


def bareiss_determinant(matrix):
    a = [list(row) for row in matrix]
    sign, denominator = 1, 1
    for k in range(len(a) - 1):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        value = a[k][k]
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                numerator = a[i][j] * value - a[i][k] * a[k][j]
                if numerator % denominator:
                    raise VerificationFailure("nonexact Bareiss division")
                a[i][j] = numerator // denominator
        for i in range(k + 1, len(a)):
            a[i][k] = 0
        denominator = value
    return sign * a[-1][-1]


def positive_power_by_paths(matrix, length):
    adjacency = [{j for j, value in enumerate(row) if value > 0} for row in matrix]
    for start in range(5):
        reachable = {start}
        for _ in range(length):
            reachable = {end for vertex in reachable for end in adjacency[vertex]}
        if reachable != set(range(5)):
            return False
    return True


def trim(poly):
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def remainder_mod3(a, b):
    a = trim([x % 3 for x in a])
    b = trim([x % 3 for x in b])
    if not b:
        raise VerificationFailure("zero polynomial divisor")
    while len(a) >= len(b):
        coefficient = a[-1] * pow(b[-1], -1, 3) % 3
        shift = len(a) - len(b)
        for j, value in enumerate(b):
            a[shift + j] = (a[shift + j] - coefficient * value) % 3
        trim(a)
    return a


def gcd_mod3(a, b):
    while b:
        a, b = b, remainder_mod3(a, b)
    inverse = pow(a[-1], -1, 3)
    return [x * inverse % 3 for x in a]


def six_streams(w, n):
    d = [w[j + 1] - w[j] for j in range(79)]
    gaps = [n[j + 1] - n[j] - d[j] for j in range(79)]
    q = [3 * d[j + 1] - 2 * gaps[j] for j in range(78)]
    drops = [5 * d[j] - q[j] for j in range(78)]
    dq = [q[j + 1] - q[j] for j in range(77)]
    dh = [3 * d[j] - 2 * (n[j + 1] - n[j]) for j in range(79)]
    return [d, gaps, drops, q, dq, dh]


def positional_word(w, n, length):
    starts = [x - n[0] for x in n]
    ends = [starts[j] + w[j + 1] - w[j] for j in range(len(w) - 1)]
    require("recurrence window covers requested word", 0 < length <= starts[-1])
    return [
        int(t < ends[bisect_right(starts, t) - 1])
        for t in range(length)
    ]


def backward_seed(word, terminal=0, odd_offset=-1):
    modulus = 1 << len(word)
    inverse_three = pow(3, -1, modulus)
    state = terminal
    for bit in reversed(word):
        state = ((2 * state + odd_offset) * inverse_three if bit else 2 * state) % modulus
    return state


def realize(seed, word):
    state = seed
    for bit in word:
        if state % 2 != bit:
            return False
        state = (3 * state + 1) // 2 if bit else state // 2
    return True


def carrier_from_polynomial_rows(q_rows, w, n, bits, fault):
    ext_bits = bits + n[0]
    modulus = 1 << ext_bits
    inverse_three = pow(3, -1, modulus)
    numerator_x = tuple(n[1:6])
    numerator_y = tuple(n[i] + w[i + 1] - w[i] for i in range(5))
    denominator = tuple(w[1:6])
    exponent_rows = [
        (dot(q, numerator_x), dot(q, numerator_y), dot(q, denominator))
        for q in q_rows
    ]
    cutoff = next(
        (j for j, (nx, ny, _) in enumerate(exponent_rows) if min(nx, ny) >= ext_bits),
        None,
    )
    require("a carrier zero tail is reached", cutoff is not None)
    if fault == "tail":
        cutoff -= 1
    require(
        "every omitted carrier term in the finite window has zero residue",
        all(min(nx, ny) >= ext_bits for nx, ny, _ in exponent_rows[cutoff:]),
    )
    # Infinite tail validity is the strict numerator-growth proof in the report.
    total_x = total_y = 0
    first = 1 if fault == "carrier_shift" else 0
    for nx, ny, denominator_power in exponent_rows[first:cutoff]:
        unit = pow(inverse_three, denominator_power, modulus)
        total_x = (total_x + (0 if nx >= ext_bits else (1 << nx) * unit)) % modulus
        total_y = (total_y + (0 if ny >= ext_bits else (1 << ny) * unit)) % modulus
    if fault == "normalization":
        signed_sum = (1 + total_x - total_y) % (1 << bits)
    else:
        scaled = (pow(3, w[0], modulus) * (total_x - total_y)) % modulus
        require("division by the exact normalization denominator", scaled % (1 << n[0]) == 0)
        signed_sum = (1 + scaled // (1 << n[0])) % (1 << bits)
    return (-signed_sum) % (1 << bits), cutoff


class RangeMaximum:
    """Finite interval maxima by a binary tree, not a suffix scan."""

    def __init__(self, values):
        self.size = 1 << (len(values) - 1).bit_length()
        self.floor = min(values) - 1
        self.tree = [self.floor] * (2 * self.size)
        self.tree[self.size:self.size + len(values)] = values
        for index in range(self.size - 1, 0, -1):
            self.tree[index] = max(self.tree[2 * index], self.tree[2 * index + 1])

    def query(self, left, right):
        left, right = left + self.size, right + self.size
        result = self.floor
        while left < right:
            if left & 1:
                result = max(result, self.tree[left])
                left += 1
            if right & 1:
                right -= 1
                result = max(result, self.tree[right])
            left //= 2
            right //= 2
        return result


def clearance_check(w, n, q, fault):
    horizon = n[22] - n[0]
    word = positional_word(w, n, horizon)
    depth = [0] * horizon
    remaining = 0
    for t in range(horizon - 1, -1, -1):
        remaining = remaining + 1 if word[t] else 0
        depth[t] = remaining
    score = [3 * depth[t] - 2 * t for t in range(horizon)]
    maximum = RangeMaximum(score)
    coefficient = 4 if fault == "clearance" else 5
    checked = 0
    for block in range(20):
        start = n[block] - n[0]
        end = n[block + 1] - n[0]
        exit_time = start + w[block + 1] - w[block]
        require(
            f"block {block}: finite exit clearance",
            maximum.query(exit_time, horizon) + 2 * exit_time == q[block],
        )
        for t in range(start, end):
            actual_pd = score[t] == maximum.query(t, horizon)
            proposed_pd = depth[t] > 0 and coefficient * depth[t] >= q[block]
            if actual_pd != proposed_pd:
                raise VerificationFailure(f"finite pd-depth mismatch at block={block}, time={t}")
            checked += 1
    require("finite pd comparisons were nonempty", checked > 0)
    return horizon, checked


def check_case(case, matrix, q_rows, bits, fault):
    name = case["name"]
    iw, inn = case["W"], case["N"]
    require(
        f"{name}: positive integral initials",
        len(iw) == len(inn) == 5
        and all(type(x) is int and x > 0 for x in iw + inn),
    )
    if fault == "cone":
        inn = list(iw)
    w = [dot(q, iw) for q in q_rows]
    n = [dot(q, inn) for q in q_rows]
    streams = six_streams(w, n)
    require(f"{name}: six strictly positive initial rows", all(min(row[:5]) > 0 for row in streams))
    require(f"{name}: finite positive propagation", all(min(row) > 0 for row in streams))
    require(
        f"{name}: finite recurrence identities",
        all(
            row[j + 5] == row[j + 1] + row[j]
            for row in [w, n, *streams] for j in range(len(row) - 5)
        ),
    )
    require(
        f"{name}: matrix orientation versus polynomial evaluation",
        apply(matrix, iw) == tuple(w[1:6]) and apply(matrix, inn) == tuple(n[1:6]),
    )
    if "initial_rows" in case:
        expected = [list(row) for row in case["initial_rows"]]
        if fault == "rows":
            expected[0][0] += 1
        require(f"{name}: displayed finite certificate", [row[:5] for row in streams] == expected)
    columns = [n[1:6], [n[i] + w[i + 1] - w[i] for i in range(5)], w[1:6]]
    if "carrier_columns" in case:
        require(f"{name}: displayed carrier columns", columns == case["carrier_columns"])
    d, gaps, drops, q, _, _ = streams
    difference = [inn[i] - iw[i] for i in range(5)]
    require(
        f"{name}: two-valuation gap column",
        [a - b for a, b in zip(apply(matrix, difference), difference)] == gaps[:5],
    )
    require(
        f"{name}: finite anchor drops",
        all(
            (3 * d[j] - 2 * (n[j] - n[0]))
            - (3 * d[j + 1] - 2 * (n[j + 1] - n[0])) == drops[j]
            for j in range(30)
        ),
    )
    require(
        f"{name}: finite endpoint growth bound",
        all(3 * (w[j] - w[0]) >= 2 * (n[j] - n[0]) for j in range(40)),
    )
    word = positional_word(w, n, bits)
    seed = backward_seed(word, odd_offset=1 if fault == "sign" else -1)
    require(f"{name}: backward seed realizes literal word", realize(seed, word))
    require(f"{name}: arbitrary terminal value is forgotten", seed == backward_seed(word, terminal=1))
    carrier, cutoff = carrier_from_polynomial_rows(q_rows, w, n, bits, fault)
    require(f"{name}: backward seed equals normalized carrier", seed == carrier)
    require(f"{name}: opposite seed is rejected", not realize(-seed % (1 << bits), word))
    require(f"{name}: flipped first parity is rejected", not realize(seed ^ 1, word))
    horizon, positions = clearance_check(w, n, q, fault)
    print(json.dumps({
        "case": name, "bits": bits, "carrier_terms": cutoff,
        "recurrence_values": len(w), "finite_future_length": horizon,
        "clearance_blocks": 20, "compared_positions": positions,
    }, sort_keys=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--inputs", type=Path, default=Path(__file__).parent / "assets/inputs.json")
    parser.add_argument("--fault", choices=FAULTS, default="none")
    args = parser.parse_args()
    started = perf_counter()
    data = json.loads(args.inputs.read_text())
    matrix = [list(row) for row in data["matrix"]]
    require("matrix dimensions", len(matrix) == 5 and all(len(row) == 5 for row in matrix))
    require("nonnegative integral matrix", all(type(x) is int and x >= 0 for row in matrix for x in row))
    if args.fault == "determinant":
        matrix[4][0] = 0
    require("matrix determinant by fraction-free elimination", bareiss_determinant(matrix) == 1)
    for column in range(5):
        basis = tuple(int(i == column) for i in range(5))
        image = basis
        for _ in range(5):
            image = apply(matrix, image)
        require(
            f"M^5=M+I on basis column {column}",
            image == tuple(a + b for a, b in zip(apply(matrix, basis), basis)),
        )
    path_matrix = [row[:] for row in matrix]
    if args.fault == "primitive":
        path_matrix[4][1] = 0
    require("length-17 paths connect every pair", positive_power_by_paths(path_matrix, 17))
    polynomial = [2, 2, 0, 0, 0, 1]
    if args.fault == "polynomial":
        polynomial[1] = 0
    frobenius = [0, 2] + [0] * 7 + [1]  # X^9-X, ascending coefficients.
    require("degree-five irreducibility by Frobenius gcd", gcd_mod3(polynomial, frobenius) == [1])
    q_rows = [x_power(j) for j in range(80)]
    require("first five polynomial powers are the basis", q_rows[:5] == [
        tuple(int(i == j) for i in range(5)) for j in range(5)
    ])
    require("quotient-ring arithmetic identity", x_power(5) == (1, 1, 0, 0, 0))
    if args.fault == "matrix":
        matrix = list(map(list, zip(*matrix)))
    require("three named exact inputs", [c["name"] for c in data["cases"]] == [
        "witness", "double", "nonproportional"
    ])
    for case in data["cases"]:
        check_case(case, matrix, q_rows, 2048 if args.quick else 16384, args.fault)
    print(json.dumps({
        "result": "PASS", "checks": CHECKS, "fault": args.fault,
        "elapsed_seconds": round(perf_counter() - started, 3),
        "scope": "finite identities and prefixes only",
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (VerificationFailure, ValueError, KeyError, OSError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
