#!/usr/bin/env python3
"""CONVERGE 126.3 own leg: the López--Stoll audit and the archimedean barrier.

Statement checked here (see the route's (T15) for the prose):

  Real conjugacy series.  For a binary word v with 1-positions d_0 < d_1 < ...,
  Phi_R(v) := -sum_i 2^{d_i}/3^{i+1}. For finite prefixes u, the
  counting function uses Halbeisen--Hungerbuehler (1997), display (2),
  held author-copy p. 2 (PDF page 2), with definitions on pp. 1-3:
  phi({}) = 0, phi(u0)=phi(u), phi(u1)=3phi(u)+2^{l(u)}.
  Here l(u) is length, h(u) is number of ones (source n(u)),
  and the source's s_1 is the first bit, at zero-based position 0.
  Phi_R(u) = -phi(u)/3^{h(u)} is the normalization used here.
  Its finite-sum identity reindexes source (3); Phi_R is not a
  definition printed in the inspected source packet.
  Canonical record (repository-relative):
  collatz/library/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/equation_2.md
  Source standing: claims checked for this definition packet only;
  no source proof verification or coverage of this program's other claims.
  The pseudo-trajectory of x in R along v iterates
  T_1(x)=(3x+1)/2, T_0(x)=x/2 by the letters of v, ignoring parity.

  (T15-REF)  López--Stoll's displayed Result 1 -- "v aperiodic and
  liminf(h/l) > ln2/ln3  =>  Phi_R(v) exists, is < -1, and lies outside Q_odd"
  -- is FALSE.

  (T15-BAR)  In the coordinate y = -zeta the gap-one low-lift blocks compose to
  A(y) = (9y-5)/8 (block 110) and B(y) = (3y-1)/4 (block 10).  With
  G(y) = A(y) for y < 7 else B(y):
    (i)   G([5, 29/4]) is contained in [5, 29/4]         -- bounded pseudo-orbit;
    (ii)  at least 21 A-blocks between B-blocks, so the depth-2 block density
          p >= 21/22 > p* and the letter density >= 43/65 > 1/log_2(3);
    (iii) y_0 = -Phi_R(u^(L)) + (2^L/3^{H_L}) y_L exactly, and the residual
          vanishes, so Phi_R(v(y_0)) = -y_0 exactly;
    (iv)  one letter state with v_2 < 0 certifies aperiodicity forever;
    (v)   both arithmetic types are realised densely -- every dyadic in the
          interval (Q \\ Q_odd) and every a/b with b odd, a even (Q_odd).
  Hence no property of Phi_R(v) distinguishes the aperiodic supercritical
  low-lift words that are parity vectors of Q_odd elements from those that are
  not: the genuine T-orbits of the Q_odd witnesses are all finite.

Convention fixtures replay the paper's OWN printed values, so the coordinates
are the source's and not a private normalisation.

Every comparison is exact integer/Fraction arithmetic; no floats decide.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from pathlib import Path

# log_2 3 strictly bracketed by rationals; p* = (2 - lambda)/(lambda - 1).
LOG2_3_LO = F(1584962500721156, 10**15)
LOG2_3_HI = F(1584962500721157, 10**15)
P_STAR_HI = (2 - LOG2_3_LO) / (LOG2_3_LO - 1)          # > p*
INV_LAMBDA_HI = 1 / LOG2_3_LO                          # > 1/lambda

THETA = F(7)
LO, HI = F(5), F(29, 4)


class MutationFired(Exception):
    """Raised when a red mutation correctly breaks the checked statement."""


# Halbeisen--Hungerbuehler (1997), (2): finite-word phi; see canonical record above.
def phi(word: list[int]) -> int:
    val = 0
    for i, b in enumerate(word):
        if b == 1:
            val = 3 * val + (1 << i)
    return val


def phi_R(word: list[int]) -> F:
    return F(-phi(word), 3 ** sum(word))


def sturmian_1c(alpha: F, n: int) -> list[int]:
    def ceil_f(x: F) -> int:
        return -((-x.numerator) // x.denominator)

    return [ceil_f((j + 1) * alpha) - ceil_f(j * alpha) for j in range(n)]


def two_adic_residue(q: F, k: int) -> int:
    m = 1 << k
    return (q.numerator % m) * pow(q.denominator % m, -1, m) % m


def v2(q: F) -> int:
    n, d, e = q.numerator, q.denominator, 0
    while n % 2 == 0:
        n //= 2
        e += 1
    while d % 2 == 0:
        d //= 2
        e -= 1
    return e


# ------------------------------------------------------- the coded dynamics
def g1(y: F, deposit: int = 1) -> F:
    return (3 * y - deposit) / 2


def g0(y: F) -> F:
    return y / 2


def blocks_of(shape: str) -> tuple[int, ...]:
    return (1, 1, 0) if shape == "110" else (1, 0)


def run(y0: F, nblocks: int, deposit: int = 1, theta: F = THETA,
        depth2_shape: str = "110"):
    """Threshold-coded block orbit; returns blocks, block states, word, states."""
    blocks, bstates, word, lstates = [], [y0], [], [y0]
    y = y0
    for _ in range(nblocks):
        take_a = y < theta
        blocks.append("A" if take_a else "B")
        for bit in (blocks_of(depth2_shape) if take_a else (1, 0)):
            word.append(bit)
            y = g1(y, deposit) if bit else g0(y)
            lstates.append(y)
        bstates.append(y)
    return blocks, bstates, word, lstates


# ------------------------------------------------------------------- checks
def check_conventions() -> dict:
    """Replay the paper's own printed values (its Examples 1 and 2)."""
    u = [1, 0, 0, 1, 0, 1]
    assert phi(u) == 65 and phi_R(u) == F(-65, 27), "Example 1 mismatch"

    # alpha = ln 2, bracketed tightly enough that every ceiling below is exact.
    alpha = F(693147180559945309417232121458, 10**30)
    w = sturmian_1c(alpha, 22)
    assert "".join(map(str, w)) == "1110110110111011011011", "1c_{ln2} mismatch"

    partials = [phi_R(w[: n + 1]) for n in range(12)]
    assert partials[:4] == [F(-1, 3), F(-5, 9), F(-19, 27), F(-19, 27)]
    assert partials[11] == F(-31211, 19683)
    residues = [two_adic_residue(partials[n], n + 1) for n in range(12)]
    assert residues == [1, 3, 7, 7, 7, 39, 39, 167, 167, 679, 679, 2727], residues
    return {"example1_phi": 65, "diagonal_residues": residues}


