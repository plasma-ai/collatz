"""Complete cheap whole-cylinder inverse bank of a finite paired B tail.

Any dyadic inverse source has at most the target's input odd count A.
A final relative price <=1 forces at most its input zero count Z.
Those derived bounds make the search finite, with no inverse clock cutoff.
Intermediate prices may exceed one. This is a finite-prefix test only.
"""

import argparse
from fractions import Fraction
import json
from pathlib import Path


def output_path(name):
    path = Path(__file__).resolve().parents[1] / "output"
    path.mkdir(exist_ok=True)
    return path / name

import time

INPUT = ("1101110", "1110110")
BWORDS = (("0111110", "0111011"), ("1110110", "1110011"))


def carry(word):
    c = 0
    for j, bit in enumerate(word):
        if bit == "1":
            c = 3 * c + 2**j
    return c


def minimum(code, K):
    e = [int(x) for x in code[:K + 1]]
    if not (len(e) == K + 1):
        raise RuntimeError('Failed obligation: len(e) == K + 1')
    outword = "".join(BWORDS[e[j]][e[j + 1]] for j in range(K))
    O, Z, t = 5 * K, 2 * K, 7 * K
    powers3 = [3**r for r in range(O + 1)]
    b0 = -([75, 55][e[0]]) * powers3[O] + 32 * carry(outword)
    D0 = 2**(5 + t)
    best = Fraction(1)
    answer = None
    seen = set()
    calls = 0

    def visit(L, A, b, backwards):
        nonlocal best, answer, calls
        calls += 1
        G = L - A
        key = (L, A, b)
        if key in seen:
            return
        seen.add(key)
        # Even using every remaining odd step cannot beat this bound.
        lower = Fraction(1, 2**(Z - G))
        if lower > best:
            return
        D = D0 >> L
        price = Fraction(powers3[O - A], 2**(t - L))
        if price < best or answer is None and price == best:
            best = price
            answer = dict(L=L, A=A, b=b, D=D, inverse=backwards,
                          source_a=17 * powers3[O - A])
        # Exact whole-cylinder ternary condition, with no odd source guard.
        if A < O and (b - D // 2) % 3 == 0:
            visit(L + 1, A + 1, (b - D // 2) // 3, backwards + "1")
        if G < Z:
            visit(L + 1, A, b, backwards + "0")

    visit(0, 0, b0, "")
    if not (answer is not None):
        raise RuntimeError('Failed obligation: answer is not None')
    # Reconstruct a positive ordinary input with the complete needed prefix.
    word = "".join(INPUT[x] for x in e)
    modulus = 2**len(word)
    n = (-carry(word) * pow(3**(5 * len(e)), -1, modulus)) % modulus
    while answer["source_a"] * n + answer["b"] <= 0:
        n += modulus
    numerator = answer["source_a"] * n + answer["b"]
    if not (numerator % answer["D"] == 0):
        raise RuntimeError("Failed obligation: numerator % answer['D'] == 0")
    m = numerator // answer["D"]
    y = m
    for bit in answer["inverse"][::-1]:
        if not (y % 2 == int(bit)):
            raise RuntimeError('Failed obligation: y % 2 == int(bit)')
        y = (3 * y + 1) // 2 if y % 2 else y // 2
    target = (17 * powers3[O] * n + b0) // D0
    if not (y == target):
        raise RuntimeError('Failed obligation: y == target')
    return dict(blocks=K, relative_B_price=str(best), original_slope=str(best * Fraction(17, 32)),
                inverse_length=answer["L"], inverse_odds=answer["A"],
                source_a=answer["source_a"], source_b=answer["b"],
                source_denominator=answer["D"], forward_word=answer["inverse"][::-1],
                explored_states=len(seen), recursive_calls=calls,
                literal_fixture=dict(n=n, m=m, target=target))


def sequences(length):
    fib = "0"
    while len(fib) < length:
        fib = "".join("01" if e == "0" else "0" for e in fib)
    return dict(constant0="0" * length, constant1="1" * length,
                alternating=("01" * length)[:length],
                thue_morse="".join(str(i.bit_count() % 2) for i in range(length)),
                fibonacci=fib[:length])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-blocks", type=int, default=8)
    args = parser.parse_args()
    results = []
    for name, code in sequences(args.max_blocks + 1).items():
        start = time.monotonic()
        rows = [minimum(code, K) for K in range(1, args.max_blocks + 1)]
        if not (all(Fraction(y["relative_B_price"]) <= Fraction(x["relative_B_price"])
                   for x, y in zip(rows, rows[1:]))):
            raise RuntimeError("Failed obligation: all((Fraction(y['relative_B_price']) <= Fraction(x['relative_B_price']) for x, y in zip(rows, rows[1:])))")
        result = dict(code=name, prefix=code, rows=rows,
                      seconds=round(time.monotonic() - start, 3))
        results.append(result)
        print(json.dumps(dict(code=name, prices=[r["relative_B_price"] for r in rows],
                              states=[r["explored_states"] for r in rows],
                              seconds=result["seconds"])), flush=True)
    output_path("inverse_price.json").write_text(
        json.dumps(results, indent=2) + "\n")
