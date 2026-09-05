#!/usr/bin/env python3
"""Exact independent structural audit of the ESSCOUNT reduction.

Real shortcut-map chains are generated from parity runs, not from L580's
bridge identity.  The bridge sum, normalized ESS equation, all proper
subsums, and the recovery ratios are then checked with integers/Fractions.
Separately, a symbolic exponent-lattice compiler constructs the homomorphism
for each W and computes its rank by rational Gaussian elimination.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def shortcut(x: int) -> int:
    if x <= 0:
        raise ValueError("shortcut map expects a positive integer")
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def odd_run_depth(x: int, step_cap: int) -> int:
    if x % 2 == 0:
        raise ValueError("anchor must be odd")
    d = 0
    y = x
    while y % 2:
        if d >= step_cap:
            raise RuntimeError("odd-run cap exhausted")
        y = shortcut(y)
        d += 1
    return d


def next_anchor_by_parity(x: int, step_cap: int) -> tuple[int, int, int]:
    """Return (next anchor, odd-run length d, even-gap length g)."""
    if x % 2 == 0:
        raise ValueError("anchor must be odd")
    y, d, g, steps = x, 0, 0, 0
    while y % 2:
        if steps >= step_cap:
            raise RuntimeError("hop cap exhausted during odd run")
        y = shortcut(y)
        d += 1
        steps += 1
    while y % 2 == 0:
        if steps >= step_cap:
            raise RuntimeError("hop cap exhausted during even gap")
        y = shortcut(y)
        g += 1
        steps += 1
    if d < 1 or g < 1 or y % 2 == 0:
        raise AssertionError("invalid parity-run hop")
    return y, d, g


def chain_by_parity(seed: int, w: int, step_cap: int) -> dict[str, object]:
    anchors = [seed]
    ds: list[int] = []
    gs: list[int] = []
    x = seed
    for _ in range(w):
        x, d, g = next_anchor_by_parity(x, step_cap)
        ds.append(d)
        gs.append(g)
        anchors.append(x)
    ds.append(odd_run_depth(anchors[-1], step_cap))
    ms = [(x + 1) >> d for x, d in zip(anchors, ds)]
    if any(m <= 0 or m % 2 == 0 for m in ms):
        raise AssertionError("parity scan did not yield odd mantissas")
    return {"anchors": anchors, "d": ds, "g": gs, "m": ms}


def prefix_sums(ds: list[int], gs: list[int]) -> tuple[list[int], list[int]]:
    w = len(gs)
    a = [ds[i + 1] + gs[i] for i in range(w)]
    A = [0]
    for ai in a:
        A.append(A[-1] + ai)
    D = [sum(ds[i:w]) for i in range(w + 1)]
    return A, D


def bridge_terms(chain: dict[str, object]) -> tuple[list[int], dict[str, object]]:
    ds = list(chain["d"])  # type: ignore[arg-type]
    gs = list(chain["g"])  # type: ignore[arg-type]
    ms = list(chain["m"])  # type: ignore[arg-type]
    w = len(gs)
    A, D = prefix_sums(ds, gs)

    terminal = ms[w] * (1 << A[w])
    base = -ms[0] * pow(3, D[0])
    terms = [terminal, base]
    p_terms: list[int] = []
    n_terms: list[int] = []
    for i in range(w):
        p = (1 << A[i]) * pow(3, D[i + 1])
        n = (1 << (A[i] + gs[i])) * pow(3, D[i + 1])
        # terminal - base-positive - sum(N-P) = 0
        n_terms.append(-n)
        p_terms.append(p)
        terms.extend((-n, p))
    meta = {"A": A, "D": D, "P": p_terms, "N": n_terms}
    return terms, meta


def proper_subsum_zero(terms: list[int]) -> int | None:
    full = (1 << len(terms)) - 1
    for mask in range(1, full):
        total = 0
        for i, term in enumerate(terms):
            if mask >> i & 1:
                total += term
        if total == 0:
            return mask
    return None


def pow_fraction(base: int, exponent: int) -> Fraction:
    if exponent >= 0:
        return Fraction(pow(base, exponent))
    return Fraction(1, pow(base, -exponent))


def normalized_coordinates(
    chain: dict[str, object],
) -> tuple[list[Fraction], list[Fraction], dict[str, object]]:
    ds = list(chain["d"])  # type: ignore[arg-type]
    gs = list(chain["g"])  # type: ignore[arg-type]
    ms = list(chain["m"])  # type: ignore[arg-type]
    w = len(gs)
    A, D = prefix_sums(ds, gs)

    x_star = pow_fraction(2, A[w]) * pow_fraction(3, -D[0])
    x_p: list[Fraction] = []
    x_n: list[Fraction] = []
    for i in range(w):
        common3 = pow_fraction(3, D[i + 1] - D[0])
        x_p.append(pow_fraction(2, A[i]) * common3)
        x_n.append(pow_fraction(2, A[i] + gs[i]) * common3)

    coefficients = [Fraction(ms[w], ms[0])]
    coordinates = [x_star]
    for i in range(w):
        coefficients.extend((Fraction(-1, ms[0]), Fraction(1, ms[0])))
        coordinates.extend((x_n[i], x_p[i]))
    recovery = {"star": x_star, "P": x_p, "N": x_n, "A": A, "D": D}
    return coefficients, coordinates, recovery


def verify_chain(chain: dict[str, object]) -> None:
    ds = list(chain["d"])  # type: ignore[arg-type]
    gs = list(chain["g"])  # type: ignore[arg-type]
    terms, _ = bridge_terms(chain)
    if sum(terms) != 0:
        raise AssertionError(f"bridge identity failed: {chain}")
    bad = proper_subsum_zero(terms)
    if bad is not None:
        raise AssertionError(f"proper subsum vanished, mask={bad}: {chain}")

    coefficients, coordinates, recovery = normalized_coordinates(chain)
    total = sum(
        (a * x for a, x in zip(coefficients, coordinates)),
        Fraction(0),
    )
    if total != 1:
        raise AssertionError(f"normalized ESS equation is {total}, not 1")
    x_star = recovery["star"]  # type: ignore[assignment]
    x_p = list(recovery["P"])  # type: ignore[arg-type]
    x_n = list(recovery["N"])  # type: ignore[arg-type]
    w = len(gs)
    for i in range(w):
        if x_n[i] / x_p[i] != pow_fraction(2, gs[i]):
            raise AssertionError("gap recovery failed")
    for i in range(w - 1):
        if x_p[i + 1] / x_n[i] != pow_fraction(2, ds[i + 1]) * pow_fraction(3, -ds[i + 1]):
            raise AssertionError("interior-depth recovery failed")
    if x_p[0] != pow_fraction(3, -ds[0]):
        raise AssertionError("initial-depth recovery failed")
    if x_star / x_n[-1] != pow_fraction(2, ds[w]):
        raise AssertionError("terminal-depth recovery failed")


Vector = tuple[int, ...]


def add_vectors(a: Vector, b: Vector) -> Vector:
    return tuple(x + y for x, y in zip(a, b))


def sub_vectors(a: Vector, b: Vector) -> Vector:
    return tuple(x - y for x, y in zip(a, b))


def basis(size: int, index: int) -> Vector:
    return tuple(1 if i == index else 0 for i in range(size))


def symbolic_coordinates(w: int) -> list[tuple[Vector, Vector]]:
    """Prime-exponent vectors (v2,v3) for star,N_0,P_0,... after normalization."""
    size = 2 * w + 1
    d = [basis(size, i) for i in range(w + 1)]
    g = [basis(size, w + 1 + i) for i in range(w)]
    zero = (0,) * size
    A = [zero]
    for i in range(w):
        A.append(add_vectors(A[-1], add_vectors(d[i + 1], g[i])))
    D = []
    for i in range(w + 1):
        acc = zero
        for j in range(i, w):
            acc = add_vectors(acc, d[j])
        D.append(acc)
    coords: list[tuple[Vector, Vector]] = [
        (A[w], tuple(-x for x in D[0]))
    ]
    for i in range(w):
        common3 = sub_vectors(D[i + 1], D[0])
        coords.append((add_vectors(A[i], g[i]), common3))  # N_i
        coords.append((A[i], common3))  # P_i
    return coords


def matrix_rank(rows: list[list[int]]) -> int:
    a = [[Fraction(x) for x in row] for row in rows]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    rank = 0
    for col in range(n):
        pivot = next((r for r in range(rank, m) if a[r][col] != 0), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        p = a[rank][col]
        a[rank] = [x / p for x in a[rank]]
        for r in range(m):
            if r == rank or a[r][col] == 0:
                continue
            factor = a[r][col]
            a[r] = [x - factor * y for x, y in zip(a[r], a[rank])]
        rank += 1
        if rank == m:
            break
    return rank


def affine_is_homomorphism(
    rows: list[list[int]],
    constants: list[int],
) -> bool:
    """Check f(0)=0 and f(e_i+e_j)=f(e_i)+f(e_j) on a basis battery."""
    if len(rows) != len(constants):
        raise ValueError("affine row/constant mismatch")
    n = len(rows[0]) if rows else 0

    def evaluate(word: list[int]) -> list[int]:
        return [
            sum(a * b for a, b in zip(row, word)) + c
            for row, c in zip(rows, constants)
        ]

    zero = [0] * n
    if any(evaluate(zero)):
        return False
    basis_words = [[1 if i == j else 0 for i in range(n)] for j in range(n)]
    for u in basis_words:
        for v in basis_words:
            uv = [a + b for a, b in zip(u, v)]
            if evaluate(uv) != [
                a + b for a, b in zip(evaluate(u), evaluate(v))
            ]:
                return False
    return True


def verify_symbolic(w: int) -> dict[str, int | bool]:
    coords = symbolic_coordinates(w)
    size = 2 * w + 1
    rows: list[list[int]] = []
    for e2, e3 in coords:
        rows.append(list(e2))
        rows.append(list(e3))
    rank = matrix_rank(rows)
    if rank > size:
        raise AssertionError("image rank exceeds parameter rank")
    if not affine_is_homomorphism(rows, [0] * len(rows)):
        raise AssertionError("homogeneous exponent map failed homomorphism check")

    star = coords[0]
    n_coords = [coords[1 + 2 * i] for i in range(w)]
    p_coords = [coords[2 + 2 * i] for i in range(w)]
    d_basis = [basis(size, i) for i in range(w + 1)]
    g_basis = [basis(size, w + 1 + i) for i in range(w)]
    zero = (0,) * size
    for i in range(w):
        if (
            sub_vectors(n_coords[i][0], p_coords[i][0]),
            sub_vectors(n_coords[i][1], p_coords[i][1]),
        ) != (g_basis[i], zero):
            raise AssertionError("symbolic gap recovery failed")
    for i in range(w - 1):
        if (
            sub_vectors(p_coords[i + 1][0], n_coords[i][0]),
            sub_vectors(p_coords[i + 1][1], n_coords[i][1]),
        ) != (d_basis[i + 1], tuple(-x for x in d_basis[i + 1])):
            raise AssertionError("symbolic interior recovery failed")
    if p_coords[0] != (zero, tuple(-x for x in d_basis[0])):
        raise AssertionError("symbolic initial recovery failed")
    if (
        sub_vectors(star[0], n_coords[-1][0]),
        sub_vectors(star[1], n_coords[-1][1]),
    ) != (d_basis[w], zero):
        raise AssertionError("symbolic terminal recovery failed")

    # A planted constant offset must destroy the homomorphism.
    mutated_constants = [0] * len(rows)
    mutated_constants[0] = 1
    mutation_rejected = not affine_is_homomorphism(rows, mutated_constants)
    if not mutation_rejected:
        raise AssertionError("constant-offset mutation was not rejected")
    return {
        "W": w,
        "parameters": size,
        "coordinates": len(coords),
        "rank": rank,
        "recovery_injective": True,
        "constant_offset_mutation_rejected": mutation_rejected,
    }


def run(max_seed: int, max_w: int, step_cap: int) -> dict[str, object]:
    if max_seed < 1 or max_w < 1 or step_cap < 1:
        raise ValueError("all bounds must be positive")
    symbolic = [verify_symbolic(w) for w in range(1, max_w + 1)]
    observed: dict[int, set[tuple[object, ...]]] = {
        w: set() for w in range(1, max_w + 1)
    }
    checked = {w: 0 for w in range(1, max_w + 1)}
    first_terms: list[int] | None = None
    for seed in range(1, max_seed + 1, 2):
        for w in range(1, max_w + 1):
            chain = chain_by_parity(seed, w, step_cap)
            key = (
                tuple(chain["d"]),  # type: ignore[arg-type]
                tuple(chain["g"]),  # type: ignore[arg-type]
                chain["m"][0],  # type: ignore[index]
                chain["m"][-1],  # type: ignore[index]
            )
            if key in observed[w]:
                continue
            observed[w].add(key)
            verify_chain(chain)
            checked[w] += 1
            if first_terms is None:
                first_terms, _ = bridge_terms(chain)

    if first_terms is None:
        raise AssertionError("no chain was generated")
    mutated = list(first_terms)
    mutated[2] = -mutated[2]
    sign_mutation_rejected = sum(mutated) != 0
    if not sign_mutation_rejected:
        raise AssertionError("bridge-sign mutation was not rejected")

    exponents = {}
    for w in range(1, max_w + 1):
        n = 2 * w + 1
        exponent = pow(6 * n, 3 * n) * (2 * w + 2)
        exponents[str(w)] = exponent
    if exponents["1"] != 4 * pow(18, 9):
        raise AssertionError("B_1 exponent arithmetic failed")

    return {
        "arithmetic": "Python int and Fraction only; no floating point",
        "generation": "raw shortcut-map parity runs",
        "max_seed": max_seed,
        "max_W": max_w,
        "step_cap": step_cap,
        "unique_chains_checked": {str(k): v for k, v in checked.items()},
        "symbolic": symbolic,
        "B_W_exponents": exponents,
        "B_1_exponent_equals_4_times_18_to_9": True,
        "mutation": {
            "reversed_bridge_sign_rejected": sign_mutation_rejected,
        },
        "sentinel": "LOT_B_ESS_STRUCTURE_PASS",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-seed", type=int, required=True)
    parser.add_argument("--max-w", type=int, required=True)
    parser.add_argument("--step-cap", type=int, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    payload = run(args.max_seed, args.max_w, args.step_cap)
    print("unique real chains:", payload["unique_chains_checked"])
    print("symbolic lattice:", payload["symbolic"])
    print("B_W exponents:", payload["B_W_exponents"])
    print("mutation:", payload["mutation"])
    print(payload["sentinel"])
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        print(f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
