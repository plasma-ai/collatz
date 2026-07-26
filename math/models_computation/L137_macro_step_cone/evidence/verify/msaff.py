"""Independent MS-Aff(M, M') encoder for L137 verification.

Derived from the L137 statement text alone (before reading author
evidence code). States are normalized to (shape, i, j) with i the
a-count and j the pair-count. A member of MS-Aff(M, M') is

    Phi(S, i, j) = alpha[S, i mod M, j mod M']
                 + beta[S, i mod M, j mod M'] * i
                 + gamma[S, i mod M, j mod M'] * j

with (V) Phi >= 0 on every canonical state, (W) non-increase at weak
rows, (S) strict decrease at strict rows. The encoded normal form
(exactness clause of the statement): all coefficients >= 0 (variable
bounds), and per (sub-)row the decrease delta(t, s) = d0 + dt t + ds s
over the exactly-split residue sub-cone satisfies dt >= 0, ds >= 0,
d0 >= margin (1 strict, 0 weak).

Row parametrizations (guards as exact cones, my own derivation):
    pre i = i0 + iu*u   (u >= 0), pre j = j0 + jv*v   (v >= 0)
Post states are affine images (i + c or a constant; j + d or 0).
Sub-cone split: u = M t + a, v = M' s + b.
"""

from fractions import Fraction

from simplex import solve, check_farkas, check_point

F0 = Fraction(0)
F1 = Fraction(1)

# (name, strict, pre_shape,
#  (i0, iu), (j0, jv),
#  post_shape, post_i, post_j)
# post_i / post_j: ('rel', c) meaning pre + c, or ('fix', c) meaning c.
ROWS_D = [
    ("T1", False, "S1", (3, 1), (0, 1), "S1", ("rel", -2), ("rel", 1)),
    ("T2", False, "S1", (2, 0), (0, 1), "S2", ("fix", 0), ("rel", 1)),
    ("T3", False, "S1", (1, 0), (1, 1), "S3", ("fix", 0), ("rel", 0)),
    ("T4", False, "S2", (0, 1), (2, 1), "S2", ("rel", 1), ("rel", -1)),
    ("T5", True, "S2", (0, 1), (1, 0), "S1", ("rel", 1), ("fix", 0)),
    ("T6", False, "S3", (0, 1), (1, 1), "S3", ("rel", 3), ("rel", -1)),
    ("T7", True, "S3", (1, 1), (0, 0), "S1", ("rel", 2), ("fix", 0)),
]

ROWS_DP = [
    ("T1'", False, "S1", (3, 1), (0, 1), "S1", ("rel", -2), ("rel", 1)),
    ("T2'", False, "S1", (2, 0), (0, 1), "S2", ("fix", 0), ("rel", 1)),
    ("T3'", False, "S1", (1, 0), (1, 1), "S3", ("fix", 0), ("rel", 0)),
    ("T4'", False, "S2", (0, 1), (2, 1), "S2", ("rel", 3), ("rel", -1)),
    ("T5'", True, "S2", (0, 1), (1, 0), "S1", ("rel", 3), ("fix", 0)),
    ("T6'", False, "S3", (0, 1), (1, 1), "S3", ("rel", 1), ("rel", -1)),
    ("T7'", True, "S3", (1, 1), (0, 0), "S1", ("rel", 0), ("fix", 0)),
]

SHAPES = ("S1", "S2", "S3")
KINDS = ("alpha", "beta", "gamma")


def var_index(M, Mp):
    """Map (kind, shape, r, r') -> column index; returns (idx, nvars)."""
    idx = {}
    k = 0
    for kind in KINDS:
        for S in SHAPES:
            for r in range(M):
                for rp in range(Mp):
                    idx[(kind, S, r, rp)] = k
                    k += 1
    return idx, k


def phi_form(idx, M, Mp, S, i_const, i_step, j_const, j_step, n):
    """Linear form (length-n coeff vector) for Phi at the symbolic state
    (S, i_const + i_step * t, j_const + j_step * s), where the key
    residues are those of the corner (constant on the sub-cone).
    Returns (corner_vec, t_vec, s_vec)."""
    r = i_const % M
    rp = j_const % Mp
    a = idx[("alpha", S, r, rp)]
    bvar = idx[("beta", S, r, rp)]
    g = idx[("gamma", S, r, rp)]
    corner = [F0] * n
    corner[a] += F1
    corner[bvar] += Fraction(i_const)
    corner[g] += Fraction(j_const)
    tv = [F0] * n
    if i_step:
        tv[bvar] += Fraction(i_step)
    sv = [F0] * n
    if j_step:
        sv[g] += Fraction(j_step)
    return corner, tv, sv


