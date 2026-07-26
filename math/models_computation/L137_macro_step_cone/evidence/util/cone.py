"""Claim-local cone machinery for L137 (macro-step cone).

The class MS-Aff(M, M') consists of maps Phi(S, i, j) =
alpha[k] + beta[k] * i + gamma[k] * j with rational coefficients
keyed on k = (S, i mod M, j mod M'), nonnegative on every canonical
state, non-increasing at weak rows T1, T2, T3, T4, T6 and strictly
decreasing at strict rows T5, T7 (the T1-T7 sub-row naming of L138).
This module regenerates the exact cone system whose satisfiability
over Q is equivalent to MS-Aff(M, M') being nonempty (L137's
exactness claim): margin 1 at strict corners, margin 0 at weak
corners, slope nonnegativity per sub-cone, and coefficient
nonnegativity (the normal form of L137's canonicity normalization).

Row tables carry each guard region as an exact cone parametrization
(i and j affine in cone variables u, v >= 0); when a key needs a
residue of a parameter that varies with u (or v), the cone is split
by the exact substitution u = M t + off (resp. v = M' s + off), a
bijection onto disjoint sub-cones on which both residues are
constants. No approximation enters anywhere.

The tables are validated against word-level 2-tag simulation before
use, and Farkas duals are checked with provenance against THIS
generator: for a stored system {A x >= b, x >= 0} and dual y, the
conditions y >= 0, y^T A <= 0, y^T b > 0 imply infeasibility (any
feasible x >= 0 would give 0 < y^T b <= y^T A x <= 0).

Exact integer/Fraction arithmetic; no floats, no randomness.
"""

import json
from fractions import Fraction

D_PRODUCTIONS = {'a': 'bc', 'b': 'a', 'c': 'aaa'}
DP_PRODUCTIONS = {'a': 'cb', 'b': 'a', 'c': 'aaa'}

STRICT_MARKERS = ('T5', 'T7')

# Guard-region parametrization: each expression is a triple
# (const, u-coeff, v-coeff) over cone variables u, v >= 0, giving
# the i-value (i-exprs use only u) and j-value (j-exprs use only v)
# of the pre and post states.  Rows re-derived from the tag rule on
# the canonical parses; validated against word simulation below.

D_ROWS = [
    ("D.T1: S1(i,j) i>=3 -> S1(i-2,j+1)   [i=u+3, j=v]",
     ("S1", (3, 1, 0), (0, 0, 1)), ("S1", (1, 1, 0), (1, 0, 1))),
    ("D.T2: S1(2,j) -> S2(j+1,0)          [j=v]",
     ("S1", (2, 0, 0), (0, 0, 1)), ("S2", (0, 0, 0), (1, 0, 1))),
    ("D.T3: S1(1,j) j>=1 -> S3(j,0)       [j=v+1]",
     ("S1", (1, 0, 0), (1, 0, 1)), ("S3", (0, 0, 0), (1, 0, 1))),
    ("D.T4: S2(j,i) j>=2 -> S2(j-1,i+1)   [j=v+2, i=u]",
     ("S2", (0, 1, 0), (2, 0, 1)), ("S2", (1, 1, 0), (1, 0, 1))),
    ("D.T5: S2(1,i) -> S1(i+1,0)          [i=u]",
     ("S2", (0, 1, 0), (1, 0, 0)), ("S1", (1, 1, 0), (0, 0, 0))),
    ("D.T6: S3(j,i) j>=1 -> S3(j-1,i+3)   [j=v+1, i=u]",
     ("S3", (0, 1, 0), (1, 0, 1)), ("S3", (3, 1, 0), (0, 0, 1))),
    ("D.T7: S3(0,i) i>=1 -> S1(i+2,0)     [i=u+1]",
     ("S3", (1, 1, 0), (0, 0, 0)), ("S1", (3, 1, 0), (0, 0, 0))),
]

