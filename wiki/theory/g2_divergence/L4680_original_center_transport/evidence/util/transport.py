"""Literal input and two-source shadow pullbacks, without refreshing a source."""
from checks import require
from fractions import Fraction as F
import json
from math import gcd, log2
from pathlib import Path
import sys
OWNER = Path(__file__).resolve().parents[1]
HERE = OWNER / 'output'
HERE.mkdir(exist_ok=True)
EV = OWNER.parent.parent / 'L4678_fixed_formula_shadow_bursts/evidence'
sys.path.insert(0, str(EV / 'util'))
from centers import negative_center, controls

def val(n, p):
    if n == 0:
        return None
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def v2f(x):
    if x == 0:
        return None
    return val(x.numerator, 2) - val(x.denominator, 2)

def height(x):
    return abs(x.numerator) + x.denominator

def trace(n, m, horizon):
    a0 = F(43, 64)
    x, y, ox, oy, ax, ey = (n, m, 0, 0, 0, 0)
    result = []
    for t in range(horizon + 1):
        px = F(3 ** ox, 2 ** t)
        py = F(3 ** oy, 2 ** t)
        a = a0 * py / px
        b = y + 1 - a * (x + 1)
        q = x - (y + 1) / a
        require(x == (3 ** ox * n + ax) / F(2 ** t), 'transport: obligation 48')
        require(y + 1 == (3 ** oy * (m + 1) + ey) / F(2 ** t), 'transport: obligation 49')
        result.append(dict(t=t, x=x, y=y, ox=ox, oy=oy, ax=ax, ey=ey, px=px, py=py, a=a, b=b, q=q))
        eps, eta = (x % 2, y % 2)
        ax = 3 ** eps * ax + eps * 2 ** t
        ey = 3 ** eta * ey + (1 - eta) * 2 ** t
        x = (3 * x + 1) // 2 if eps else x // 2
        y = (3 * y + 1) // 2 if eta else y // 2
        ox += eps
        oy += eta
    return result

