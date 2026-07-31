"""The seed-window dictionary's machine checks.

Four objects, all exact integer / Fraction arithmetic, stdlib only:

  (W)  the SEED-WINDOW dictionary: n_min(j) is the truncation of the word's
       2-adic seed nu; the ladder jump u_j and the DICT shift t_j are the
       seed's binary digits in the block-(j+1) window, t_j being exactly the
       digits in the ODD-RUN sub-window;
  (ZE) the closed form Z_j = (x^+_j + 1) 2^{-rho_j - d_{j+1}}, so Z reads the
       AUGMENTED endpoint, and its blindness set is the gap sub-window;
  (ND) the NT density bound: gap positions have upper density < 0.369069 on
       every NT word, so Z is blind to a strictly-less-than-37% digit set;
  (UD) the maximal-odd-run greedy trace: the rule d_{j+1} := v2(x_min + 1)
       forces t_j = 0 at every block, and the recorded outcome is a DEAD
       LEVER, not a witness -- it pins d_next = 1, drives rho_j to minus
       infinity, and produces the trivial cycle's word (1,1)^infinity, so
       DICT's unbounded-depth defect stays a failed estimate with no
       counterexample exhibited.
"""

from fractions import Fraction
import sys

FAILURES = []


def check(name, cond, detail=""):
    if not cond:
        FAILURES.append(f"{name}: {detail}")
    return cond


# --------------------------------------------------------------------------
# Block-word arithmetic (same definitions as cv_independent.py, from L647).
# --------------------------------------------------------------------------


def advance(state, d, g):
    """Extend the prefix by one block (d, g).  state = (D, N, c)."""
    D, N, c = state
    c = 3**d * c + 2**N * (3**d - 2**d)
    return (D + d, N + d + g, c)


def n_min(state):
    D, N, c = state
    return (-c * pow(3**D, -1, 2**N)) % 2**N or 2**N


def n_min_plus(state, d_next):
    D, N, c = state
    mod = 2 ** (N + d_next)
    return (-(c + 2**N) * pow(3**D, -1, mod)) % mod or mod


def endpoint(state, n):
    """MASTER endpoint x = (3^D n + c) / 2^N."""
    D, N, c = state
    num = 3**D * n + c
    assert num % 2**N == 0, "seed is not in the cylinder"
    return num // 2**N


def rho(state):
    """rho_j as an exact log-free comparison object: returns 2^{-rho_j}."""
    D, N, c = state
    return Fraction(2**N, 3**D)


A, B, C = (2, 1), (3, 1), (4, 2)


# --------------------------------------------------------------------------
# (W) + (ZE): the seed-window dictionary and the Z closed form.
# --------------------------------------------------------------------------


