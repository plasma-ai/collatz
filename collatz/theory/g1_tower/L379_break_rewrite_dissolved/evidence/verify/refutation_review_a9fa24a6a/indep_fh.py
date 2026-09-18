"""Parts (f) and (h) rerun: tight L3 bracket; CF-based check of the consumed L376 fenced measure."""
from fractions import Fraction
from decimal import Decimal, getcontext
N = 200000
P3 = 3**N; p = P3.bit_length() - 1
L3lo, L3hi = Fraction(p, N), Fraction(p + 1, N)
print('L3 bracket width', float(L3hi - L3lo), ' L3 >', float(L3lo))
g = lambda L: (12*L - 19)/(6*L - 6)
print('g(84/53) =', g(Fraction(84, 53)), '; g increasing (derivative 42/(6L-6)^2 > 0)')
print('g(L3lo) > 1/186:', g(L3lo) > Fraction(1, 186), ' 1/g(L3) in', float(1/g(L3hi)), float(1/g(L3lo)))
print('L3 > 84/53 via 3^53 > 2^84:', 3**53 > 2**84, ' => g(L3) > g(84/53) = 1/186 exactly by monotonicity')
print('3528/2226 =', Fraction(3528, 2226))

getcontext().prec = 1500
L3dec = Decimal(3).ln() / Decimal(2).ln()
a = []; x = L3dec
for _ in range(240):
    ai = int(x); a.append(ai); fr = x - ai
    if fr == 0: break
    x = 1 / fr
pk = [1, a[0]]; qk = [0, 1]
for ai in a[1:]:
    pk.append(ai * pk[-1] + pk[-2]); qk.append(ai * qk[-1] + qk[-2])
q = qk[1:]; pc = pk[1:]
print('a_0..a_25:', a[:26])
print('q_13 =', q[13], 'a_14 =', a[14], 'q_217 digits =', len(str(q[217])), 'q_217 > 10^100:', q[217] > 10**100)
# exact power cross-check for feasible denominators (q_j <= 2e6): convergents alternate sides of L3
ok = True
for j in range(1, 40):
    if q[j] > 2 * 10**6: break
    lo_side = 3**q[j] > 2**pc[j]      # p_j/q_j < L3
    if lo_side != (j % 2 == 0): ok = False
    last = j
print(f'convergents 1..{last} consistent with exact power comparisons:', ok)
# the measure constant: for q_k <= q < q_{k+1}, |L3 - p/q| >= |q_k L3 - p_k| / q, and
# |q_k L3 - p_k| = 1/(q_{k+1} + theta_k q_k); kappa works up to q_217 - 1 iff kappa > c_k := (q_{k+1} + theta_k q_k)/q_k for all k <= 216
worst = Decimal(0); wk = None
for k in range(0, 217):
    err = abs(Decimal(q[k]) * L3dec - Decimal(pc[k]))
    c = Decimal(1) / (err * Decimal(q[k]))
    if c > worst: worst, wk = c, k
print('max_k<217 c_k =', str(worst)[:12], 'at k =', wk, ' q_k =', q[wk], ' a_{k+1} =', a[wk + 1], ' margin 57/c =', str(57 / worst)[:8])
print('max partial quotient a_1..a_217 =', max(a[1:218]), ' positions of 55:', [i for i in range(1, 218) if a[i] == 55])
print('kappa = 57 suffices, 56 fails:', worst < 57, worst > 56)
# also: the exact best-approximation reading at the binding site with integers only
k = 13
print('direct: |L3 - p_13/q_13| * 56 * q_13^2 =', str(abs(L3dec - Decimal(pc[k]) / Decimal(q[k])) * 56 * q[k]**2)[:10], '(< 1 means 56 fails)')
print('direct: |L3 - p_13/q_13| * 57 * q_13^2 =', str(abs(L3dec - Decimal(pc[k]) / Decimal(q[k])) * 57 * q[k]**2)[:10], '(> 1 means 57 holds there)')
