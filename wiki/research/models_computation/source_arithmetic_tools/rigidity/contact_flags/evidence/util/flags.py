"""Exact first tests of the band-normalized contact flag; finite scope only."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd, log2
import json
import sys
BASE = Path(__file__).resolve().parents[1]
RIGIDITY = BASE.parents[1]
sys.path.insert(0, str(RIGIDITY / 'normal_windows/evidence/util'))
from core import kernel, rows, realized, hankel, det_odd, next_normal, word, NATIVE
from flint import fmpz_mat, fmpq_mat
from tools import Checker
checks = Checker()
OUT = BASE / 'output'
FIXTURES = json.loads((BASE / 'assets/windows.json').read_text())

def require(ok, message):
    checks.check(message, bool(ok))
    if not ok:
        raise ValueError(message)

def dot(x, y):
    return sum((a * b for a, b in zip(x, y)))

def proj(K, x, y=None):
    if y is None:
        y = x
    if not K.nrows():
        return F(0)
    gram = fmpq_mat(K * K.transpose())
    a = fmpq_mat([[dot(row, x)] for row in rows(K)])
    b = fmpq_mat([[dot(row, y)] for row in rows(K)])
    return F(str((a.transpose() * gram.inv() * b)[0, 0]))

def mul(K, p, q):
    ans = []
    for row in rows(K):
        z = [-p * v for v in row] + [0]
        for j, v in enumerate(row):
            z[j + 1] += q * v
        ans.append(z)
    return fmpz_mat(ans) if ans else fmpz_mat(0, K.ncols() + 1)

def flag(p, q, ys, e, n, k):
    out = []
    while n > 0:
        H = hankel(e, n, k)
        L = kernel(H)
        if not L.nrows():
            out.append(dict(n=n, k=k, rankL=0))
            break
        y = ys[:n]
        w = [p ** j * q ** (n - 1 - j) for j in range(n)]
        A = kernel([h + [v] for h, v in zip(H, y)])
        I = gcd(*(dot(row, y) for row in rows(L)))
        ga = gcd(*(dot(row, w) for row in rows(A))) if A.nrows() else 0
        py = proj(L, y)
        pw = proj(L, w)
        pa = proj(A, w)
        require((not I) == (not py), 'flag: (not I) == (not py)')
        require((not ga) == (not pa), 'flag: (not ga) == (not pa)')
        rec = dict(n=n, k=k, rankL=L.nrows(), rankA=A.nrows(), rankH=fmpz_mat(H).rank(), I=I, I_over_qk=F(I, q ** k), g_A=ga, dPhi2=F(I * I, 1) / py if py else None, dAlpha2=F(ga * ga, 1) / pa if pa else None, sin_angle2=pw / dot(w, w), py2=py, pw2=pw)
        useful = [(sum((abs(v) for v in row)), dot(row, y), row) for row in rows(L) if dot(row, y)]
        if useful:
            rec['displayed_useful_l1'], rec['displayed_value'], rec['displayed_row'] = min(useful)
        if n > 1:
            Lp = kernel(hankel(e, n - 1, k + 1))
            B = mul(Lp, p, q)
            require(all((dot(row, y) == dot(row, w) == 0 for row in rows(B))), 'flag: all((dot(row, y) == dot(row, w) == 0 for row in rows(B)))')
            if Lp.nrows():
                tau2 = F(int((B * B.transpose()).det()), int((Lp * Lp.transpose()).det()))
                rec['tau2_over_p2rank'] = tau2 / p ** (2 * Lp.nrows())
                rec['tau2'] = tau2
            rec['rankB'] = B.nrows()
            require(A.nrows() - B.nrows() == int(bool(ga)), 'flag: A.nrows() - B.nrows() == int(bool(ga))')
        out.append(rec)
        if not I or not ga:
            break
        n -= 1
        k += 1
    return out

def flag_upper(case):
    """Nearest-plane covering bound, not an exact useful minimum."""
    records = case['flag']
    bound = F(0)
    last = records[-1]
    if last['rankL']:
        K = kernel(hankel(case['digits'], last['n'], last['k']))
        orth = []
        for row in rows(K):
            v = list(map(F, row))
            for u in orth:
                c = dot(v, u) / dot(u, u)
                v = [a - c * b for a, b in zip(v, u)]
            orth.append(v)
        bound = sum((dot(v, v) for v in orth)) / 4
    for r in records[-2:0:-1]:
        require(r['dPhi2'] and r['dAlpha2'], "flag: r['dPhi2'] and r['dAlpha2']")
        bound = (r['dPhi2'] + r['dAlpha2']) / 4 + (case['p'] + case['q']) ** 2 * bound
    r = records[0]
    bound = r['dPhi2'] + r['dAlpha2'] / 4 + (case['p'] + case['q']) ** 2 * bound
    case['flag_useful_l2_upper_squared'] = bound
    case['flag_useful_l1_upper_squared'] = case['n'] * bound

def small_value_layer():
    p, q = (243, 128)
    e = [1, 0, 1, 0, 0]
    chart = (115, 251, 36)
    ys = realized(p, q, e, chart)
    require(ys == [2385225571711, 4528201671296, 8596507860351,
                   16319932891136, 30982372598016, 58818097979046],
            'complete L11327 state list')
    require(36 * ys[0] == 115 * 746679309403 + 251,
            'L11327 unchanged physical original')
    require(det_odd(e, 3), 'flag: det_odd(e, 3)')
    record = flag(p, q, ys, e, 3, 1)
    require(record[0]['I'] == 128 and record[0]['g_A'] == 115, "flag: record[0]['I'] == 128 and record[0]['g_A'] == 115")
    m = ys[1] // 128
    d = (ys[0] - ys[2]) // 128
    require((m, d) == (35376575557, -48525642880), 'flag: (m, d) == (35376575557, -48525642880)')
    oldr, r = (abs(d), m)
    olds, s = (1, 0)
    oldt, t = (0, 1)
    while r:
        quotient = oldr // r
        oldr, r = (r, oldr - quotient * r)
        olds, s = (s, olds - quotient * s)
        oldt, t = (t, oldt - quotient * t)
    require(oldr == 1, 'flag: oldr == 1')
    a, b = (-olds, oldt)
    require(d * a + m * b == 1, 'flag: d * a + m * b == 1')
    candidates = set()
    for breakpoint in [F(-a, m), F(b, d)]:
        lower = breakpoint.numerator // breakpoint.denominator
        candidates.update([lower, lower + 1])
    best = min(((2 * abs(a + m * t) + abs(b - d * t), a + m * t, b - d * t) for t in candidates))
    require(best == (38376654547, 11382028387, 15612597773), 'flag: best == (38376654547, 11382028387, 15612597773)')
    A = kernel([h + [v] for h, v in zip(hankel(e, 3, 1), ys)])
    result = dict(p=p, q=q, digits=e, states=ys, source=ys[0], original=(36 * ys[0] - 251) // 115, n=3, k=1, A_basis=rows(A), flag=record, fixed_Phi_I_min_l1=dict(norm=best[0], row=[best[1], best[2], -best[1]]), any_nonzero_Phi_min_l1=1, any_nonzero_Phi_row=[0, 1, 0])
    (OUT / 'gA_small.json').write_text(json.dumps(result, default=str, indent=2) + '\n')
    print('VALUE_LAYER', result['source'], best, 'gA', record[0]['g_A'], flush=True)
    return result

def run():
    OUT.mkdir(parents=True, exist_ok=True)
    small = small_value_layer()
    control_path = RIGIDITY / 'quotient_transport/evidence/assets/controls.json'
    controls = json.loads(control_path.read_text())
    cycle_ratios = []
    for p, c, states, valuations in controls['cycles']:
        for i, (x, v) in enumerate(zip(states, valuations)):
            z = p * x + c
            require((z & -z).bit_length() - 1 == v, 'flag: (z & -z).bit_length() - 1 == v')
            require(z // 2 ** v == states[(i + 1) % len(states)], 'flag: z // 2 ** v == states[(i + 1) % len(states)]')
        cycle_ratios.append(F(p ** len(states), 2 ** sum(valuations)))
    require(cycle_ratios == [F(9, 8), F(2187, 2048), F(125, 128), F(125, 128)], 'flag: cycle_ratios == [F(9, 8), F(2187, 2048), F(125, 128), F(125, 128)]')
    for p, q, _ in NATIVE:
        for y in (0, -1):
            require(q * y == p * y + (p - q) * -y, 'flag: q * y == p * y + (p - q) * -y')
    cases = []
    for p, q, s, chart in [(9, 8, 891711488, (1, 5, 2)), (3, 2, 1, (1, 0, 1))]:
        ys = [s]
        e = []
        for _ in range(18):
            bit = -ys[-1] % q
            require(bit <= 1, 'flag: bit <= 1')
            e.append(bit)
            ys.append((p * ys[-1] + (p - q) * bit) // q)
        for k in [3, 4, 5, 6]:
            rec = flag(p, q, ys, e, 2 * k + 1, k)
            case = dict(p=p, q=q, source=s, digits=e, n=2 * k + 1, k=k, flag=rec)
            if p == 9:
                require(rec[0]['displayed_useful_l1'] == {3: 1, 4: 1, 5: 2, 6: 2}[k], "flag: rec[0]['displayed_useful_l1'] == {3: 1, 4: 1, 5: 2, 6: 2}[k]")
            flag_upper(case)
            if p == 9:
                upper = {3: 7676485, 4: 102388, 5: 278528, 6: 25428}[k]
                require((upper - 1) ** 2 < case['flag_useful_l1_upper_squared'] <= upper ** 2,
                        'exact rational square justifies displayed upper ceiling')
            cases.append(case)
            print('FLAG', p, q, 2 * k + 1, k, [(r['rankL'], r.get('g_A'), round(log2(float(r['dPhi2'])) / 2, 3) if r.get('dPhi2') else None, round(log2(float(r['dAlpha2'])) / 2, 3) if r.get('dAlpha2') else None, r.get('displayed_useful_l1')) for r in rec], flush=True)
            print('UPPER', p, q, 2 * k + 1, k, float(case['flag_useful_l1_upper_squared']) ** 0.5, flush=True)
    e = FIXTURES['native_word']
    for p, q, chart in NATIVE:
        ys = realized(p, q, e, chart)
        n = next_normal(e, 12)
        rec = flag(p, q, ys, e, n, n // 2)
        require(n == 13, 'flag: n == 13')
        require([r.get('g_A') for r in rec] == ([115, 115, 575, 0] if p == 243 else [1, 1, 5, 0]), "flag: [r.get('g_A') for r in rec] == ([115, 115, 575, 0] if p == 243 else [1, 1, 5, 0])")
        cases.append(dict(p=p, q=q, source=ys[0], digits=e, n=n, k=n // 2, flag=rec))
        print('NATIVE', p, q, n, 'gA', [r.get('g_A') for r in rec], flush=True)
    e, ys = word('q2', 100)
    n = next_normal(e, 12)
    cases.append(dict(p=3, q=2, source=1, digits=e, n=n, k=n // 2, flag=flag(3, 2, ys, e, n, n // 2)))
    bad = []
    for fixture in FIXTURES['volume_cases']:
        p, q = (fixture['p'], fixture['q'])
        e = fixture['digits']
        n = fixture['n']
        k = fixture['k']
        K = kernel(hankel(e, n, k))
        require(rows(K) == fixture['basis'], 'complete primitive spectral witness')
        T = mul(K, p, q)
        d = K.nrows()
        ratio = F(int((T * T.transpose()).det()), p ** (2 * d) * int((K * K.transpose()).det()))
        require(ratio == F(fixture['ratio']) and ratio < 1, 'strict spectral volume counterexample')
        parent = fixture['odd_normal_parent']
        require(parent['k'] == parent['n'] // 2, 'parent half-order window')
        require(parent['digits'][:len(e)] == e, 'unchanged shortened contact window')
        require(det_odd(parent['digits'], parent['n']), 'complete parent odd normality')
        ys = realized(p, q, parent['digits'], parent['chart'])
        require((ys[0], ys[-1]) == (parent['source'], parent['endpoint']), 'full original and endpoint')
        a, b, h = parent['chart']
        require(a * parent['original'] + b == h * ys[0], 'entire original chart')
        require(all((q * ys[j + 1] == p * ys[j] + (p - q) * parent['digits'][j] for j in range(len(parent['digits'])))), 'every native edge')
        bad.append(dict(p=p, q=q, ratio=ratio, source=ys[0], endpoint=ys[-1]))
    target_margins = [dict(p=p, q=q, eta=log2(q) / 2 - log2(F(p, q)) - 1.25, flag_overhead=log2(p + q) / 4, flag_floor=log2(p - q) / 4) for p, q, _ in NATIVE]
    data = dict(cases=cases, volume_witnesses_checked=len(bad), volume_counterexamples=bad, target_margins=target_margins, small_value_layer=small, control_cycle_ratios=cycle_ratios)
    (OUT / 'flag_attack.json').write_text(json.dumps(data, default=str, indent=2) + '\n')
    print('MARGINS', target_margins, flush=True)
if __name__ == '__main__':
    run()
