"""Exact rational Farkas machinery for the L51 instance grid.

A constraint system is a pair (rows, rhs) representing A x >= b with
A a list of coefficient lists and b a list of rationals, all exact
Fractions.  Infeasibility is certified by a Farkas dual: y >= 0 with
y^T A = 0 and y^T b > 0 (then y^T A x >= y^T b > 0 = y^T A x for any
x, a contradiction).  The dual is FOUND by a phase-1 simplex on the
equality system [A^T; b^T] y = (0, ..., 0, 1), y >= 0, and VERIFIED
by an independent function that re-checks the three dual conditions
directly against the (re-supplied) primal system.

Exact Fraction arithmetic throughout; Bland's rule, deterministic.
"""

from fractions import Fraction

ZERO = Fraction(0)
ONE = Fraction(1)


def find_farkas_dual(rows, rhs):
    """Return y >= 0 with y^T rows = 0, y^T rhs = 1, or None.

    None means the equality system is infeasible, i.e. no Farkas dual
    with the normalization y^T rhs = 1 exists (so A x >= b is
    feasible, by LP duality, whenever the data are rational).
    """
    m = len(rows)
    n = len(rows[0]) if m else 0
    # Equality system E y = f: n rows A^T y = 0, one row rhs^T y = 1.
    system = [[rows[i][j] for i in range(m)] for j in range(n)]
    system.append([rhs[i] for i in range(m)])
    target = [ZERO] * n + [ONE]
    # Flip rows to make the target nonnegative (already is; kept for
    # clarity and safety under reuse).
    for k in range(n + 1):
        if target[k] < 0:
            system[k] = [-v for v in system[k]]
            target[k] = -target[k]
    return _phase1(system, target, m)


def _phase1(system, target, m):
    """Phase-1 simplex: minimize the artificial sum of E y = f,
    y >= 0; return y when the optimum is zero, else None."""
    n_eq = len(system)
    width = m + n_eq  # y variables then artificials
    # Tableau rows: [coefficients | rhs]; artificial j basic in row j.
    tableau = [system[j] + [ONE if i == j else ZERO
                            for i in range(n_eq)] + [target[j]]
               for j in range(n_eq)]
    basis = [m + j for j in range(n_eq)]
    # Objective row: minimize sum of artificials -> reduced costs
    # c_k minus the basic-cost combination (artificials cost 1,
    # y variables cost 0).
    cost = [ZERO] * m + [ONE] * n_eq + [ZERO]
    for j in range(n_eq):
        for k in range(width + 1):
            cost[k] -= tableau[j][k]
    while True:
        # Bland: entering column = lowest index with negative cost.
        enter = next((k for k in range(width) if cost[k] < 0), None)
        if enter is None:
            break
        # Ratio test, Bland tie-break on basis index.
        best = None
        for j in range(n_eq):
            if tableau[j][enter] > 0:
                ratio = tableau[j][width] / tableau[j][enter]
                if (best is None or ratio < best[0]
                        or (ratio == best[0] and basis[j] < basis[best[1]])):
                    best = (ratio, j)
        if best is None:
            return None  # unbounded phase-1: cannot happen, guard
        _, leave = best
        pivot = tableau[leave][enter]
        tableau[leave] = [v / pivot for v in tableau[leave]]
        for j in range(n_eq):
            if j != leave and tableau[j][enter] != 0:
                factor = tableau[j][enter]
                tableau[j] = [a - factor * b
                              for a, b in zip(tableau[j], tableau[leave])]
        if cost[enter] != 0:
            factor = cost[enter]
            cost = [a - factor * b for a, b in zip(cost, tableau[leave])]
        basis[leave] = enter
    if -cost[width] != 0:  # optimum = -cost rhs; nonzero -> infeasible
        return None
    y = [ZERO] * m
    for j in range(n_eq):
        if basis[j] < m:
            y[basis[j]] = tableau[j][width]
    if any(v < 0 for v in y):
        return None  # guard; simplex keeps basics nonnegative
    return y


def verify_farkas_dual(rows, rhs, dual):
    """Independent check of the three dual conditions, exactly."""
    m = len(rows)
    if dual is None or len(dual) != m:
        return False
    if any(y < 0 for y in dual):
        return False
    n = len(rows[0]) if m else 0
    combo = [sum(dual[i] * rows[i][j] for i in range(m))
             for j in range(n)]
    if any(v != 0 for v in combo):
        return False
    return sum(dual[i] * rhs[i] for i in range(m)) > 0


def satisfies(rows, rhs, point):
    """Exact check that A point >= b holds row by row."""
    return all(sum(a * x for a, x in zip(row, point)) >= b
               for row, b in zip(rows, rhs))
