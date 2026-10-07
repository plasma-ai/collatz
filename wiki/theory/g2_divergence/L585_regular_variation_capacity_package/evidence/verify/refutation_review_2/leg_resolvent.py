#!/usr/bin/env python3
"""Reviewer leg for L585 clause 2c (the resolvent corollary).

Independent of the author's evidence/util/resolvent_assertion.py, which
pushes mass forward along the shortcut map.  This leg evaluates P by the
statement's own preimage formula,
  (P nu)(x) = nu(2x) + [x == 2 mod 3] nu((2x-1)/3),
scanning every x in a window that contains the image support, and checks
against it, in exact Fraction arithmetic:

  I  the preimage formula: the only T-preimages of x are 2x and, when
     x == 2 (mod 3), the odd integer (2x-1)/3 (exhaustive over n <= 3*10^5).
  J  mass conservation ||P nu|| = ||nu|| for each iterate.
  K  the truncated resolvent identity P w_K = lambda (w_K - mu)
     + lambda^-K P^(K+1) mu pointwise, with w_K = sum_{k<=K} lambda^-k P^k mu,
     and ||w_K|| = ||mu|| (1 - lambda^-(K+1)) lambda/(lambda - 1).
  L  a negative control: a seed mutated to break mass conservation (an
     extra preimage credited at x = 2) makes check K fail.

Rerun from the repository root:
  .venv/bin/python <this folder>/leg_resolvent.py
Prints LEG RESOLVENT PASSED and exits 0, or raises.
"""

from __future__ import annotations

from fractions import Fraction


def fail_unless(condition: bool, label: str) -> None:
    if not condition:
        raise RuntimeError(label)


def shortcut(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def pull(nu: dict, extra_at_two: bool = False) -> dict:
    """P nu by the preimage formula, over x in 1..(3*max(supp)+1)//2."""
    top = (3 * max(nu) + 1) // 2
    out = {}
    for x in range(1, top + 1):
        v = nu.get(2 * x, Fraction(0))
        if x % 3 == 2:
            v += nu.get((2 * x - 1) // 3, Fraction(0))
            if extra_at_two and x == 2:
                v += nu.get(1, Fraction(0))
        if v:
            out[x] = v
    return out


def total(nu: dict) -> Fraction:
    return sum(nu.values(), Fraction(0))


def check_preimages() -> None:
    # Fails if some x has a preimage other than 2x and the gated odd one.
    bound = 300_000
    pre: dict = {}
    for n in range(1, bound + 1):
        pre.setdefault(shortcut(n), []).append(n)
    for x in range(1, bound // 2):
        expect = [2 * x] + ([(2 * x - 1) // 3] if x % 3 == 2 else [])
        fail_unless(sorted(pre.get(x, [])) == sorted(expect), f"I: x = {x}")
        if x % 3 == 2:
            fail_unless(((2 * x - 1) // 3) % 2 == 1, "I: gated preimage odd")
    print(f"I  preimages of x < {bound // 2}: exactly 2x and, at x == 2 mod 3, "
          f"the odd (2x-1)/3")


def resolvent(lam: Fraction, terms: int, extra_at_two: bool = False) -> bool:
    mu = {n: Fraction(1, 3 ** n) for n in range(1, 10)}
    iterates = [mu]
    for _ in range(terms + 1):
        iterates.append(pull(iterates[-1], extra_at_two))
    if not extra_at_two:
        for k, nu in enumerate(iterates):
            fail_unless(total(nu) == total(mu), f"J: mass at iterate {k}")
    w = {}
    for k in range(terms + 1):
        for x, v in iterates[k].items():
            w[x] = w.get(x, Fraction(0)) + v * lam ** (-k)
    pw = pull(w, extra_at_two)
    tail = iterates[terms + 1]
    keys = set(pw) | set(w) | set(tail)
    ok = all(
        pw.get(x, Fraction(0))
        == lam * (w.get(x, Fraction(0)) - mu.get(x, Fraction(0)))
        + lam ** (-terms) * tail.get(x, Fraction(0))
        for x in keys
    )
    norm = total(mu) * (1 - lam ** (-(terms + 1))) * lam / (lam - 1)
    return ok and total(w) == norm


def main() -> int:
    check_preimages()
    for lam in (Fraction(11, 10), Fraction(3, 2), Fraction(19, 10)):
        fail_unless(resolvent(lam, 18), f"K: identity at lambda = {lam}")
    print("J  mass conserved on every iterate; K  truncated identity and norm "
          "exact at lambda in {11/10, 3/2, 19/10}, 18 terms")
    fail_unless(not resolvent(Fraction(3, 2), 18, extra_at_two=True),
                "L: mutated preimage formula must break the norm")
    print("L  mutation (extra preimage credited at x = 2) is rejected")
    print("LEG RESOLVENT PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