DP_ROWS = [
    ("D'.T1: S1(i,j) i>=3 -> S1(i-2,j+1)  [i=u+3, j=v]",
     ("S1", (3, 1, 0), (0, 0, 1)), ("S1", (1, 1, 0), (1, 0, 1))),
    ("D'.T2: S1(2,j) -> S2(j+1,0)         [j=v]",
     ("S1", (2, 0, 0), (0, 0, 1)), ("S2", (0, 0, 0), (1, 0, 1))),
    ("D'.T3: S1(1,j) j>=1 -> S3(j,0)      [j=v+1]",
     ("S1", (1, 0, 0), (1, 0, 1)), ("S3", (0, 0, 0), (1, 0, 1))),
    ("D'.T4: S2(j,i) j>=2 -> S2(j-1,i+3)  [j=v+2, i=u]",
     ("S2", (0, 1, 0), (2, 0, 1)), ("S2", (3, 1, 0), (1, 0, 1))),
    ("D'.T5: S2(1,i) -> S1(i+3,0)         [i=u]",
     ("S2", (0, 1, 0), (1, 0, 0)), ("S1", (3, 1, 0), (0, 0, 0))),
    ("D'.T6: S3(j,i) j>=1 -> S3(j-1,i+1)  [j=v+1, i=u]",
     ("S3", (0, 1, 0), (1, 0, 1)), ("S3", (1, 1, 0), (0, 0, 1))),
    ("D'.T7: S3(0,i) i>=1 -> S1(i,0)      [i=u+1]",
     ("S3", (1, 1, 0), (0, 0, 0)), ("S1", (1, 1, 0), (0, 0, 0))),
]

SYSTEMS = {
    "D": {"rows": D_ROWS, "productions": D_PRODUCTIONS,
          "X": "bc", "m": "c"},
    "Dprime": {"rows": DP_ROWS, "productions": DP_PRODUCTIONS,
               "X": "cb", "m": "b"},
}

# Grid modes: (label, i-modulus or None, j-modulus or None).  The
# j%16 pair is NOT in the LP-decided set (decided by theorem via
# L139 Corollary S through L138); LP_MODES is the 15-mode set whose
# 30 cells carry Farkas duals.
ALL_MODES = [
    ("affine", None, None),
    ("i%2", 2, None), ("i%3", 3, None), ("i%4", 4, None),
    ("i%6", 6, None), ("i%8", 8, None), ("i%12", 12, None),
    ("i%16", 16, None),
    ("j%2", None, 2), ("j%3", None, 3), ("j%4", None, 4),
    ("j%6", None, 6), ("j%8", None, 8), ("j%12", None, 12),
    ("j%16", None, 16),
    ("i%2,j%2", 2, 2),
]
LP_MODES = [m for m in ALL_MODES if m[0] != "j%16"]
FAST_LABELS = ("affine", "i%2", "j%2", "i%2,j%2")


def is_strict(row_name):
    return any(m in row_name for m in STRICT_MARKERS)


# ---------------------------------------------- word/state layer

def word_step(word, productions):
    """One 2-tag step (deletion number 2); None when halted."""
    if len(word) < 2:
        return None
    return word[2:] + productions[word[0]]


def state_word(sys_name, shape, i, j):
    """The canonical word of state (shape, i, j)."""
    X, m = SYSTEMS[sys_name]["X"], SYSTEMS[sys_name]["m"]
    if shape == "S1":
        return "a" * i + X * j
    if shape == "S2":
        return X * j + "a" * i
    return m + X * j + "a" * i


def state_step(sys_name, shape, i, j):
    """One canonical-table step: (row_label, shape', i', j') or None
    when halted, evaluated from the row tables (guard = the cone
    parametrization is solvable with u, v >= 0)."""
    for label, (ps, pi, pj), (qs, qi, qj) in SYSTEMS[sys_name]["rows"]:
        if ps != shape:
            continue
        # solve i = pi(u), j = pj(v) for integer u, v >= 0
        ci, cu, _ = pi
        dj, _, dv = pj
        if cu:
            if (i - ci) % cu or (i - ci) // cu < 0:
                continue
            u = (i - ci) // cu
        else:
            if i != ci:
                continue
            u = 0
        if dv:
            if (j - dj) % dv or (j - dj) // dv < 0:
                continue
            v = (j - dj) // dv
        else:
            if j != dj:
                continue
            v = 0
        def ev(expr):
            c, a, b = expr
            return c + a * u + b * v
        return (label, qs, ev(qi), ev(qj))
    return None


