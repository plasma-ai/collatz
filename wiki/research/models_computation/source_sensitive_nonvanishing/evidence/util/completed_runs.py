"""Exact global-price reduction; all paths have one unchanged native root."""
from checks import require
from fractions import Fraction as F
from itertools import product
import math

from fixtures import least_t0, pred, chain, native_ok, history, V0, EPS_WORD

p, q, R = 243, 128, 115
checks = 0

def need(test, label):
    global checks
    checks += 1
    require(test, label)

def val(n, prime):
    answer = 0
    while n % prime == 0:
        n //= prime
        answer += 1
    return answer

def full_root(t, ds):
    old = []
    while True:
        u, d = pred(t)
        if u is None:
            return t, list(reversed(old)) + list(ds)
        old.append(d)
        t = u

def data(s, ds):
    ts, actual = chain(s, len(ds))
    need(actual == ds and native_ok(s, ds), 'actual native history')
    B = len(ds)
    sw = [j for j in range(1, B) if ds[j] != ds[j - 1]]
    if not sw:
        return None
    f, l, r = sw[0], B - sw[-1], len(sw)
    a, b = R * s - ds[0], R * ts[-1] - ds[-1]
    U, V = a // q**f, b // p**l
    terms = [p**B * a, -q**B * b] + [
        -(ds[j] - ds[j - 1]) * q**j * p**(B - j) for j in sw]
    content = q**f * p**l
    need(sum(terms) == 0 and math.gcd(*terms) == content, 'full tuple and content')
    primitive = [z // content for z in terms]
    av, bv = val(U, 3), val(V, 2)
    need(U % 2 == 1 and av <= 4 and V % 3 != 0, 'full endpoint valuations')
    price = U // 3**av * (V // 2**bv)
    A, D = p**(B - l) * U, q**(B - f) * V
    need(abs(A - D) <= p**(B - l - f), 'alternating switch sum bound')
    M = max(abs(z) for z in primitive)
    need(M == max(A, D), 'the maximum is one of the two endpoints')
    eta = F(D, A)
    theta = max(F(1), eta)
    Z = F(M**2, 4096**r * price**3)
    W = F(q**(3 * B + f), a**4 * p**(B - l) * 4096**r)
    factor = theta**2 / eta**3 * 3**(3 * av) * 2**(3 * bv)
    need(Z == factor * W, 'exact global ratio factor')
    need(F(p - 1, p) <= eta <= F(p + 1, p), 'full endpoint comparison')
    need(F(p, p + 1) <= theta**2 / eta**3 <= F(p, p - 1)**3,
         'absolute archimedean comparison')
    return dict(B=B, f=f, l=l, r=r, a=a, U=U, V=V, av=av, bv=bv,
                primitive=primitive, price=price, M=M, Z=Z, W=W, ts=ts)

LOW = F(p, p + 1)
HIGH = F(p, p - 1)**3 * 3**12 * 2**18

def inspect(ds, t=None):
    t = least_t0(ds) if t is None else t
    s, full = full_root(t, ds)
    before = data(s, full)
    if before is None:
        return None
    k = before['bv'] // 7
    completed = full + [full[-1]] * k
    after = data(s, completed)
    need(after['bv'] <= 6, 'complete final run')
    need(before['primitive'] == after['primitive'] and before['price'] == after['price'],
         'completion preserves the entire primitive tuple and full nonunit product')
    need(before['Z'] == after['Z'] and after['W'] == q**(3*k) * before['W'],
         'completion preserves Z and charges exactly the removed binary valuation')
    need(LOW * after['W'] <= after['Z'] <= HIGH * after['W'],
         'two-sided global-word equivalence')
    need(history(after['ts'][-1]) == (after['B'], after['r'], s),
         'complete inverse root and exact depth after completion')
    need(after['Z'] <= 1, 'finite global USU-half calibration C=1')
    return dict(root=str(s), B=after['B'], r=after['r'], f=after['f'], l=after['l'],
                appended=k, initial_terminal_v2=before['bv'], terminal_v2=after['bv'],
                W=str(after['W']), Z=str(after['Z']))

def main():
    rows = []
    for B in range(1, 13):
        for ds in product((8, 9), repeat=B):
            row = inspect(list(ds))
            if row:
                rows.append(row)
    need(len(rows) == 8166, 'all switched histories among the 8190 native words')
    fixtures = [inspect([9, 9, 8], 1510035), inspect([9-int(c) for c in EPS_WORD], V0)]

    from source_inputs import switch_source
    families = [dict(root=switch_source(g)[0],g=g) for g in (1,2,4,8,16,32,64,128)]
    stress = []
    for row in families:
        s, g = int(row['root']), row['g']
        # All these prefixes belong to the same ordinary root in that row.
        start = data(s, [9, 8, 9])
        end = data(s, [9, 8] + [9] * g)
        need(start['primitive'] == end['primitive'], 'unbounded final-run stress keeps its tuple')
        need(end['W'] == q**(3*(g-1)) * start['W'], 'unbounded omitted valuation price')
        stress.append(inspect([9, 8, 9], s))

    # An actual consecutive-unit-run counterexample to scalar monotonicity.
    ds = [9, 8, 9, 8, 9, 8]
    s, full = full_root(least_t0(ds), ds)
    flux_rows = []
    for B in range(3, len(full)):
        left, right = data(s, full[:B]), data(s, full[:B+1])
        if left and right and full[B-2] != full[B-1] != full[B]:
            need(right['W'] / left['W'] == F(512, 243), 'exact unit-run flux')
            need(right['W'] > left['W'], 'scalar nonincrease is false on one native root')
            flux_rows.append(dict(B=B, root=str(s), multiplier='512/243'))
    need(bool(flux_rows), 'actual scalar-induction counterexample exists')

    out = dict(checks=checks, short_words=8190, switched_words=len(rows),
               short_histories_needing_completion=sum(row['appended'] > 0 for row in rows),
               maximum_short_completion=max(row['appended'] for row in rows),
               low=str(LOW), high=str(HIGH), fixtures=fixtures, stress=stress,
               scalar_induction_counterexamples=flux_rows,
               uniform_word_bound_proved=False, uniform_USU_proved=False)

    return out
