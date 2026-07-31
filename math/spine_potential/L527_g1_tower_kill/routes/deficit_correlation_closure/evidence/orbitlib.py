"""Shared exact-integer orbit machinery: anchors, pd, clearances,
compliant prefix, whole-history witness data.  Definitions carried from
L577/L578/the lead pages (shortcut T; depth a_k = v_2(x_k+1); score
B_k = 3 a_k - 2k; pd at k iff B_k = max_{j>=k} B_j; anchors = maximal odd
run starts; exit e = r + d; clearance Q_r = D3(x_e) = suffix-max of
(3 a_j - 2(j-e)) from j = e)."""

def v2(x):
    return (x & -x).bit_length() - 1 if x else 0

def orbit_scores(n, extra=6, max_steps=None):
    """Run shortcut orbit of n until the 1-2 cycle (plus `extra` steps),
    return (values? no -- too big; we return) list a of depths and the clock
    at which 1 was first reached.  For huge seeds pass max_steps to cap."""
    a = []
    x = n
    steps = 0
    seen_one_at = None
    while True:
        a.append(v2(x + 1))
        if x == 1 and seen_one_at is None:
            seen_one_at = steps
        if seen_one_at is not None and steps >= seen_one_at + extra:
            break
        if max_steps is not None and steps >= max_steps:
            return a, None  # did not converge within cap
        x = (3 * x + 1) // 2 if x & 1 else x // 2
        steps += 1
    return a, seen_one_at

def analyze(n, V=None, max_steps=None):
    """Full pd-anchor analysis of odd seed n.  Returns dict with:
    anchors: list of (clock r, depth d, exit e, is_pd, Q);
    pd_list: the pd anchors in clock order with Q;
    compliant prefix length at threshold V, post-tape counts."""
    a, one_at = orbit_scores(n, max_steps=max_steps)
    if one_at is None:
        raise RuntimeError("orbit cap hit")
    T = len(a)
    B = [3 * a[k] - 2 * k for k in range(T)]
    # suffix max of B; exact because past the 1-2 cycle B strictly decreases
    sufmax = [0] * T
    m = -10**18
    for k in range(T - 1, -1, -1):
        m = max(m, B[k])
        sufmax[k] = m
    # anchors
    anchors = []
    for r in range(T):
        if a[r] >= 1 and (r == 0 or a[r - 1] == 0):
            d = a[r]
            e = r + d
            if e >= T:
                continue
            is_pd = (B[r] == sufmax[r])
            Q = sufmax[e] + 2 * e if e < T else None  # D3(x_e); >= 0 by defn? keep raw
            Q = max(0, Q)
            anchors.append(dict(r=r, d=d, e=e, pd=is_pd, Q=Q))
    pd_list = [A for A in anchors if A["pd"]]
    out = dict(n=n, bits=n.bit_length(), anchors=anchors, pd_list=pd_list,
               conv_clock=one_at)
    if V is not None:
        cp = 0
        for A in pd_list:
            if A["Q"] > V:
                cp += 1
            else:
                break
        out["compliant_prefix"] = cp
        beta = n.bit_length()
        out["post_tape_in_prefix"] = sum(
            1 for A in pd_list[:cp] if A["r"] >= beta)
        out["pre_tape_in_prefix"] = cp - out["post_tape_in_prefix"]
    return out
