"""Envelope closure for the adjacent-cluster transport lemma at j = 7..13.

The per-site exact certificate was run at j = 7, 8 (1,782 sites, zero failures).
For j = 9..13 the closure is by envelope, with the constants widened for the
cluster case:

  * the T bound is UNCHANGED: it uses only V's LOWER bound, and stripping 2s can
    only raise V (V = E_r - 1 + v2, v2 >= 0), so 2^{A-V} < 3^{q+q'-r+1} stands;
    the defect term is |c'||U| 3^B < 3^{q'+B} whenever |c'||U| < 3^{q'};
  * the H bound widens: V <= E_r + 2 <= r*alpha + 1.1 + 2 gives
    2^{V-p'+2} < 2^{(r-q')alpha + 191/60 + 2}, so the second H term is below
    3^{r+4+2l} < 3^{r+6} (l = log_3 2 < 0.631), and q - B = r + delta with
    delta <= 3 gives the first H term <= 3^{r+3} and, in case (9),
    3^{q'+1+delta} <= 3^{q'+4};
  * hence every H term is < 3^{q'+Q+10} and every T term < 3^{q-Q-3}.

Checked exactly per level: |c'|max * |D_{j-1}| < 3^{q_{j-1}} for |c'| <= 47, the
T envelope 2*3^{q-3} < M*q^+, and the widened H envelope 2*3^{q'+10}*q^+ < M.
"""

CMAX = 47

CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]
CONV, hm1, km1, h, k = [], 1, 0, CF[0], 1
CONV.append((h, k))
for a in CF[1:]:
    h, hm1 = a * h + hm1, h
    k, km1 = a * k + km1, k
    CONV.append((h, k))

print(f"coefficient budget uses |c'| <= {CMAX} (max over all 32 cluster cases)")
allok = True
for j in range(7, 14):
    p, q = CONV[j]
    pp, qp = CONV[j - 1]
    qn = CONV[j + 1][1]
    M = abs((1 << p) - 3 ** q)
    U = abs((1 << pp) - 3 ** qp)
    budget = CMAX * U < 3 ** qp
    t_env = 2 * 3 ** (q - 3) < M * qn
    h_env = 2 * 3 ** (qp + 10) * qn < M
    cond = (q - qp >= 12) and 3 ** (5 * (q - qp - 12)) >= qn ** 16
    ok = budget and t_env and h_env and cond
    allok &= ok
    print(f"  j={j:2d}  47|D_{j-1}| < 3^q': {budget}   T env: {t_env}   "
          f"widened H env (2*3^(q'+10)*q+ < M): {h_env}   Cond+: {cond}")
print()
print("ENVELOPE CLOSURE j=7..13:", "ALL OK" if allok else "FAILURE")
if not allok:
    raise SystemExit(1)
