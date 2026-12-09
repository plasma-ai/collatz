"""The ladder-rigidity theorem for the keyhole reading.

Claim under test (stated and proved in the derivation page ../_index.md):

  Fix rungs (A_j,K_j) with D_j = |2^{A_j} - 3^{K_j}| odd, 1 < D_j < 2^{A_j},
  A_1 < A_2 < ... .  For a 2-adic seed nu put R_j = nu mod 2^{A_j},
  Xhat_j = [D_j R_j]_{2^{A_j}}, r_j = Xhat_j mod D_j, i_j = floor(Xhat_j / D_j),
  and l_j = Q_j + [r_j < S_j] where 2^{A_j} = Q_j D_j + S_j.

  (LC)  l_j + l_{j+1} - 2 < 2^{A_j}  for every consecutive pair.

  THEOREM.  Under (LC), two seeds have the same residue family (r_j)_{j<=J} iff
  they differ by an integer translation Delta with

      -min_j i_j  <=  Delta  <=  min_j (l_j - 1 - i_j),

  (mod 2^{A_J} for a finite ladder; exactly, for A_J -> infinity).  The fiber is
  therefore a run of at most min_j l_j consecutive integer translates.

  COROLLARY.  Residues at every rung plus the canonical lift index at ONE rung
  determine the tape exactly.

Everything below is exhaustive where exhaustion is possible and exact
(big-integer) elsewhere.  Stdlib only.  Exit 0 iff every assertion holds.
"""

from __future__ import annotations

from typing import Any

SPINE = [
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
]

FAILURES: list[str] = []


def check(name: str, got: Any, want: Any) -> None:
    """Compute check."""
    ok = got == want
    print(
        f'{"OK " if ok else "FAIL"}  {name}: got={got!r}'
        + ('' if ok else f' want={want!r}')
    )
    if not ok:
        FAILURES.append(name)


def report(name: str, value: Any) -> None:
    """Compute report."""
    print(f'..    {name}: {value}')


def conductor(a: int, k: int) -> int:
    """Compute conductor."""
    return abs(2**a - 3**k)


class Rung:
    """Define Rung."""

    def __init__(self, a: int, k: int) -> None:
        """Initialize the instance."""
        self.a, self.k = a, k
        self.d = conductor(a, k)
        self.q, self.s = divmod(2**a, self.d)

    def read(self, nu: int) -> tuple[int, int, int]:
        """(residue r, lift index i, fiber length l) of the seed at this rung."""
        r_a = nu % 2**self.a
        xhat = (self.d * r_a) % 2**self.a
        r, i = xhat % self.d, xhat // self.d
        return r, i, self.q + (1 if r < self.s else 0)

    def __repr__(self) -> str:
        """Return a string representation."""
        return f'({self.a},{self.k})'


def reading(ladder: list[Rung], nu: int) -> tuple[tuple[int, ...], int, int]:
    """The residue family of the seed, and the translation interval of Theorem 2."""
    rs, lo, hi = [], None, None
    for ru in ladder:
        r, i, ell = ru.read(nu)
        rs.append(r)
        lo = -i if lo is None else max(lo, -i)
        hi = ell - 1 - i if hi is None else min(hi, ell - 1 - i)
    if not (lo is not None and hi is not None):
        raise AssertionError('check failed: lo is not None and hi is not None')
    return tuple(rs), lo, hi


# ------------------------------------------------------- the ladder condition


def check_ladder_condition() -> list[int]:
    """Check ladder condition."""
    rows, good = [], []
    for idx in range(len(SPINE)):
        ru = Rung(*SPINE[idx])
        rows.append((str(ru), ru.d, ru.q, ru.q + 1))
    report('spine rungs (rung, D, Q, max l)', rows)
    for idx in range(len(SPINE) - 1):
        lo, hi = Rung(*SPINE[idx]), Rung(*SPINE[idx + 1])
        holds = (lo.q + 1) + (hi.q + 1) - 2 < 2**lo.a
        print(
            f'..    (LC) at {lo}->{hi}: {(lo.q + 1) + (hi.q + 1) - 2} < {2**lo.a} -> {holds}'
        )
        if holds:
            good.append(idx)
    check(
        '(LC) fails only at the degenerate D=1 rung (3,2)',
        good,
        list(range(1, len(SPINE) - 1)),
    )
    return good