def window_report(blocks, label):
    """Walk a block word, checking (W) and (ZE) at every prefix."""
    state = (0, 0, 0)
    prev_n = None
    prev_state = None
    rows = []
    for (d, g) in blocks:
        if prev_state is not None:
            # DICT shift at the previous prefix, with THIS block's depth
            npl = n_min_plus(prev_state, d)
            t = (npl - prev_n) // 2 ** prev_state[1]
            state_new = advance(prev_state, d, g)
            n_new = n_min(state_new)
            # (W1) ladder jump in units of 2^{N_j}
            jump = n_new - prev_n
            check(f"W-jump-nonneg {label}", jump >= 0, f"jump={jump}")
            check(f"W-jump-mult {label}", jump % 2 ** prev_state[1] == 0,
                  f"jump={jump} not a multiple of 2^N")
            u = jump // 2 ** prev_state[1]
            # (W2) t is exactly the low d bits of u  ->  the ODD-RUN window
            check(f"W-t-is-low-bits {label}", t == u % 2**d,
                  f"t={t} u mod 2^d={u % 2**d}")
            # (W3) u fits in the full window [N_j, N_{j+1})
            check(f"W-u-range {label}", 0 <= u < 2 ** (d + g),
                  f"u={u} d+g={d+g}")
            s = u >> d
            check(f"W-s-range {label}", 0 <= s < 2**g, f"s={s} g={g}")
            # (ZE) Z_j = (x^+_j + 1) 2^{-rho_j - d}
            xp = endpoint(prev_state, npl)
            eps = rho(prev_state)                     # = 2^{-rho_j}
            G = (3 ** prev_state[0] * npl + prev_state[2] + 2 ** prev_state[1])
            mod = 2 ** (prev_state[1] + d)
            check(f"ZE-int {label}", G % mod == 0, "G not integral")
            Z = (G // mod) * eps
            check(f"ZE {label}", Z == Fraction(xp + 1) * eps / 2**d,
                  f"Z={Z} closed={Fraction(xp + 1) * eps / 2**d}")
            check(f"ZE-val {label}", (xp + 1) % 2**d == 0,
                  f"x^+ + 1 = {xp + 1} not divisible by 2^{d}")
            rows.append(dict(j=len(rows), d=d, g=g, t=t, u=u, s=s,
                             N=prev_state[1]))
            prev_state, prev_n = state_new, n_new
        else:
            prev_state = advance(state, d, g)
            prev_n = n_min(prev_state)
    return rows


def seed_truncation_check(blocks, label):
    """n_min(j) is the truncation of the word's 2-adic seed to N_j digits."""
    states = []
    st = (0, 0, 0)
    for (d, g) in blocks:
        st = advance(st, d, g)
        states.append(st)
    mins = [n_min(s) for s in states]
    deepest = mins[-1]
    for st, nm in zip(states[:-1], mins[:-1]):
        N = st[1]
        # the deepest minimum reduces to the shallower one mod 2^N
        red = deepest % 2**N or 2**N
        check(f"seed-trunc {label}", red == nm,
              f"N={N}: deepest mod 2^N = {red}, n_min = {nm}")
    return mins


# --------------------------------------------------------------------------
# (UD) the maximal-odd-run greedy word.
# --------------------------------------------------------------------------


def greedy_maximal_odd_run(steps, gap=1):
    """Build a word by always taking the LONGEST odd run the current minimum
    supports:  d_{j+1} := v2(x_min(j) + 1).  This forces t_j = 0 at every j.

    Returns the per-block trace.
    """
    st = None
    trace = []
    # seed the first block with d = 1, g = gap
    d, g = 1, gap
    st = advance((0, 0, 0), d, g)
    for j in range(steps):
        n = n_min(st)
        x = endpoint(st, n)
        v = ((x + 1) & -(x + 1)).bit_length() - 1      # v2(x+1)
        d_next = v
        if d_next < 1:
            trace.append(dict(j=j, stop="x_min even -- no odd run available"))
            break
        npl = n_min_plus(st, d_next)
        t = (npl - n) // 2 ** st[1]
        eps = rho(st)                                   # 2^{-rho_j}
        Phi = Fraction(x) * eps                         # = n + Gamma, exact
        Z = Fraction(x + 1) * eps / 2**d_next
        trace.append(dict(j=j, D=st[0], N=st[1], d_next=d_next, t=t,
                          n_min=n, x_min=x, Phi=Phi, Z=Z, eps=eps))
        st = advance(st, d_next, gap)
    return trace


def main():
    # ---- (W)/(ZE) on the live separator family and on a band word ---------
    for name, blocks in (
        ("sep-CACBCACB", [C, A, C, B, C, A, C, B, C, A, C, B]),
        ("sep-thue-morse", [x for i in range(12)
                            for x in (C, B if bin(i).count('1') % 2 else A)]),
        ("band-c2", [(1, 1), (2, 1), (1, 1), (2, 1), (1, 1), (2, 1),
                     (1, 1), (2, 1), (2, 1), (1, 1)]),
    ):
        rows = window_report(blocks, name)
        seed_truncation_check(blocks, name)
        nz = sum(1 for r in rows if r['t'] != 0)
        gapbits = sum(1 for r in rows if r['s'] != 0)
        print(f"[W/ZE {name}] prefixes={len(rows)} t!=0 at {nz} "
              f"gap-window nonzero at {gapbits}")
        # exhibit the exact decomposition on the first few
        for r in rows[:4]:
            print(f"    j={r['j']} N={r['N']} (d,g)=({r['d']},{r['g']}) "
                  f"u={r['u']} = t={r['t']} + 2^{r['d']}*s={r['s']}")

    # ---- (ND) the NT density bound ---------------------------------------
    # NT: rho_j = D_j log2 3 - N_j -> infinity, so N_j < D_j log2 3 eventually,
    # hence G_j/N_j < (log2 3 - 1)/log2 3 = 0.3690702...
    import math
    bound = (math.log2(3) - 1) / math.log2(3)
    print(f"[ND] gap-position density bound on any NT word: "
          f"G_j/N_j < {bound:.6f}")
    check("ND-value", abs(bound - 0.3690702464) < 1e-9, f"bound={bound}")
    # sanity: the separator family's own gap density
    for name, letters in (("all-A", [C, A]), ("all-B", [C, B])):
        D = sum(d for d, g in letters)
        N = sum(d + g for d, g in letters)
        print(f"    {name}: G/N = {(N - D)}/{N} = {(N - D) / N:.4f} "
              f"({'<' if (N - D) / N < bound else '>='} bound)")
        check(f"ND-{name}", (N - D) / N < bound, "separator exceeds the bound")

    # ---- (UD) the unbounded-depth witness ---------------------------------
    print()
    tr = greedy_maximal_odd_run(26, gap=1)
    print("[UD] maximal-odd-run greedy word (gap = 1 at every block):")
    print("      j    N  d_next  t      log2 Phi_j     log2 Z_j    log2(1/eps)=rho")
    for r in tr:
        if 'stop' in r:
            print(f"    STOP at j={r['j']}: {r['stop']}")
            break
        lphi = math.log2(float(r['Phi'])) if r['Phi'] > 0 else float('-inf')
        lz = math.log2(float(r['Z'])) if r['Z'] > 0 else float('-inf')
        lrho = -math.log2(float(r['eps']))
        print(f"    {r['j']:4d} {r['N']:4d} {r['d_next']:5d} {r['t']:3d}"
              f"   {lphi:12.4f} {lz:11.4f}   {lrho:10.4f}")
    live = [r for r in tr if 'stop' not in r]
    check("UD-t-zero", all(r['t'] == 0 for r in live),
          "the greedy rule failed to force t = 0")
    # RECORDED OUTCOME, not an assertion: the maximal-odd-run rule does NOT
    # produce an unbounded-depth witness.  It pins d_next = 1 at every block
    # and drives rho_j to MINUS infinity -- the word is (1,1)^infinity, the
    # trivial cycle's word, with seed nu = 1.  So this construction is a dead
    # lever for the unbounded-depth defect; the seed-window subsection's N5
    # obstruction is the line that replaced it.
    print(f"    [UD outcome] max d_next = {max(r['d_next'] for r in live)}, "
          f"rho_j at the last block = "
          f"{-math.log2(float(live[-1]['eps'])):.3f} (NT fails: rho -> -inf)")
    # the diagnostic that matters: does Phi run away while Z stays put?
    if len(live) >= 6:
        tail = live[-6:]
        phis = [float(r['Phi']) for r in tail]
        zs = [float(r['Z']) for r in tail]
        print(f"    tail Phi: {[f'{p:.3e}' for p in phis]}")
        print(f"    tail Z  : {[f'{z:.3e}' for z in zs]}")
        print(f"    tail rho: {[f'{-math.log2(float(r[chr(101)+chr(112)+chr(115)])):.2f}' for r in tail]}")

    print()
    if FAILURES:
        print(f"FAIL cv_attack: {len(FAILURES)} failures")
        for f in FAILURES[:20]:
            print("   " + f)
        return 1
    print("PASS cv_attack: (W) seed-window dictionary, (ZE) the Z closed form, "
          "(ND) the NT density bound, (UD) greedy-witness trace produced.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