def validate_tables(sys_name, i_range=25, j_range=25):
    """Every row application on a grid of cone points agrees with
    word-level 2-tag simulation, and every canonical state on the
    grid either steps by exactly one row or is halted (the halted
    words: S1(1, 0) = 'a', S3(0, 0) = the marker alone, plus the
    S1/S2 j = 0 or i = 0 aliases resolved canonically).  Exact."""
    prods = SYSTEMS[sys_name]["productions"]
    checked = 0
    for shape in ("S1", "S2", "S3"):
        for i in range(0, i_range):
            for j in range(0, j_range):
                # canonical representatives only: S1(i>=1, j>=0),
                # S2(j>=1, i>=0), S3(j>=0, i>=0)
                if shape == "S1" and i < 1:
                    continue
                if shape == "S2" and j < 1:
                    continue
                w = state_word(sys_name, shape, i, j)
                nxt = state_step(sys_name, shape, i, j)
                wn = word_step(w, prods)
                if nxt is None:
                    assert wn is None or wn == "", (
                        f"{sys_name} {shape}({i},{j}): table halts, "
                        f"word steps to {wn!r}")
                    continue
                _, qs, qi, qj = nxt
                assert wn == state_word(sys_name, qs, qi, qj), (
                    f"{sys_name} {shape}({i},{j}): table -> "
                    f"{qs}({qi},{qj}) but word -> {wn!r}")
                checked += 1
    return checked


# ---------------------------------------------- the cone system

def measure_vars(imod, jmod):
    """Keys (shape, i-residue or None, j-residue or None) and the
    variable index map shared by the generator and the checker."""
    keys = []
    for s in ("S1", "S2", "S3"):
        for ik in (range(imod) if imod else (None,)):
            for jk in (range(jmod) if jmod else (None,)):
                keys.append((s, ik, jk))
    vidx = {}
    names = []
    for key in keys:
        for c in ("alpha", "beta", "gamma"):
            tag_i = "" if key[1] is None else f",i%{imod}={key[1]}"
            tag_j = "" if key[2] is None else f",j%{jmod}={key[2]}"
            vidx[(key, c)] = len(names)
            names.append(f"{c}[{key[0]}{tag_i}{tag_j}]")
    return keys, vidx, names


def gen_constraints(rows, imod, jmod):
    """The exact MS cone system {A x >= b, x >= 0} as a list of
    (label, (coeff_row, rhs)): per (sub-)row a corner constraint
    with margin 1 (strict T5/T7) or 0 (weak), u/v slope constraints
    when the slope is a nonzero form, and explicit coefficient
    nonnegativity rows.  Sub-cone splits are the exact substitutions
    u = imod*t + off, v = jmod*s + off; the key residue of
    c + cu(Mt + off) mod M is (c + cu*off) mod M, independent of t."""
    keys, vidx, names = measure_vars(imod, jmod)
    nv = len(names)

    def mu_coeffs(shape, i_expr, j_expr, ikey, jkey, sign):
        key = (shape, ikey, jkey)
        out = [[Fraction(0)] * nv for _ in range(3)]
        ci, cu, cv = i_expr
        dj, du, dv = j_expr
        out[0][vidx[(key, "alpha")]] += sign
        out[0][vidx[(key, "beta")]] += sign * ci
        out[0][vidx[(key, "gamma")]] += sign * dj
        out[1][vidx[(key, "beta")]] += sign * cu
        out[1][vidx[(key, "gamma")]] += sign * du
        out[2][vidx[(key, "beta")]] += sign * cv
        out[2][vidx[(key, "gamma")]] += sign * dv
        return out

    cons = []
    for row_name, pre, post in rows:
        margin = Fraction(1) if is_strict(row_name) else Fraction(0)
        (ps, pi, pj), (qs, qi, qj) = pre, post
        assert pi[2] == 0 and qi[2] == 0, row_name
        assert pj[1] == 0 and qj[1] == 0, row_name
        u_offs = range(imod) if imod and (pi[1] or qi[1]) else (None,)
        v_offs = range(jmod) if jmod and (pj[2] or qj[2]) else (None,)
        for uo in u_offs:
            for vo in v_offs:
                spi, sqi, spj, sqj = pi, qi, pj, qj
                lab = row_name
                if uo is not None:
                    def usub(expr, uo=uo):
                        c, cu, cv = expr
                        return (c + cu * uo, imod * cu, cv)
                    spi, sqi = usub(pi), usub(qi)
                    lab += f" [u%{imod}={uo}]"
                if vo is not None:
                    def vsub(expr, vo=vo):
                        c, cu, cv = expr
                        return (c + cv * vo, cu, jmod * cv)
                    spj, sqj = vsub(pj), vsub(qj)
                    lab += f" [v%{jmod}={vo}]"
                p_ik = (spi[0] % imod) if imod else None
                q_ik = (sqi[0] % imod) if imod else None
                p_jk = (spj[0] % jmod) if jmod else None
                q_jk = (sqj[0] % jmod) if jmod else None
                plus = mu_coeffs(ps, spi, spj, p_ik, p_jk, Fraction(1))
                minus = mu_coeffs(qs, sqi, sqj, q_ik, q_jk,
                                  Fraction(-1))
                parts = [[a + b for a, b in zip(x, y)]
                         for x, y in zip(plus, minus)]
                cons.append((f"{lab} :: corner", (parts[0], margin)))
                if any(parts[1]):
                    cons.append((f"{lab} :: u-slope",
                                 (parts[1], Fraction(0))))
                if any(parts[2]):
                    cons.append((f"{lab} :: v-slope",
                                 (parts[2], Fraction(0))))
    for key in keys:
        for c in ("alpha", "beta", "gamma"):
            e = [Fraction(0)] * nv
            e[vidx[(key, c)]] = Fraction(1)
            cons.append((f"wf: {names[vidx[(key, c)]]} >= 0",
                         (e, Fraction(0))))
    return cons, names