# --------------------------------------- exhaustive verification of the theorem


def exhaustive_fiber_test(ladder: list[Rung], label: str) -> dict[int, int]:
    """Group every seed mod 2^{A_J} by its residue family; compare to the theorem."""
    top = 2 ** ladder[-1].a
    groups: dict[tuple[int, ...], list[int]] = {}
    data: dict[int, tuple[tuple[int, ...], int, int]] = {}
    for nu in range(top):
        key, lo, hi = reading(ladder, nu)
        groups.setdefault(key, []).append(nu)
        data[nu] = (key, lo, hi)
    actual = {key: set(members) for key, members in groups.items()}
    sizes: dict[int, int] = {}
    bad = 0
    for nu, (key, lo, hi) in data.items():
        predicted = {(nu + delta) % top for delta in range(lo, hi + 1)}
        if predicted != actual[key]:
            bad += 1
        sizes[hi - lo + 1] = sizes.get(hi - lo + 1, 0) + 1
    check(f'{label}: predicted fiber == actual fiber for every seed', bad, 0)
    check(
        f'{label}: 0 always admissible (lo<=0<=hi)',
        all(lo <= 0 <= hi for _, lo, hi in data.values()),
        True,
    )
    mn = min(ru.q for ru in ladder) + 1
    check(
        f'{label}: largest fiber {max(sizes)} <= min_j l_j <= {mn}',
        max(sizes) <= mn,
        True,
    )
    report(
        f'{label}: fiber-size histogram (size -> #seeds)', dict(sorted(sizes.items()))
    )
    return sizes


# ------------------------------------- deep-window two-fold defect at one rung


def deep_window_defect(ru: Rung) -> None:
    """The window [s,A) takes at most two values on a residue fiber, for 2^s >= l."""
    inv_d = pow(ru.d, -1, 2**ru.a)
    s_min = (ru.q + 1 - 1).bit_length()  # ceil(log2(Q+1))
    for s in (s_min, s_min + 1, s_min + 2):
        windows_per_residue = []
        carry = 0
        for r in range(ru.d):
            ell = ru.q + (1 if r < ru.s else 0)
            r0 = (r * inv_d) % 2**ru.a
            vals = {((r0 + i) % 2**ru.a) >> s for i in range(ell)}
            windows_per_residue.append(len(vals))
            if (r0 % 2**s) + ell - 1 >= 2**s:
                carry += 1
        check(
            f'{ru} s={s}: window [s,A) has at most 2 values on every residue fiber',
            max(windows_per_residue),
            2,
        )
        check(
            f'{ru} s={s}: #ambiguous residues == carry count',
            sum(1 for v in windows_per_residue if v > 1),
            carry,
        )
        report(
            f'{ru} s={s}: ambiguous residues',
            f'{carry} of {ru.d}  ({100.0 * carry / ru.d:.2f}%)',
        )


# --------------------------------- deep ladder: sampled, exact, no enumeration