def check_invariance(theta: F = THETA) -> dict:
    """(i) G([5, 29/4]) is contained in [5, 29/4], by exact endpoints."""
    A = lambda y: (9 * y - 5) / F(8)                                # noqa: E731
    B = lambda y: (3 * y - 1) / F(4)                                # noqa: E731
    assert A(F(5)) == F(5) and A(F(7)) == HI, "A endpoints"
    assert B(F(7)) == F(5) and B(HI) == F(83, 16) <= HI, "B endpoints"
    # the block maps really are the letter compositions
    for y in (F(5), F(16, 3), HI, F(-7, 11)):
        assert A(y) == g0(g1(g1(y))) and B(y) == g0(g1(y)), "block/letter"
    # the invariance bound A(theta) >= 5 needs theta >= 13/9
    if theta < F(13, 9):
        raise MutationFired(f"threshold {theta} below the invariance bound 13/9")
    return {"interval": [str(LO), str(HI)], "theta": str(theta)}


def check_run_bound() -> dict:
    """(ii) >= 21 A-blocks between B-blocks, hence p >= 21/22 > p*."""
    assert 3 * 9**20 < 32 * 8**20, "(9/8)^20 < 32/3"
    assert 3 * 9**21 >= 32 * 8**21, "(9/8)^21 >= 32/3"
    p_floor = F(21, 22)
    dens = (1 + p_floor) / (2 + p_floor)
    assert p_floor > P_STAR_HI, "p floor above p*"
    assert dens == F(43, 65) > INV_LAMBDA_HI, "letter density above 1/lambda"
    assert 3**43 > 2**65, "supercriticality certificate"
    return {"p_floor": str(p_floor), "density_floor": str(dens)}


WITNESSES = [
    (F(16, 3), "Q_odd"), (F(34, 5), "Q_odd"), (F(44, 7), "Q_odd"),
    (F(62, 11), "Q_odd"), (F(6), "Q_odd"),
    (F(11, 2), "Q\\Q_odd"), (F(21, 4), "Q\\Q_odd"), (F(101, 16), "Q\\Q_odd"),
]


