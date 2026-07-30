#!/usr/bin/env python3
"""Independent exact check of Candidate Lemma S2's two edges (RESOLVE 2.9).

Claim checked (S2, exact constants, as stated on s1_size_lemma.md and as
needed by the DE dossier's self-contained (S2) leg): for j >= 2,

    p_j - log2(q_j + q_{j+1}) - 103/100  <  log2|D_j|  <  p_j - log2 q_{j+1} - 3/100

with D_j = 2^{p_j} - 3^{q_j} on the standard ladder of log2 3.

Everything exact-integer: CF digits derived by integer power comparison on
log_A(B) states (no floats, no hardcoded digits); each edge decided by a
directed 1200-bit-mantissa bracket of X^100 vs 2^M -- the bracket's two
verdicts (definitive pass / definitive fail) are separated by a relative
band ~2^-1192, far inside the >= 0.29-bit true margins, and an undecided
row is reported as a failure to investigate, never as a pass.

    upper edge:  X = |D_j| * q_{j+1},         M = 100*p_j - 3,   need X^100 < 2^M
    lower edge:  X = |D_j| * (q_j + q_{j+1}), M = 100*p_j - 103, need X^100 > 2^M

Controls (each must FAIL somewhere in range when --mutation is passed):
    upper_too_strong: offset 3/100 -> 1      (some row must violate)
    lower_too_strong: offset 103/100 -> 2/5  (some row must violate)

Exit 0 iff all main rows pass (or, under a mutation, exit 1 iff at least one
row detects the mutation).
"""
import json, sys

MANT = 1200  # mantissa bits for the directed bracket

def cf_digits_log23(count):
    """First `count` CF digits of log_2 3 by exact integer power comparison.
    State (A, B) as exponent pairs over {2,3}: value 2^a2 3^a3."""
    # represent state numbers as (e2, e3): value = 2^e2 * 3^e3, value > 1
    A = (1, 0)   # 2
    B = (0, 1)   # 3
    digits = []
    def le(u, v):
        # 2^u2 3^u3 <= 2^v2 3^v3  <=>  2^(u2-v2) <= 3^(v3-u3)
        d2 = u[0] - v[0]; d3 = v[1] - u[1]
        if d2 <= 0 and d3 >= 0:
            return True
        if d2 >= 0 and d3 <= 0:
            return (d2 == 0 and d3 == 0)
        if d3 > 0:
            return 2**d2 <= 3**d3
        return 3**(-d3) <= 2**(-d2)
    for _ in range(count):
        a = 0
        P = (0, 0)
        while True:
            P2 = (P[0] + A[0], P[1] + A[1])
            if le(P2, B):
                P = P2; a += 1
            else:
                break
        digits.append(a)
        # next state: (B / A^a, A)
        A, B = (B[0] - P[0], B[1] - P[1]), A
    return digits

def pow_bracket(X, M):
    """Decide X^100 vs 2^M by a directed 1200-bit mantissa bracket.
    Returns 'lt' (X^100 < 2^M definitively), 'gt' (definitively >),
    or 'undecided'."""
    n = X.bit_length()
    k = max(0, n - MANT)
    m = X >> k                       # m*2^k <= X < (m+1)*2^k
    lo = pow(m, 100)                 # X^100 >= lo * 2^(100k)
    hi = pow(m + 1, 100)             # X^100 <  hi * 2^(100k)
    E = M - 100 * k
    if E < 0:
        return 'gt' if lo > 0 else 'undecided'
    hi_lt = hi.bit_length() <= E and hi < (1 << E)
    if hi_lt:
        return 'lt'
    lo_gt = lo >= (1 << E)           # then X^100 >= lo*2^{100k} >= 2^M; strictness below
    if lo_gt:
        return 'gt' if lo > (1 << E) or X != (m << k) else 'undecided'
    return 'undecided'

def main():
    mutation = None
    args = sys.argv[1:]
    if "--mutation" in args:
        mutation = args[args.index("--mutation") + 1]
    JMAX = 12
    digs = cf_digits_log23(JMAX + 2)          # a_0 .. a_{JMAX+1}
    p = [1, digs[0]]; q = [0, 1]
    for n in range(1, JMAX + 2):
        p.append(digs[n] * p[-1] + p[-2])
        q.append(digs[n] * q[-1] + q[-2])
    def P(j): return p[j + 1]
    def Q(j): return q[j + 1]

    up_c = 3       # upper offset, hundredths of a bit
    lo_c = 103     # lower offset
    if mutation == "upper_too_strong":
        up_c = 100
    if mutation == "lower_too_strong":
        lo_c = 40

    rows, fails, undecided = [], [], []
    for j in range(2, JMAX + 1):
        Dj = abs(2**P(j) - 3**Q(j))
        vu = pow_bracket(Dj * Q(j + 1), 100 * P(j) - up_c)
        vl = pow_bracket(Dj * (Q(j) + Q(j + 1)), 100 * P(j) - lo_c)
        ok_u = (vu == 'lt'); ok_l = (vl == 'gt')
        rows.append({"j": j, "p_j": P(j), "q_j": Q(j), "q_j1": Q(j + 1),
                     "bits_Dj": Dj.bit_length(),
                     "upper": vu, "lower": vl})
        if vu == 'undecided' or vl == 'undecided':
            undecided.append(j)
        if not (ok_u and ok_l):
            fails.append(j)

    out = {
        "status": "pass" if (not fails and not undecided) else "fail",
        "mutation": mutation or "none",
        "digit_head_derived": digs[:14],
        "j_range": [2, JMAX],
        "rows": rows,
        "failing_levels": fails,
        "undecided_levels": undecided,
        "arithmetic_model":
            "Python unbounded integers; no floats; digits by exact power "
            "comparison; edges by directed 1200-bit mantissa bracket",
    }
    print(json.dumps(out, indent=1))
    if mutation is None:
        sys.exit(0 if (not fails and not undecided) else 1)
    else:
        sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