def deep_ladder_probe() -> None:
    """Compute deep ladder probe."""
    ladder = [Rung(*SPINE[i]) for i in (1, 2, 3, 4, 5, 6, 7, 8)]
    top = 2 ** ladder[-1].a
    sizes: dict[int, int] = {}
    bad_pos = 0
    for j in range(1, 601):
        nu = (j * 6364136223846793005 + 1442695040888963407) % top
        base, lo, hi = reading(ladder, nu)
        base = list(base)
        sizes[hi - lo + 1] = sizes.get(hi - lo + 1, 0) + 1
        # every predicted translate really does reproduce the whole residue family
        for delta in range(lo, hi + 1):
            other = (nu + delta) % top
            if [ru.read(other)[0] for ru in ladder] != base:
                bad_pos += 1
        # and one step outside the interval breaks it
        for delta in (lo - 1, hi + 1):
            other = (nu + delta) % top
            if [ru.read(other)[0] for ru in ladder] == base:
                bad_pos += 1
    check(
        'deep ladder: predicted translates reproduce the residue family; '
        'one step outside breaks it',
        bad_pos,
        0,
    )
    report(
        'deep ladder (5,3)..(149,94): fiber-size histogram over 600 samples',
        dict(sorted(sizes.items())),
    )
    check(
        'deep ladder: no sampled fiber exceeds min_j l_j',
        max(sizes) <= min(ru.q for ru in ladder) + 1,
        True,
    )
    # the corollary: residues everywhere + the lift index at ONE rung pin the seed
    worst = 0
    for j in range(1, 601):
        nu = (j * 6364136223846793005 + 1442695040888963407) % top
        _, lo, hi = reading(ladder, nu)
        pinned = {
            delta
            for delta in range(lo, hi + 1)
            if ladder[0].read((nu + delta) % top)[1] == ladder[0].read(nu)[1]
        }
        worst = max(worst, len(pinned))
    check(
        'corollary: residues + lift index at the smallest rung leave exactly one seed',
        worst,
        1,
    )


def question3_impossibility() -> None:
    """Corroborate the universal proof that seeds 0 and 1 always collide."""
    checked = 0
    bad = 0
    for a in range(2, 25):
        for k in range(1, 25):
            d = conductor(a, k)
            if not (1 < d < 2**a and d % 2 == 1):
                continue
            ru = Rung(a, k)
            r0, i0, ell0 = ru.read(0)
            r1, i1, ell1 = ru.read(1)
            checked += 1
            if not (
                r0 == r1 == 0
                and i0 == 0
                and i1 == 1
                and ell0 >= 2
                and ell1 >= 2
                and (2**a + d - 1) // d >= 2
            ):
                bad += 1
    check(
        'Question 3: 0/1 collision, lift indices, and bound floor on '
        f'{checked} admissible rungs',
        bad,
        0,
    )

    ladder = [Rung(5, 3), Rung(8, 5), Rung(19, 12)]
    top = 2 ** ladder[-1].a
    zero_key = tuple(ru.read(0)[0] for ru in ladder)
    zero_fiber = [
        nu for nu in range(top) if tuple(ru.read(nu)[0] for ru in ladder) == zero_key
    ]
    check('Question 3: pinned small-ladder zero fiber', zero_fiber, list(range(7)))


def main() -> int:
    """Run the evidence verification suite."""
    print('== ladder condition ==')
    check_ladder_condition()
    print('\n== rigidity Question 3: universal collision ==')
    question3_impossibility()
    print('\n== exhaustive fiber tests ==')
    exhaustive_fiber_test(
        [Rung(5, 3), Rung(8, 5)], 'ladder {(5,3),(8,5)} over 2^8 seeds'
    )
    exhaustive_fiber_test(
        [Rung(8, 5), Rung(19, 12)], 'ladder {(8,5),(19,12)} over 2^19 seeds'
    )
    exhaustive_fiber_test(
        [Rung(5, 3), Rung(8, 5), Rung(19, 12)],
        'ladder {(5,3),(8,5),(19,12)} over 2^19 seeds',
    )
    print('\n== single-rung deep-window defect ==')
    deep_window_defect(Rung(8, 5))
    deep_window_defect(Rung(19, 12))
    print('\n== deep ladder probe ==')
    deep_ladder_probe()
    print()
    if FAILURES:
        print(f'FAILURES ({len(FAILURES)}): {FAILURES}')
        return 1
    print('ALL LADDER-RIGIDITY CHECKS PASS')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
