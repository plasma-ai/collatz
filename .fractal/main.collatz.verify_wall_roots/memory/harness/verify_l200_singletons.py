#!/usr/bin/env python3
"""Exact singleton-class attack on frozen L200's vacuity consequences."""

from __future__ import annotations


FORMS = ((1, 0), (1, 1), (1, -1), (1, 3), (3, 1))


def t_map(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


def word_and_endpoint(x: int, k: int) -> tuple[tuple[int, ...], int]:
    word: list[int] = []
    for _ in range(k):
        word.append(x % 2)
        x = t_map(x)
    return tuple(word), x


def nu2(n: int) -> int:
    if n == 0:
        raise ValueError("nu2(0)")
    n = abs(n)
    out = 0
    while n % 2 == 0:
        n //= 2
        out += 1
    return out


def response(x0: int, xk: int) -> tuple[int, ...]:
    return tuple(
        nu2(c * xk + a) - nu2(c * x0 + a) for c, a in FORMS
    )


def main() -> int:
    checked = 0
    for t in range(5, 202, 2):
        x0 = 1 << t
        k = 2 * t
        modulus = 1 << k
        expected_word = (0,) * t + tuple(
            1 if j % 2 == 0 else 0 for j in range(t)
        )
        word, xk = word_and_endpoint(x0, k)
        if word != expected_word or xk != 2:
            raise AssertionError(("symbolic word", t, word, xk))
        if sum(word) != (t + 1) // 2:
            raise AssertionError(("odd count", t, sum(word)))
        if response(x0, xk) != (1 - t, 0, 0, 0, 0):
            raise AssertionError(("response", t, response(x0, xk)))
        for m in (0, 2, 4):
            mod = 1 << m
            expected_h = (0, 0) if m == 0 else (0, 2)
            if (x0 % mod, xk % mod) != expected_h:
                raise AssertionError(("residues", t, m))

        # C_t has exactly x0 in [2^t,2^(t+1)); the adjacent lifts are outside.
        if not (x0 - modulus < (1 << t) <= x0 < (1 << (t + 1)) <= x0 + modulus):
            raise AssertionError(("singleton scale intersection", t))

        # Directly sample distinct lifts: all share the full scheduled word.
        for lift in (1, 2, 7):
            lifted_word, _ = word_and_endpoint(x0 + lift * modulus, k)
            if lifted_word != word:
                raise AssertionError(("class failed to pin word", t, lift))
        checked += 1

    print("L200 SINGLETON-CLASS COUNTEREXAMPLE FAMILY CONFIRMED")
    print(f"  odd_t_cases={checked}; range=5..201; exact integers only")
    print(
        "  C_t: x == 2^t (mod 2^(2t)) has exactly one member 2^t in "
        "[2^t,2^(t+1)) and pins its full k=2t scheduled word."
    )
    print(
        "  word=0^t followed by t alternating letters starting at 1; "
        "endpoint=2; o=(t+1)/2; D=(1-t,0,0,0,0)."
    )
    print(
        "  WOULD_FAIL_IF: any odd t violates the word, endpoint, response, "
        "singleton scale intersection, or three independently sampled lifts."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
