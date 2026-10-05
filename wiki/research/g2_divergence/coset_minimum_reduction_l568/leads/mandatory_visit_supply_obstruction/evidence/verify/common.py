"""Exact primitives for the independent supply-docket verifier.

No carry recurrence is used here.  Every carry at endpoint ``h`` is evaluated
from the closed residue formula ``B_h = b * 2**(-h) (mod D)``.  Sheet
membership is decided prime-power by prime-power with SymPy's discrete-log
primitive and a separate generalized-CRT compatibility test.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from functools import lru_cache
from math import gcd, prod
from typing import Iterable

from sympy import factorint, isprime
from sympy.ntheory import n_order
from sympy.ntheory.residue_ntheory import discrete_log

V = 6
MASK = (1 << (V + 1)) - 1
QLO, QHI = 1 << 11, 1 << 12
BASE_RUNGS = ((19, 12), (13, 8), (12, 7))
EXTENSION_RUNGS = ((27, 17), (46, 29), (65, 41))
ALL_RUNGS = BASE_RUNGS + EXTENSION_RUNGS
KEYHOLE = frozenset({"plus", "twin", "merged"})


def conductor(A: int, K: int) -> int:
    """The exact odd conductor at a rung."""
    return abs((1 << A) - 3**K)


def crt_compatible(congruences: Iterable[tuple[int, int]]) -> bool:
    """Whether ``x = r_i (mod m_i)`` has a simultaneous solution.

    The generalized CRT criterion is pairwise compatibility modulo every
    ``gcd(m_i,m_j)``.  It is used only as a yes/no test, so no CRT library or
    subgroup table enters the sheet decision.
    """
    rows = list(congruences)
    return all((r - s) % gcd(m, n) == 0
               for i, (r, m) in enumerate(rows)
               for s, n in rows[:i])


@dataclass
class SheetContext:
    """Certified factorization and CRT-side membership in ``<2> mod D``."""

    A: int
    K: int
    D: int = field(init=False)
    prime_powers: tuple[tuple[int, int], ...] = field(init=False)
    factors: dict[int, int] = field(init=False)
    inv_powers: tuple[int, ...] = field(init=False)
    _h_cache: dict[int, bool] = field(default_factory=dict, init=False)
    _class_cache: dict[int, str] = field(default_factory=dict, init=False)

    def __post_init__(self) -> None:
        self.D = conductor(self.A, self.K)
        raw = {int(p): int(e) for p, e in factorint(self.D).items()}
        assert prod(p**e for p, e in raw.items()) == self.D
        assert all(isprime(p) for p in raw)
        self.factors = raw
        self.prime_powers = tuple(
            (p**e, int(n_order(2, p**e))) for p, e in sorted(raw.items())
        )
        assert all(pow(2, order, modulus) == 1
                   for modulus, order in self.prime_powers)
        inv2 = pow(2, -1, self.D)
        self.inv_powers = tuple(pow(inv2, h, self.D)
                                for h in range(self.A + 1))

    def in_H(self, value: int) -> bool:
        x = value % self.D
        if x in self._h_cache:
            return self._h_cache[x]
        if x == 0 or gcd(x, self.D) != 1:
            self._h_cache[x] = False
            return False
        congruences: list[tuple[int, int]] = []
        for modulus, order in self.prime_powers:
            y = x % modulus
            # Odd prime-power unit groups are cyclic.  Thus the unique subgroup
            # of order ``order`` is exactly the roots of z**order = 1.
            if pow(y, order, modulus) != 1:
                self._h_cache[x] = False
                return False
            exponent = (0 if order == 1
                        else int(discrete_log(modulus, y, 2)) % order)
            assert pow(2, exponent, modulus) == y
            congruences.append((exponent, order))
        answer = crt_compatible(congruences)
        self._h_cache[x] = answer
        return answer

    def classify(self, base: int) -> str:
        b = base % self.D
        if b in self._class_cache:
            return self._class_cache[b]
        if b == 0 or gcd(b, self.D) != 1:
            answer = "nonunit"
        else:
            plus, twin = self.in_H(b), self.in_H(-b)
            if plus and twin:
                answer = "merged"
            elif plus:
                answer = "plus"
            elif twin:
                answer = "twin"
            else:
                answer = "other"
        self._class_cache[b] = answer
        return answer

    def factor_certificate(self) -> dict[str, object]:
        return {
            "D": self.D,
            "factorization": dict(self.factors),
            "prime_power_orders": list(self.prime_powers),
            "multiply_back": prod(p**e for p, e in self.factors.items()),
        }


def state_record(m: int, ctx: SheetContext) -> dict[str, object]:
    """Closed-form dips, reads, and sheet for one height-window state."""
    A, D = ctx.A, ctx.D
    if not ((1 << A) <= m < (1 << (A + 1))):
        raise ValueError(f"{m} is outside the height-{A} window")
    R = m - (1 << A)
    X = (D * R) % (1 << A)
    base = (-X) % D
    dips: list[int] = []
    reads: list[int] = []
    for h, inv in enumerate(ctx.inv_powers):
        B = (base * inv) % D
        assert (B * (1 << h) + X) % D == 0
        if h >= V and B & 1 and (B << V) < D:
            dips.append(h)
            if ((m >> (h - V)) & MASK) == (1 << V):
                reads.append(h)
    return {
        "m": m,
        "R": R,
        "X": X,
        "base": base,
        "sheet": ctx.classify(base),
        "dips": tuple(dips),
        "reads": tuple(reads),
    }


def q_state(q: int, ctx: SheetContext) -> dict[str, object]:
    return state_record(q << (ctx.A - 11), ctx)


def direct_tape_endpoints(m: int, A: int) -> tuple[int, ...]:
    return tuple(h for h in range(V, A + 1)
                 if ((m >> (h - V)) & MASK) == (1 << V))


def predicted_tape_endpoints(q: int, A: int) -> tuple[int, ...]:
    positions = [j for j in range(12) if (q >> j) & 1]
    eligible: list[int] = []
    for i, j in enumerate(positions):
        if i == 0 or j - positions[i - 1] >= V + 1:
            h = A - 11 + j
            if h >= V:
                eligible.append(h)
    return tuple(eligible)


def gap_at_most_v(q: int, v: int = V) -> bool:
    positions = [j for j in range(12) if (q >> j) & 1]
    return all(b - a <= v for a, b in zip(positions, positions[1:]))


def local_classes(m: int, A: int) -> tuple[str, ...]:
    labels = ["all"]
    if m % 2 == 0:
        labels.append("down2")
    if m % (1 << 8) == 0:
        labels.append("down8")
    numerator = 2 * m - 1
    if numerator % 3 == 0:
        predecessor = numerator // 3
        if predecessor % 2 == 1 and predecessor < (1 << A):
            labels.append("up_entry")
    return tuple(labels)


def t_step(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def orbit(seed: int, cap: int = 100_000) -> tuple[int, ...]:
    values = [seed]
    while values[-1] != 1:
        if len(values) > cap:
            raise RuntimeError(f"orbit cap exhausted for seed {seed}")
        values.append(t_step(values[-1]))
    return tuple(values)


@lru_cache(maxsize=None)
def contexts() -> dict[tuple[int, int], SheetContext]:
    return {r: SheetContext(*r) for r in ALL_RUNGS}