def one(name, n, m, horizon, selected=None):
    a0, q0 = (F(43, 64), F(21157, 43))
    require(m == (43 * n - 21221) // 64 and F(m) == (43 * n - 21221) / F(64), 'transport: obligation 64')
    tr = trace(n, m, horizon)
    if selected is None:
        selected = [(s['t'], val(s['y'] + 1, 2)) for s in tr if s['y'] % 2 and (s['t'] == 0 or tr[s['t'] - 1]['y'] % 2 == 0) and (val(s['y'] + 1, 2) >= 12) and (s['q'] > 0) and (s['b'] < 0)]
    rows, previous = ([], None)
    for t, K in selected:
        s = tr[t]
        q = s['q']
        residue = q.numerator * pow(q.denominator, -1, 2 ** K) % 2 ** K
        xi = negative_center(residue, K)
        u, v = (-xi.numerator, xi.denominator)
        raw_u = 2 ** t * u + s['ax'] * v
        raw_v = 3 ** s['ox'] * v
        cancellation = gcd(raw_u, raw_v)
        c = val(cancellation, 3)
        require(cancellation == 3 ** c and c <= s['ox'], 'transport: obligation 81')
        zeta = F(-raw_u, raw_v)
        require(zeta < 0 and zeta.denominator == 3 ** (s['ox'] - c) * v, 'transport: obligation 83')
        require((3 ** s['ox'] * zeta + s['ax']) / 2 ** t == xi, 'transport: obligation 84')
        require(v2f(n - zeta) >= t + K, 'transport: obligation 85')
        deposit = F(s['ey'], 3 ** s['oy']) / a0
        chi = zeta + deposit
        require(chi == q0 - (q - xi) / s['px'], 'transport: obligation 88')
        require(v2f(q0 - chi) >= t + K, 'transport: obligation 89')
        require(zeta.denominator % 2 == chi.denominator % 2 == 1, 'transport: obligation 90')
        require(height(zeta) == (2 ** t * u + (s['ax'] + 3 ** s['ox']) * v) // cancellation, 'transport: obligation 92')
        row = dict(clock=t, K=K, input_odds=s['ox'], output_odds=s['oy'], defect=s['oy'] - s['ox'], q=str(q), center=str(xi), center_height=height(xi), center_height_bits=log2(height(xi)), input_pullback=str(zeta), shadow_pullback=str(chi), input_cancelled_threes=c, input_conductor=val(zeta.denominator, 3), shadow_conductor=val(chi.denominator, 3), input_height_bits=log2(height(zeta)), shadow_height_bits=log2(height(chi)), shadow_sign=(chi > 0) - (chi < 0), input_contact=v2f(n - zeta), shadow_contact=v2f(q0 - chi), input_contact_minus_height=t + K - log2(height(zeta)), shadow_contact_minus_height=t + K - log2(height(chi)), input_growth_bits=log2(s['px']), output_growth_bits=log2(s['py']), original_shadow=str(q0 - deposit))
        if previous:
            t0, z0, xi0, K0 = previous
            det = zeta.numerator * z0.denominator - z0.numerator * zeta.denominator
            row['previous_original_center_determinant_v2'] = val(det, 2)
            transported = (3 ** s['ox'] * z0 + s['ax']) / 2 ** t
            row['previous_center_at_current_clock'] = str(transported)
            row['previous_center_contact'] = v2f(q - transported)
            row['previous_center_sign'] = (transported > 0) - (transported < 0)
            s0 = tr[t0]
            r = t - t0
            w = s['ox'] - s0['ox']
            require((s['ax'] - 3 ** w * s0['ax']) % 2 ** t0 == 0, 'transport: obligation 117')
            injection = (s['ax'] - 3 ** w * s0['ax']) // 2 ** t0
            u0, v0 = (-xi0.numerator, xi0.denominator)
            cross = 3 ** w * u0 * v - 2 ** r * u * v0 - injection * v0 * v
            require(zeta - z0 == F(2 ** t0 * cross, 3 ** s['ox'] * v0 * v), 'transport: obligation 121')
            require(cross == 0 or val(cross, 2) >= K0, 'transport: obligation 122')
            row['adjacent_center_residual'] = str(cross)
            row['adjacent_residual_v2'] = val(cross, 2)
            row['adjacent_residual_v3'] = val(cross, 3)
            row['adjacent_residual_new_bits'] = val(cross, 2) - K0 if cross else None
            row['original_center_drift_sign'] = (cross > 0) - (cross < 0)
        previous = (t, zeta, xi, K)
        rows.append(row)
    print(name, 'n_bits', n.bit_length(), 'pairs', len(rows))
    for r in rows:
        print({k: round(v, 3) if isinstance(v, float) else v for k, v in r.items() if k in ('clock', 'K', 'input_odds', 'output_odds', 'input_cancelled_threes', 'input_conductor', 'shadow_conductor', 'shadow_sign', 'input_height_bits', 'shadow_height_bits', 'input_contact_minus_height', 'shadow_contact_minus_height', 'previous_center_contact', 'previous_center_sign')})
    return rows

def main():
    circuits = json.loads((EV / 'assets/circuits.json').read_text())
    margins = json.loads((EV / 'assets/margins.json').read_text())
    n, m = (int(circuits['final']['n']), int(circuits['final']['source']))
    selected = [(36, 32), (99, 32), (158, 48), (253, 64), (460, 112), (665, 80)]
    rows = {'stress': one('stress', n, m, 785, selected)}
    tr = trace(n, m, 785)
    all_starts = [(s['t'], val(s['y'] + 1, 2)) for s in tr if s['y'] % 2 and (s['t'] == 0 or tr[s['t'] - 1]['y'] % 2 == 0) and (s['q'] > 0) and (s['b'] < 0)]
    rows['stress_all_starts'] = one('stress_all_starts', n, m, 785, all_starts)
    for f in margins['fixtures']:
        name = 'margin_mod' + str(f['mod3'])
        rows[name] = one(name, int(f['n']), int(f['source']), len(margins['input_bits']))
    for name in ('stress', 'margin_mod0', 'margin_mod1'):
        require(all(r['shadow_sign'] == 1 for r in rows[name]),
                (name, 'compensated original centers are positive'))
    require([r['adjacent_residual_v2'] for r in rows['stress'][1:]] ==
            [32, 33, 50, 64, 113], 'six-burst adjacent contact valuations')
    drift = [r['original_center_drift_sign'] for r in rows['stress_all_starts'][1:]]
    require((len(rows['stress_all_starts']), drift.count(-1), drift.count(0), drift.count(1)) ==
            (57, 30, 18, 8), 'all eligible center drift signs')
    ctl = controls()
    (HERE / 'transport.json').write_text(json.dumps(dict(pullbacks=rows, controls=ctl), indent=2) + '\n')
if __name__ == '__main__':
    main()
