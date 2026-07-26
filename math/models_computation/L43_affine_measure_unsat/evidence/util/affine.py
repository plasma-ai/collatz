"""Parameter tables, word simulators, cone encoding, and exact
Farkas machinery for the L43 affine-measure UNSAT decision.

Contents:

- word-level 2-tag steppers for De Mol's D (a -> bc, b -> a,
  c -> aaa) and the cousin rig D' (a -> cb), deletion number 2;
- the seven-row canonical parameter tables of the invariant R
  (shapes S1(i,j) = a^i X^j, S2(j,i) = X^j a^i, S3(j,i) = m X^j a^i
  with (X, m) = (bc, c) for D and (cb, b) for D'; i = a-count,
  j = pair count), each row one tag step, exprs affine in the cone
  variables (u, v) >= 0 that cover the guard region exactly;
- table validation: every row word-stepped against the simulator on
  a grid of cone points;
- the cone encoding of "mu decreases by >= 1 at every step" into a
  finite system A x >= b over the nonnegative-coefficient cone
  x >= 0 (corner + slope conditions; residue keying splits
  u = M t + off exactly);
- exact Phase-I simplex feasibility with Bland's rule (standard
  form, x >= 0 structural; returns a witness point when SAT);
- Farkas dual extraction and independent verification (y >= 0,
  y^T A <= 0 componentwise, y^T b > 0 — a certificate of
  infeasibility of {A x >= b, x >= 0});
- deletion-filter minimal infeasible core.

Exact Fraction/integer arithmetic throughout; deterministic.
"""

from fractions import Fraction

ZERO = Fraction(0)
ONE = Fraction(1)

PROD_D = {"a": "bc", "b": "a", "c": "aaa"}
PROD_DP = {"a": "cb", "b": "a", "c": "aaa"}


def step(word, prod):
    """One 2-tag step; None when halted (length < 2)."""
    if len(word) < 2:
        return None
    return word[2:] + prod[word[0]]


# ------------------------------------------------ parameter tables
# A row is (label, pre, post) with pre/post = (shape, i_expr,
# j_expr); i is the a-count, j the X-pair count, each expr affine
# (const, coeff_u, coeff_v) in the cone variables (u, v) >= 0 —
# i-exprs use only u, j-exprs only v.

def _e(c, cu=0, cv=0):
    return (c, cu, cv)


D_ROWS = [
    ("T1: S1(i,j) i>=3 -> S1(i-2,j+1)",
     ("S1", _e(3, 1), _e(0, 0, 1)), ("S1", _e(1, 1), _e(1, 0, 1))),
    ("T2: S1(2,j) -> S2(j+1,0)",
     ("S1", _e(2), _e(0, 0, 1)), ("S2", _e(0), _e(1, 0, 1))),
    ("T3: S1(1,j) j>=1 -> S3(j,0)",
     ("S1", _e(1), _e(1, 0, 1)), ("S3", _e(0), _e(1, 0, 1))),
    ("T4: S2(j,i) j>=2 -> S2(j-1,i+1)",
     ("S2", _e(0, 1), _e(2, 0, 1)), ("S2", _e(1, 1), _e(1, 0, 1))),
    ("T5: S2(1,i) -> S1(i+1,0)",
     ("S2", _e(0, 1), _e(1)), ("S1", _e(1, 1), _e(0))),
    ("T6: S3(j,i) j>=1 -> S3(j-1,i+3)",
     ("S3", _e(0, 1), _e(1, 0, 1)), ("S3", _e(3, 1), _e(0, 0, 1))),
    ("T7: S3(0,i) i>=1 -> S1(i+2,0)",
     ("S3", _e(1, 1), _e(0)), ("S1", _e(3, 1), _e(0))),
]

DP_ROWS = [
    ("T1': S1(i,j) i>=3 -> S1(i-2,j+1)",
     ("S1", _e(3, 1), _e(0, 0, 1)), ("S1", _e(1, 1), _e(1, 0, 1))),
    ("T2': S1(2,j) -> S2(j+1,0)",
     ("S1", _e(2), _e(0, 0, 1)), ("S2", _e(0), _e(1, 0, 1))),
    ("T3': S1(1,j) j>=1 -> S3(j,0)",
     ("S1", _e(1), _e(1, 0, 1)), ("S3", _e(0), _e(1, 0, 1))),
    ("T4': S2(j,i) j>=2 -> S2(j-1,i+3)",
     ("S2", _e(0, 1), _e(2, 0, 1)), ("S2", _e(3, 1), _e(1, 0, 1))),
    ("T5': S2(1,i) -> S1(i+3,0)",
     ("S2", _e(0, 1), _e(1)), ("S1", _e(3, 1), _e(0))),
    ("T6': S3(j,i) j>=1 -> S3(j-1,i+1)",
     ("S3", _e(0, 1), _e(1, 0, 1)), ("S3", _e(1, 1), _e(0, 0, 1))),
    ("T7': S3(0,i) i>=1 -> S1(i,0)",
     ("S3", _e(1, 1), _e(0)), ("S1", _e(1, 1), _e(0))),
]

