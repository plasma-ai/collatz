#!/usr/bin/env python3
"""Mutation controls for middle_row_checks.py: each planted corruption must
be CONVICTED (the corresponding check must fail), or this script fails."""

import sys

from middle_row_checks import ceil_F, decide_ge_quartic, v2

DEPTH = 300
J0 = 3

ceils = [0] * (DEPTH + 1)
for j in range(2, DEPTH + 1):
    ceils[j] = ceil_F(j)
d = [2] * DEPTH
for j in range(J0, DEPTH):
    d[j] = 1 + (ceils[j] - ceils[j - 1])

fails = []


def convict(name, corrupted_detected):
    ok = bool(corrupted_detected)
    print(("  convicted " if ok else "  ESCAPED   ") + name)
    if not ok:
        fails.append(name)


# control 1: flip one letter; the strip must break somewhere downstream
d1 = list(d)
d1[150] = 3 - d1[150]
D = 0
bad = 0
for j in range(DEPTH):
    if j >= J0:
        low = decide_ge_quartic(D, D + j - 1, j - 1)
        up = not decide_ge_quartic(D - 1, D + j - 2, j - 1)
        if not (low and up):
            bad += 1
    D += d1[j]
convict("flipped letter at j=150 breaks the exact drift strip", bad > 0)

# control 2: the true word must pass the same loop (self-test of control 1)
D = 0
bad_true = 0
for j in range(DEPTH):
    if j >= J0:
        low = decide_ge_quartic(D, D + j - 1, j - 1)
        up = not decide_ge_quartic(D - 1, D + j - 2, j - 1)
        if not (low and up):
            bad_true += 1
    D += d[j]
convict("true word passes the strip (control of the control)", bad_true == 0)

# control 3: r_N + 2 must fail hop realization
H = [0] * DEPTH
for j in range(DEPTH - 1):
    H[j + 1] = H[j] + 1 + d[j + 1]
Dsum = [0] * (DEPTH + 1)
for j in range(DEPTH):
    Dsum[j + 1] = Dsum[j] + d[j]
N = 200
Cs = 0
for k in range(N):
    Cs = 3 ** d[k] * Cs + 2 ** H[k] if k else 1
P, Q = 3 ** Dsum[N], 2 ** H[N]
rN = ((Q - Cs) * pow(P, -1, 2 * Q)) % (2 * Q)


def realizes(m, nhops):
    for j in range(nhops):
        t = 3 ** d[j] * m + 1
        if v2(t) != 1 + d[j + 1]:
            return False
        m = t >> (1 + d[j + 1])
    return True


convict("true r_N realizes N-1 hops (control of the control)",
        realizes(rN, N - 1))
convict("r_N + 2 fails hop realization", not realizes(rN + 2, N - 1))

# control 4: congruence check discriminates: X_t + 2^{ell-1} breaks it
X = 4 * rN - 1
anchors = []
for j in range(N - 1):
    anchors.append(X)
    for _ in range(d[j]):
        X = (3 * X + 1) // 2
    X //= 2
q = 16
seen, pair = {}, None
for s in range(J0, N - q - 2):
    f = tuple(d[s:s + q])
    if f in seen:
        pair = (seen[f], s)
        break
    seen[f] = s
assert pair is not None
s, t = pair
ell = sum(d[i] + 1 for i in range(s, s + q))
Xs, Xt = anchors[s], anchors[t]
convict("true pair congruent mod 2^ell (control of the control)",
        (Xt - Xs) % 2 ** ell == 0)
convict("perturbed X_t by 2^(ell-1) breaks the congruence",
        (Xt + 2 ** (ell - 1) - Xs) % 2 ** ell != 0)

print(f"MUTATION_CONTROLS {'PASS' if not fails else 'FAIL'} "
      f"controls=6 escaped={len(fails)}")
sys.exit(0 if not fails else 1)