def check_witness(y0: F, kind: str, nblocks: int, deposit: int = 1,
                  theta: F = THETA, depth2_shape: str = "110") -> dict:
    blocks, bstates, word, lstates = run(y0, nblocks, deposit, theta,
                                         depth2_shape)
    if not all(LO <= s <= HI for s in bstates):
        raise MutationFired(f"orbit left [5, 29/4] from y0={y0}")
    if depth2_shape != "110" and word[:3] == list(blocks_of(depth2_shape)):
        # shape mutation: the block map is no longer g0 g1 g1
        if g0(g1(g0(g1(y0)))) != (9 * y0 - 5) / F(8):
            raise MutationFired("depth-2 block shape is not g0 g1 g1")

    L, H = len(word), sum(word)
    runs, cur, cnt = [], word[0], 0
    for b in word:
        if b == cur:
            cnt += 1
        else:
            runs.append((cur, cnt))
            cur, cnt = b, 1
    runs.append((cur, cnt))
    assert max(n for b, n in runs if b == 1) <= 2, "1-runs exceed 2 (not low-lift)"
    assert max(n for b, n in runs if b == 0) == 1, "0-runs exceed 1 (not gap-one)"

    p = F(blocks.count("A"), len(blocks))
    assert p >= F(21, 22), f"block density {p} below the 21/22 floor"
    tail_min = min(F(sum(word[:n]), n) for n in range(200, L + 1))
    assert tail_min > INV_LAMBDA_HI, "letter liminf below 1/lambda"

    # exact telescoping, and the residual shrinking to zero
    assert -phi_R(word) + F(1 << L, 3**H) * lstates[L] == y0, "telescoping"
    err, err_half = abs(phi_R(word) + y0), abs(phi_R(word[: L // 2]) + y0)
    assert err < err_half / 10**15 and err < F(1, 10**30), "residual"

    # v_2 descent certifies aperiodicity forever
    vs = [v2(s) for s in lstates[:60]]
    first_neg = next(i for i, e in enumerate(vs) if e < 0)
    assert all(vs[i + 1] == vs[i] - 1 for i in range(first_neg, len(vs) - 1))

    got = "Q_odd" if y0.denominator % 2 == 1 else "Q\\Q_odd"
    assert got == kind, f"{y0}: expected {kind}, got {got}"

    # the genuine T-orbit of a Q_odd witness is finite
    orbit = None
    if got == "Q_odd":
        seen, orb, q = set(), [], -y0
        while q not in seen:
            seen.add(q)
            orb.append(q)
            q = (3 * q + 1) / 2 if q.numerator % 2 else q / 2
        assert len(orb) < 40, "genuine orbit not finite"
        orbit = [str(x) for x in orb]

    return {"y0": str(y0), "Phi_R": str(-y0), "type": kind, "p": str(p),
            "letter_liminf": str(tail_min), "letters": L,
            "first_negative_v2": first_neg, "genuine_orbit": orbit}


def check_density() -> dict:
    """(v) the Q_odd witness family is dense: spacing 2/b for each odd b."""
    out = {}
    for bmax in (31, 101, 301):
        pts = set()
        for b in range(3, bmax + 1, 2):
            for a in range(2 * ((5 * b) // 2), 2 * ((29 * b) // 8) + 2, 2):
                q = F(a, b)
                if LO <= q <= HI and q.numerator % 2 == 0:
                    pts.add(q)
        s = sorted(pts)
        gap = max(y - x for x, y in zip(s, s[1:]))
        assert gap <= F(2, bmax), f"gap {gap} exceeds 2/{bmax}"
        out[str(bmax)] = {"witnesses": len(s), "max_gap": str(gap)}
    return out


def check_subcritical_diverges() -> dict:
    """p = 2/3 < p* gives letter density 5/8 < 1/lambda and a divergent sum."""
    p_bad = F(2, 3)
    assert (1 + p_bad) / (2 + p_bad) == F(5, 8)
    assert F(5, 8) < LOG2_3_LO ** -1 and not p_bad > P_STAR_HI
    word = [1, 1, 0, 1, 1, 0, 1, 0] * 500
    sums = [phi_R(word[:n]) for n in (400, 2000, 4000)]
    assert sums[2] < sums[1] < sums[0] < -100, "subcritical sum did not diverge"
    return {"p": str(p_bad), "density": "5/8", "sum_at_4000": str(sums[2])}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", type=Path, required=True,
                    help="scratch path for the JSON record (never this tree)")
    ap.add_argument("--blocks", type=int, default=900)
    ap.add_argument("--mutation", default="none",
                    choices=["none", "drop_plus_one", "threshold_below_bound",
                             "wrong_block_shape", "subcritical_density"])
    args = ap.parse_args()

    deposit = 0 if args.mutation == "drop_plus_one" else 1
    theta = F(5) if args.mutation == "threshold_below_bound" else THETA
    shape = "101" if args.mutation == "wrong_block_shape" else "110"

    payload: dict = {"stamp": "126.3", "mutation": args.mutation}
    try:
        if args.mutation == "subcritical_density":
            payload["subcritical"] = check_subcritical_diverges()
            raise MutationFired("subcritical block density p = 2/3 < p*: the "
                                "Phi series diverges, no real value exists")
        payload["conventions"] = check_conventions()
        payload["invariance"] = check_invariance(theta)
        payload["run_bound"] = check_run_bound()
        payload["witnesses"] = [check_witness(y0, kind, args.blocks, deposit,
                                              theta, shape)
                                for y0, kind in WITNESSES]
        payload["density"] = check_density()
        payload["subcritical"] = check_subcritical_diverges()
        payload["result"] = "PASS"
        n_odd = sum(1 for w in payload["witnesses"] if w["type"] == "Q_odd")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True,
                                          default=str) + "\n")
        print(f"LOPEZ STOLL BARRIER PASS: witnesses={len(WITNESSES)} "
              f"(Q_odd={n_odd}); p_floor=21/22 > p*; density_floor=43/65 > "
              f"1/log_2(3); blocks={args.blocks}")
        return 0
    except MutationFired as exc:
        payload |= {"result": "MUTATION_FIRED", "failure": str(exc)}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True,
                                          default=str) + "\n")
        print(f"LOPEZ STOLL BARRIER MUTATION FIRED: {exc}")
        return 1
    except Exception as exc:                                   # noqa: BLE001
        payload |= {"result": "FAIL", "failure": repr(exc)}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True,
                                          default=str) + "\n")
        print(f"LOPEZ STOLL BARRIER FAIL: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