SYSTEMS = {
    "D": (D_ROWS, "bc", "c", PROD_D),
    "D'": (DP_ROWS, "cb", "b", PROD_DP),
}


def state_word(system, shape, i, j):
    rows, X, m, prod = SYSTEMS[system]
    if shape == "S1":
        return "a" * i + X * j
    if shape == "S2":
        return X * j + "a" * i
    return m + X * j + "a" * i


def parse_word(system, word):
    """Canonical state (shape, i, j) of an invariant word; raises on
    anything outside the invariant. Pure a^i parses as S1(i, 0),
    pure X^j as S2(j, 0)."""
    rows, X, m, prod = SYSTEMS[system]
    i = len(word) - len(word.lstrip("a"))
    if i >= 1:
        rest = word[i:]
        j, r = divmod(len(rest), 2)
        if r == 0 and rest == X * j:
            return ("S1", i, j)
    k = 0
    while word[2 * k:2 * k + 2] == X:
        k += 1
    if k >= 1:
        rest = word[2 * k:]
        if rest == "a" * len(rest):
            return ("S2", k, len(rest))
    if word[:1] == m:
        rest = word[1:]
        k = 0
        while rest[2 * k:2 * k + 2] == X:
            k += 1
        tail = rest[2 * k:]
        if tail == "a" * len(tail):
            return ("S3", k, len(tail))
    raise ValueError(f"word outside the invariant: {word!r}")


def _eval(expr, u, v):
    c, cu, cv = expr
    return c + cu * u + cv * v


def table_mismatches(system, rows=None, grid=6):
    """Word-step every row's pre state on a grid x grid cone-point
    grid and compare with the row's post state (both canonicalized
    through parse_word). Returns the list of mismatching (label, u,
    v); empty = table exact."""
    default_rows, X, m, prod = SYSTEMS[system]
    if rows is None:
        rows = default_rows
    bad = []
    for label, pre, post in rows:
        (ps, pi, pj), (qs, qi, qj) = pre, post
        for u in range(grid):
            for v in range(grid):
                w = state_word(system, ps, _eval(pi, u, v),
                               _eval(pj, u, v))
                want = state_word(system, qs, _eval(qi, u, v),
                                  _eval(qj, u, v))
                got = step(w, prod)
                if (got is None or want == "" or
                        parse_word(system, got)
                        != parse_word(system, want)):
                    bad.append((label, u, v))
    return bad


# ------------------------------------------------ cone encoding

def build_system(system, mod=None):
    """Constraint system for: some measure mu(S, i, j) =
    alpha[S, i mod M] + beta[S, i mod M] * i + gamma[S, i mod M] * j
    (M = mod; plain affine when mod is None) with all coefficients
    >= 0 decreases by >= 1 at every table row of `system`.

    Returns (cons, names): cons a list of (label, coeffs, rhs)
    meaning coeffs . x >= rhs, names the variable names. x >= 0 is
    structural (the canonicity cone) and NOT emitted as rows.

    Encoding: over the integer cone (u, v) >= 0, an affine form is
    nonnegative iff its u-coefficient, v-coefficient, and corner
    value all are; when the a-count residue varies with u (odd
    u-coefficient vs the modulus), u = M t + off splits the row into
    M exact sub-rows with fixed pre/post residues, t >= 0 ranging
    over the same cone. Sub-rows are labelled by the PRE state's
    i-residue. Slope conditions whose coefficient vector is
    identically zero are omitted."""
    rows, X, m, prod = SYSTEMS[system]
    keys = [(s, r) for s in ("S1", "S2", "S3")
            for r in (range(mod) if mod else (None,))]
    names = []
    vidx = {}
    for key in keys:
        for c in ("alpha", "beta", "gamma"):
            tag = "" if key[1] is None else f",i%{mod}={key[1]}"
            vidx[(key, c)] = len(names)
            names.append(f"{c}[{key[0]}{tag}]")
    nv = len(names)

    def mu_parts(shape, i_expr, j_expr, res, sign):
        """sign * mu(shape, i_expr, j_expr) as (corner, u, v)
        coefficient vectors on the measure variables."""
        key = (shape, res)
        parts = [[ZERO] * nv for _ in range(3)]
        ci, cu, _ = i_expr
        cj, _, cv = j_expr
        parts[0][vidx[(key, "alpha")]] += sign
        parts[0][vidx[(key, "beta")]] += sign * ci
        parts[0][vidx[(key, "gamma")]] += sign * cj
        parts[1][vidx[(key, "beta")]] += sign * cu
        parts[2][vidx[(key, "gamma")]] += sign * cv
        return parts

    cons = []
    for label, pre, post in rows:
        (ps, pi, pj), (qs, qi, qj) = pre, post
        offs = range(mod) if mod and (pi[1] or qi[1]) else (None,)
        for off in offs:
            spi, sqi, sub = pi, qi, label
            if off is not None:
                spi = (pi[0] + pi[1] * off, mod * pi[1], 0)
                sqi = (qi[0] + qi[1] * off, mod * qi[1], 0)
                sub = f"{label} [i%{mod}={spi[0] % mod}]"
            p_res = (spi[0] % mod) if mod else None
            q_res = (sqi[0] % mod) if mod else None
            plus = mu_parts(ps, spi, pj, p_res, ONE)
            minus = mu_parts(qs, sqi, qj, q_res, -ONE)
            diff = [[a + b for a, b in zip(x, y)]
                    for x, y in zip(plus, minus)]
            cons.append((f"{sub} :: corner", diff[0], ONE))
            if any(diff[1]):
                cons.append((f"{sub} :: u-slope", diff[1], ZERO))
            if any(diff[2]):
                cons.append((f"{sub} :: v-slope", diff[2], ZERO))
    return cons, names


