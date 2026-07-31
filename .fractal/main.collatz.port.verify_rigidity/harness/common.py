"""Exact coordinate primitives used by the independent rigidity audit."""

from __future__ import annotations

from dataclasses import dataclass


def ceil_div(a: int, b: int) -> int:
    return -(-a // b)


@dataclass(frozen=True)
class Rung:
    a: int
    k: int

    @property
    def m(self) -> int:
        return 1 << self.a

    @property
    def d(self) -> int:
        return abs(self.m - 3**self.k)

    @property
    def admissible(self) -> bool:
        return 1 < self.d < self.m and self.d % 2 == 1

    @property
    def q(self) -> int:
        return self.m // self.d

    @property
    def s(self) -> int:
        return self.m % self.d

    def read(self, nu: int) -> tuple[int, int, int, int]:
        """Return (X-hat, residue, lift index, exact lift count)."""
        xhat = self.d * (nu % self.m) % self.m
        residue, index = divmod(xhat, self.d)[1], xhat // self.d
        lifts = self.q + int(residue < self.s)
        return xhat, residue, index, lifts

    def interval_for_residue(
        self, residue: int, *, mutate_upper: bool = False
    ) -> tuple[int, int]:
        """Solve a residue fiber without scanning seeds.

        For R in [0,m), put h=floor(DR/m).  Then
        (DR mod m) mod D == -mh mod D.  Since m is a unit modulo D,
        a requested residue determines h uniquely.  The inequalities
        hm <= DR < (h+1)m give the returned integer interval.
        """
        if not (0 <= residue < self.d):
            raise ValueError("residue outside [0,D)")
        h = (-residue * pow(self.m, -1, self.d)) % self.d
        lo = ceil_div(h * self.m, self.d)
        hi = ceil_div((h + 1) * self.m, self.d) - 1
        if mutate_upper:
            hi += 1
        return lo, hi


def translation_bounds(ladder: list[Rung], nu: int) -> tuple[int, int]:
    lo: int | None = None
    hi: int | None = None
    for rung in ladder:
        _, _, index, lifts = rung.read(nu)
        lo = -index if lo is None else max(lo, -index)
        hi = lifts - 1 - index if hi is None else min(
            hi, lifts - 1 - index
        )
    if lo is None or hi is None:
        raise ValueError("empty ladder")
    return lo, hi


def same_reading(ladder: list[Rung], x: int, y: int) -> bool:
    return all(r.read(x)[1] == r.read(y)[1] for r in ladder)