def encode(rows, M, Mp):
    """Build the cone system {A x >= b, x >= 0} for MS-Aff(M, M').

    Returns (A, b, idx, n, labels)."""
    idx, n = var_index(M, Mp)
    A, b, labels = [], [], []
    for (name, strict, Spre, (i0, iu), (j0, jv), Spost, pi, pj) in rows:
        margin = F1 if strict else F0
        u_offsets = range(M) if iu else [0]
        v_offsets = range(Mp) if jv else [0]
        for a_off in u_offsets:
            for b_off in v_offsets:
                # corner values of pre i, j on this sub-cone
                ic = i0 + iu * a_off
                jc = j0 + jv * b_off
                # steps per unit t / s
                istep = iu * (M if iu else 0)
                jstep = jv * (Mp if jv else 0)
                # post corner + steps
                if pi[0] == "rel":
                    pic, pistep = ic + pi[1], istep
                else:
                    pic, pistep = pi[1], 0
                if pj[0] == "rel":
                    pjc, pjstep = jc + pj[1], jstep
                else:
                    pjc, pjstep = pj[1], 0
                pre_c, pre_t, pre_s = phi_form(idx, M, Mp, Spre, ic, istep, jc, jstep, n)
                post_c, post_t, post_s = phi_form(
                    idx, M, Mp, Spost, pic, pistep, pjc, pjstep, n
                )
                corner = [x - y for x, y in zip(pre_c, post_c)]
                tvec = [x - y for x, y in zip(pre_t, post_t)]
                svec = [x - y for x, y in zip(pre_s, post_s)]
                A.append(corner)
                b.append(margin)
                labels.append(f"{name}[u%{M}={a_off},v%{Mp}={b_off}]:corner")
                if iu:
                    A.append(tvec)
                    b.append(F0)
                    labels.append(f"{name}[u%{M}={a_off},v%{Mp}={b_off}]:t")
                if jv:
                    A.append(svec)
                    b.append(F0)
                    labels.append(f"{name}[u%{M}={a_off},v%{Mp}={b_off}]:s")
    return A, b, idx, n, labels


def decide_cell(rows, M, Mp):
    """Decide one grid cell. Returns (verdict, witness, checked) where
    verdict is 'SAT'/'UNSAT', witness the point or Farkas dual, and
    checked the independent exact re-verification result."""
    A, b, idx, n, labels = encode(rows, M, Mp)
    verdict, w = solve(A, b)
    if verdict == "SAT":
        return verdict, w, check_point(A, b, w)
    return verdict, w, check_farkas(A, b, w)


def phi_value(x, idx, M, Mp, S, i, j):
    """Evaluate Phi at a concrete state under assignment x."""
    r, rp = i % M, j % Mp
    return (
        x[idx[("alpha", S, r, rp)]]
        + x[idx[("beta", S, r, rp)]] * i
        + x[idx[("gamma", S, r, rp)]] * j
    )


def brute_check_member(x, idx, M, Mp, rows, imax, jmax, state_domain):
    """Exactness cross-validation (solution => member) on a finite box:
    for every canonical state in the box where a row applies, check
    (V) >= 0 and the (W)/(S) condition directly from the Phi formula.
    state_domain(S, i, j) -> bool filters canonical states.
    Returns list of violations."""
    bad = []
    for (name, strict, Spre, (i0, iu), (j0, jv), Spost, pi, pj) in rows:
        for i in range(0, imax + 1):
            for j in range(0, jmax + 1):
                # guard check via the parametrization
                if iu:
                    if i < i0:
                        continue
                elif i != i0:
                    continue
                if jv:
                    if j < j0:
                        continue
                elif j != j0:
                    continue
                if not state_domain(Spre, i, j):
                    continue
                ip = i + pi[1] if pi[0] == "rel" else pi[1]
                jp = j + pj[1] if pj[0] == "rel" else pj[1]
                pre = phi_value(x, idx, M, Mp, Spre, i, j)
                post = phi_value(x, idx, M, Mp, Spost, ip, jp)
                if pre < 0 or post < 0:
                    bad.append(f"(V) fails near {name} at ({i},{j})")
                d = pre - post
                if strict and d <= 0:
                    bad.append(f"(S) fails {name} at ({i},{j}): delta={d}")
                if not strict and d < 0:
                    bad.append(f"(W) fails {name} at ({i},{j}): delta={d}")
    return bad


def domain_D(S, i, j):
    """Canonical-state domain (D and D' share it in (shape,i,j) form)."""
    if S == "S1":
        return i >= 1 and j >= 0
    if S == "S2":
        return j >= 1 and i >= 0
    if S == "S3":
        return i >= 0 and j >= 0
    return False