# ------------------------------------------------ exact simplex

def solve(cons, nvars):
    """Exact feasibility of {coeffs . x >= rhs for all rows,
    x >= 0} over Q: Phase-I simplex, Bland's rule (terminating).
    Returns (True, witness) or (False, None)."""
    rows = []
    for _, cs, r in cons:
        cs = list(cs)
        if r < 0:
            cs, r, slack = [-c for c in cs], -r, ONE
        else:
            slack = -ONE
        rows.append((cs, slack, r))
    m = len(rows)
    ncols = nvars + 2 * m + 1
    tab = []
    for k, (cs, slack, r) in enumerate(rows):
        row = [ZERO] * ncols
        row[:nvars] = cs
        row[nvars + k] = slack
        row[nvars + m + k] = ONE
        row[-1] = r
        tab.append(row)
    basis = [nvars + m + k for k in range(m)]
    obj = [ZERO] * ncols
    for k in range(m):
        obj = [o - t for o, t in zip(obj, tab[k])]
    while True:
        enter = next((c for c in range(nvars + m) if obj[c] < 0),
                     None)
        if enter is None:
            break
        leave, best = None, None
        for k in range(m):
            if tab[k][enter] > 0:
                ratio = tab[k][-1] / tab[k][enter]
                if (best is None or ratio < best
                        or (ratio == best and leave is not None
                            and basis[k] < basis[leave])):
                    leave, best = k, ratio
        if leave is None:
            break
        piv = tab[leave][enter]
        tab[leave] = [c / piv for c in tab[leave]]
        for k in range(m):
            if k != leave and tab[k][enter] != 0:
                f = tab[k][enter]
                tab[k] = [a - f * b
                          for a, b in zip(tab[k], tab[leave])]
        if obj[enter] != 0:
            f = obj[enter]
            obj = [a - f * b for a, b in zip(obj, tab[leave])]
        basis[leave] = enter
    if -obj[-1] != 0:
        return False, None
    x = [ZERO] * nvars
    for k, b in enumerate(basis):
        if b < nvars:
            x[b] = tab[k][-1]
    return True, x


def satisfies(cons, point):
    """Exact row-by-row check of coeffs . point >= rhs, point >= 0."""
    if any(x < 0 for x in point):
        return False
    return all(sum(c * x for c, x in zip(cs, point)) >= r
               for _, cs, r in cons)


def farkas_dual(cons, nvars):
    """For infeasible {A x >= b, x >= 0}: y >= 0 with y^T A <= 0
    componentwise and y^T b >= 1, found by the same exact simplex on
    the dual feasibility system. Returns y or None (None = the
    primal is feasible, by LP duality over Q)."""
    m = len(cons)
    dual = [(f"col{j}", [-cons[k][1][j] for k in range(m)], ZERO)
            for j in range(nvars)]
    dual.append(("norm", [cons[k][2] for k in range(m)], ONE))
    ok, y = solve(dual, m)
    return y if ok else None


def verify_dual(cons, y):
    """Independent exact check of the Farkas conditions; True iff y
    certifies infeasibility of {A x >= b, x >= 0}."""
    m = len(cons)
    if y is None or len(y) != m or any(yk < 0 for yk in y):
        return False
    nvars = len(cons[0][1])
    for j in range(nvars):
        if sum(y[k] * cons[k][1][j] for k in range(m)) > 0:
            return False
    return sum(y[k] * cons[k][2] for k in range(m)) > 0


def minimal_core(cons, nvars):
    """Deletion filter: drop each constraint whose removal keeps the
    system infeasible (one pass, in order); the result is a minimal
    — not necessarily minimum-cardinality — infeasible core relative
    to the cone x >= 0."""
    core = list(cons)
    k = 0
    while k < len(core):
        trial = core[:k] + core[k + 1:]
        if solve(trial, nvars)[0]:
            k += 1
        else:
            core = trial
    return core