# ---------------------------------------------- dual verification

def check_cert(cert, expect_system=None, expect_mode=None):
    """Full certificate check: provenance (the stored rows are
    EXACTLY what gen_constraints regenerates -- labels, coefficients,
    right-hand sides -- plus the weak/strict margin pattern
    structurally) and the three dual conditions.  Raises
    AssertionError with a reason on any failure; returns
    (system, mode_label, n_rows, n_vars, ytb) on success."""
    assert cert.get("class") == "MS", "not an MS certificate"
    sys_name, mode_label = cert["system"], cert["mode"]
    if expect_system is not None:
        assert sys_name == expect_system, "system mismatch"
    if expect_mode is not None:
        assert mode_label == expect_mode, "mode mismatch"
    mode = next(m for m in ALL_MODES if m[0] == mode_label)
    rows = SYSTEMS[sys_name]["rows"]
    cons, names = gen_constraints(rows, mode[1], mode[2])
    assert names == cert["var_names"], "variable names differ"
    assert len(cons) == len(cert["rows"]), "row count differs"
    A, b = [], []
    for (lab, (cs, r)), stored in zip(cons, cert["rows"]):
        assert lab == stored["label"], f"label mismatch: {lab}"
        got = [Fraction(x) for x in stored["coeffs"]]
        assert got == list(cs), f"coeffs mismatch on {lab}"
        assert Fraction(stored["rhs"]) == r, f"rhs mismatch on {lab}"
        if lab.endswith(":: corner"):
            want = Fraction(1) if is_strict(lab) else Fraction(0)
            assert r == want, f"margin pattern broken on {lab}"
        else:
            assert r == Fraction(0), f"nonzero rhs on {lab}"
        A.append(got)
        b.append(Fraction(stored["rhs"]))
    y = [Fraction(x) for x in cert["dual"]]
    assert len(y) == len(A) and all(v >= 0 for v in y), "y >= 0 fails"
    for jcol in range(len(names)):
        s = sum(y[k] * A[k][jcol] for k in range(len(A)))
        assert s <= 0, f"(y^T A)_{jcol} = {s} > 0 ({names[jcol]})"
    ytb = sum(y[k] * b[k] for k in range(len(A)))
    assert ytb > 0, f"y^T b = {ytb} <= 0"
    return sys_name, mode_label, len(A), len(names), ytb


def load_cert(path):
    with open(path) as fh:
        return json.load(fh)
