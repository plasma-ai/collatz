"""Full ternary cancellation and the contact quotient at one fixed original.

The finite optimization covers all primitive local negative centers whose
original contact quotient is one, and all with original height < 2 times
the exact cone lower bound. This is pointwise, not a continuation theorem.
"""
from checks import require
from fractions import Fraction as F
import json
from math import gcd, log2
from transport import HERE, EV, val, v2f, height, trace
from original_height import prefix, cone_candidate, logf
from centers import negative_center, controls

def transport(n, t, K, xi, pre=None):
    x, k, aa = prefix(n, t) if pre is None else pre
    u, v = (-xi.numerator, xi.denominator)
    require(u > 0 and v % 2 and (gcd(u, v) == 1), 'joint_height: obligation 20')
    contact = x * v + u
    require(contact % 2 ** K == 0, 'joint_height: obligation 22')
    c = min(k, val(contact, 3))
    raw = 2 ** t * u + aa * v
    require(gcd(raw, 3 ** k * v) == 3 ** c, 'joint_height: obligation 25')
    U, V = (raw // 3 ** c, 3 ** (k - c) * v)
    h = contact // (2 ** K * 3 ** c)
    require(n * V + U == 2 ** (t + K) * h, 'joint_height: obligation 28')
    require(gcd(U, V) == 1, 'joint_height: obligation 29')
    beta = F(aa, 3 ** k)
    C = (1 + beta) / (n + beta)
    lower = C * 2 ** (t + K)
    surplus = F((n - 1) * 2 ** t * u, 3 ** c * (n + beta))
    require(U + V == lower * h + surplus, 'joint_height: obligation 34')
    return dict(x=x, k=k, c=c, h=h, U=U, V=V, lower=lower, local_height=u + v, original_height=U + V)

def quotient_one(n, t, K):
    x, k, aa = prefix(n, t)
    end, ke, ae = prefix(n, t + K)
    beta0, beta1 = (F(aa, 3 ** k), F(ae, 3 ** ke))
    rho = F(3 ** k, 2 ** t) * (beta1 - beta0)
    lower = 2 ** (t + K) * (1 + beta1) / (n + beta1)
    candidates = []
    bounded = []
    for c in range(k + 1):
        R = 2 ** K * 3 ** c
        ratio = R / (F(x) + rho)
        if ratio <= 1:
            continue
        v = (ratio.numerator + ratio.denominator - 1) // ratio.denominator - 1
        if v % 2 == 0:
            v -= 1
        if c and v % 3 == 0:
            v -= 2
        if v <= 0:
            continue
        u = R - x * v
        require(u > rho * v and gcd(u, v) == 1, 'joint_height: obligation 60')
        row = transport(n, t, K, F(-u, v), (x, k, aa))
        require(row['c'] == c and row['h'] == 1, 'joint_height: obligation 62')
        whole_surplus = F((n - 1) * 2 ** t, 3 ** c) * (u - rho * v) / (n + beta1)
        require(row['original_height'] == lower + whole_surplus, 'joint_height: obligation 64')
        zeta = F(-row['U'], row['V'])
        require(zeta < -beta1, 'joint_height: obligation 66')
        row['original_ratio'] = F(row['original_height'], lower)
        candidates.append(row)
        if row['original_height'] < 2 * lower:
            bounded.append(row)

    def describe(row):
        return dict(cancelled_threes=row['c'], input_odds=k, local_height=str(row['local_height']), local_height_bits=log2(row['local_height']), original_height_bits=log2(row['original_height']), log2_original_ratio=logf(row['original_ratio']))
    result = dict(clock=t, K=K, ordinary_original_bits=n.bit_length(), whole_input_sign_guard=True, candidates=len(candidates), near_optimal_candidates=len(bounded))
    if candidates:
        result['least_local'] = describe(min(candidates, key=lambda z: z['local_height']))
    if bounded:
        result['least_local_near_original_optimum'] = describe(min(bounded, key=lambda z: z['local_height']))
    return result

def main():
    small_checks = 0
    for n0 in range(1, 13):
        for t0 in range(7):
            for K0 in range(1, 4):
                x0, k0, aa0 = prefix(n0, t0)
                xe, ke, ae = prefix(n0, t0 + K0)
                beta = F(ae, 3 ** ke)
                lower = 2 ** (t0 + K0) * (1 + beta) / (n0 + beta)
                best = best_near = None
                for u in range(1, 100):
                    for v in range(1, 101 - u, 2):
                        if gcd(u, v) != 1:
                            continue
                        contact = x0 * v + u
                        if contact % 2 ** K0:
                            continue
                        c = min(k0, val(contact, 3))
                        if contact != 2 ** K0 * 3 ** c:
                            continue
                        zz, xx = (F(-u, v), x0)
                        for _ in range(K0):
                            require(zz.denominator % 2 and zz.numerator % 2 == xx % 2, 'joint_height: obligation 111')
                            e = xx % 2
                            zz = (3 * zz + 1) / 2 if e else zz / 2
                            xx = (3 * xx + 1) // 2 if e else xx // 2
                        if zz >= 0:
                            continue
                        H = u + v
                        best = H if best is None else min(best, H)
                        original = (2 ** t0 * u + (aa0 + 3 ** k0) * v) // 3 ** c
                        if original < 2 * lower:
                            best_near = H if best_near is None else min(best_near, H)
                answer = quotient_one(n0, t0, K0)
                for actual, key in ((best, 'least_local'), (best_near, 'least_local_near_original_optimum')):
                    fast = int(answer[key]['local_height']) if key in answer else None
                    require(actual == (fast if fast is not None and fast <= 100 else None), 'joint_height: obligation 125')
                small_checks += 1
    obj = json.loads((EV / 'assets/circuits.json').read_text())
    n, m = (int(obj['final']['n']), int(obj['final']['source']))
    tr = trace(n, m, 785)
    actual = []
    for t, K in ((36, 32), (99, 32), (158, 48), (253, 64), (460, 112), (665, 80)):
        s = tr[t]
        xi = negative_center(s['x'] % 2 ** K, K)
        row = transport(n, t, K, xi)
        beta_end = F(tr[t + K]['ax'], 3 ** tr[t + K]['ox'])
        beta_start = F(s['ax'], 3 ** s['ox'])
        rho = s['px'] * (beta_end - beta_start)
        lower = 2 ** (t + K) * (1 + beta_end) / (n + beta_end)
        whole_surplus = F((n - 1) * 2 ** t, 3 ** row['c']) * (-xi.numerator - rho * xi.denominator) / (n + beta_end)
        require(row['original_height'] == lower * row['h'] + whole_surplus, 'joint_height: obligation 140')
        local_end = (3 ** (tr[t + K]['ox'] - s['ox']) * xi + F(tr[t + K]['ax'] - 3 ** (tr[t + K]['ox'] - s['ox']) * s['ax'], 2 ** t)) / 2 ** K
        zz = xi
        crossing = None
        for j in range(K):
            e = tr[t + j]['x'] % 2
            require(zz.denominator % 2 and zz.numerator % 2 == e, 'joint_height: obligation 147')
            zz = (3 * zz + 1) / 2 if e else zz / 2
            if zz >= 0 and crossing is None:
                crossing = dict(clock=t + j + 1, value=str(zz))
        require(zz == local_end, 'joint_height: obligation 151')
        actual.append(dict(clock=t, K=K, contact_quotient_bits=log2(row['h']), cancelled_threes=row['c'], local_height_bits=log2(row['local_height']), original_height_bits=log2(row['original_height']), chosen_center_negative_at_end=local_end < 0, first_nonnegative_center=crossing, quotient_one=quotient_one(n, t, K)))
    late = [quotient_one(n, t, K) for t, K in ((4152, 1), (4184, 32), (4224, 112))]
    crossings = [r['first_nonnegative_center'] for r in actual]
    require(crossings[0] is None and
            [r['clock'] for r in crossings[1:]] == [100, 205, 275, 468, 705],
            'whole-word sign failures of the selected local centers')
    require(crossings[1]['value'] == '27929/67099', 'immediate positive-center counterexample')
    require(small_checks == 252, 'joint-height independent comparison domain')
    require(all((z['candidates'] == 0 for z in (a['quotient_one'] for a in actual))), 'joint_height: obligation 159')
    require(all((z['near_optimal_candidates'] > 0 for z in late)), 'joint_height: obligation 160')
    require([z['least_local_near_original_optimum']['cancelled_threes'] for z in late] ==
            [586, 545, 460], 'late contact quotient one conductor choices')
    signed = []
    for n0 in (1, 5, 17):
        L = 2 * n0.bit_length() + 5
        modulus = 2 ** L
        v = (modulus - 1) // n0
        if v % 2 == 0:
            v -= 1
        u = modulus - n0 * v
        zeta = F(-u, v)
        require(gcd(u, v) == 1 and u > 0, 'joint_height: obligation 172')
        x, zz = (n0, zeta)
        for _ in range(L):
            require(zz < 0 and zz.denominator % 2 and (zz.numerator % 2 == x % 2), 'joint_height: obligation 175')
            e = x % 2
            x = (3 * x - 1) // 2 if e else x // 2
            zz = (3 * zz - 1) / 2 if e else zz / 2
        require(zz < 0, 'joint_height: obligation 179')
        signed.append(dict(start=n0, precision=L, height=u + v, all_sign_guards=True))
    ctl = controls()
    out = dict(complete_small_center_comparisons=small_checks, actual_output_bursts=actual, late_input_word_probes=late, signed_whole_word_centers=signed, native_cycles=ctl)
    (HERE / 'joint_height.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(dict(actual_output_bursts=actual, late_input_word_probes=late, signed_whole_word_centers=signed), indent=2))
if __name__ == '__main__':
    main()
