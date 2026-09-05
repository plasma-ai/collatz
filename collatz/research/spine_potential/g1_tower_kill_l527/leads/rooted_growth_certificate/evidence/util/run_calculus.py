"""CONVERGE 72.4 -- the run-sequence calculus, tested against exact orbits.

Candidate reformulation.  Let the orbit's maximal odd runs be
(rho_1, Delta_1), (rho_2, Delta_2), ... in clock order: run i starts at clock
rho_i (an anchor) and has depth Delta_i = v2(x_{rho_i}+1), so its even exit is
at clock rho_i + Delta_i, and the gap to the next run is
g_i = rho_{i+1} - rho_i - Delta_i >= 1.

Write N_i = D3(x_{rho_i}) and Q_i = the anchor's clearance = D3(x_{rho_i+Delta_i}).
Since d(x_j) = 0 at every even clock, only run-starts contribute to the
suffix maximum, and inside a run the depth falls by 1 per clock while the
discount grows by 2, so the run's own maximum is at its start.  Hence

    (R1)  Q_i = max(0, N_{i+1} - 2 g_i)
    (R2)  N_i = max(3 Delta_i, Q_i - 2 Delta_i)
    (R3)  x_{rho_i} is pd  <=>  Q_i <= 5 Delta_i
    (R4)  the anchor is harmless at threshold V  <=>  Q_i > min(5 Delta_i, V)
          (either non-pd, so not in the pd list at all, or compliant)

(R3) is (R2) read backwards: pd means N_i = 3 Delta_i, i.e. Q_i - 2 Delta_i
<= 3 Delta_i.  This script checks (R1)-(R4) against exact integer orbits: it
recomputes every anchor's D3, clearance, and pd flag from the run-length
sequence alone and compares with the exact D3 field.
"""

import sys


def v2(m):
    return (m & -m).bit_length() - 1


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(n):
    xs = [n]
    while xs[-1] != 1:
        xs.append(T(xs[-1]))
    return xs


def d3_exact(xs):
    d3 = [0] * len(xs)
    d3[-1] = 3
    for j in range(len(xs) - 2, -1, -1):
        d3[j] = max(3 * v2(xs[j] + 1), d3[j + 1] - 2)
    return d3


def runs_of(xs):
    """Maximal odd runs as (start clock, depth)."""
    out = []
    for r, x in enumerate(xs):
        if x & 1 and (r == 0 or xs[r - 1] % 2 == 0):
            out.append((r, v2(x + 1)))
    return out


def from_calculus(rs, tail_N):
    """Apply (R1),(R2) backward over the run list; tail_N seeds the last run."""
    Q = [None] * len(rs)
    N = [None] * len(rs)
    nxt = tail_N
    for i in range(len(rs) - 1, -1, -1):
        rho, delta = rs[i]
        if i == len(rs) - 1:
            g = None
            Q[i] = tail_N              # supplied, not derived
        else:
            g = rs[i + 1][0] - rho - delta
            Q[i] = max(0, nxt - 2 * g)
        N[i] = max(3 * delta, Q[i] - 2 * delta)
        nxt = N[i]
    return Q, N


def check(n, label, V_list):
    xs = orbit(n)
    d3 = d3_exact(xs)
    rs = runs_of(xs)
    # the last run's clearance is read from the exact field (it is the tail
    # boundary); everything before it must come out of the recursion alone
    rho_last, delta_last = rs[-1]
    tail = d3[rho_last + delta_last] if rho_last + delta_last < len(xs) else 0
    Q, N = from_calculus(rs, tail)
    bad = 0
    for i, (rho, delta) in enumerate(rs):
        e = rho + delta
        q_exact = d3[e] if e < len(xs) else None
        pd_exact = d3[rho] == 3 * delta
        pd_calc = Q[i] <= 5 * delta
        n_ok = N[i] == d3[rho]
        q_ok = q_exact is None or Q[i] == q_exact
        if not (n_ok and q_ok and pd_calc == pd_exact):
            bad += 1
            print(f"   MISMATCH run {i} at clock {rho} depth {delta}: "
                  f"calc(Q,N,pd)=({Q[i]},{N[i]},{pd_calc}) "
                  f"exact(Q,N,pd)=({q_exact},{d3[rho]},{pd_exact})")
    print(f"{label}: n={n} bits={n.bit_length()} runs={len(rs)} "
          f"mismatches={bad}")
    if bad == 0:
        print(f"   (R1)-(R3) reproduce every clearance, every D3 at every "
              f"anchor, and every pd flag over all {len(rs)} runs")
    # (R4): the compliant prefix from the calculus alone
    for V in V_list:
        pref, post = [], []
        for i, (rho, delta) in enumerate(rs):
            if not (Q[i] <= 5 * delta):        # non-pd -> not in the pd list
                continue
            if Q[i] <= V:
                break
            pref.append((rho, delta, Q[i]))
            if rho >= n.bit_length():
                post.append((rho, delta, Q[i]))
        print(f"   V={V:>3}: calculus prefix={pref}  post-tape={len(post)}"
              f"{'  -> WITNESS' if len(post) >= 2 else ''}")
    return bad


def main():
    bad = 0
    print("=" * 74)
    print("(R1)-(R4) against exact integer orbits")
    print("=" * 74)
    bad += check(116243230214582271, "A1 (V=26 witness)", [26, 27])
    bad += check(1023186548584017913, "filed n_25", [25, 26])
    bad += check(30877535909344329, "filed n_24", [24, 25])
    # a spread of unrelated integers: the calculus must hold identically
    print()
    print("controls (unrelated integers, same code):")
    for n in (27, 703, 10087, 123456789, 2 ** 61 - 1, 6631675, 999999999999):
        bad += check(n, f"  n={n}", [])
    print()
    print("RESULT:", "run-sequence calculus exact on every case"
          if bad == 0 else f"{bad} MISMATCHES")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
