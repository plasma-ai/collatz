"""Exact first tests of linear exit kernels and the quinary transfer.

All histories are finite; only the two specified
cycles are asserted infinite. No data here asserts DIV or infinite H2.
"""
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
from evidence_paths import output_path
from itertools import combinations
import json
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
UTIL = ROOT / 'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/cofinal_banks/evidence/util'
sys.path.insert(0, str(UTIL))
import delayed_failure as df
import delayed_short as ds
lt, ar, ker, lat = df.lt, df.ar, df.ker, df.lat
from sympy import Matrix


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def coeff(e, beta=1):
    return (1 + beta * e['y'], -beta * e['y'])


def rows(E, H, j, beta=1):
    return [tuple(sum(c * H[e['T'] + j + h][k]
                      for h, c in enumerate(coeff(e, beta))) for k in (1, 2))
            for e in E]


def constraints(z, E, H, R, beta=1):
    return [[ker.val(row, z) for row in rows(E, H, j, beta)]
            for j in range(1, R + 1)]


def pick_kernel(z, H, E, R, beta=1):
    if not R:
        return E[:2], [(1, 0), (0, 1)]
    C = Matrix(lat.independent(constraints(z, E, H, R, beta)))
    if not C.rows:
        return E[:2], [(1, 0), (0, 1)]
    inds = list(C.rref()[1])
    quot = C[:, inds].inv() * C
    extra = []
    for i in range(max(inds) + 1, len(E)):
        if all(df.vq(x) >= 1 for x in quot[:, i]):
            extra.append(i)
            if len(extra) == 2:
                break
    if len(extra) < 2:
        return None
    js = inds + extra
    bank = [E[i] for i in js]
    K, _, _ = ker.kernel_Z([[int(row[i]) for i in js] for row in C.tolist()])
    need(len(K) == 2, 'saturated rank-two linear delayed kernel')
    return bank, K


def optimize(z, H, E, R, beta=1, cap=300000):
    selected = pick_kernel(z, H, E, R, beta)
    if not selected:
        return dict(z=z, R=R, verdict='finite_bank_exhausted')
    bank, K = selected
    rho = [sum(map(abs, coeff(e, beta))) for e in bank]
    aa = [e['a'] for e in bank]
    U, V = lat.gauss(K, rho)
    AU, AV = ker.dot(U, aa), ker.dot(V, aa)
    J = R + 1
    while J < min(R + 40, len(H) - max(e['T'] for e in bank) - 1):
        RR = rows(bank, H, J, beta)
        FU, FV = ker.mix(U, RR), ker.mix(V, RR)
        eu, ev = ker.val(FU, z), ker.val(FV, z)
        if eu or ev:
            break
        J += 1
    else:
        return dict(z=z, R=R, verdict='no_failure_in_finite_horizon')
    need(AU % 2 or AV % 2, 'odd genuine initial multiplier')
    best = None

    def consider(s, t):
        nonlocal best
        if (s * AU + t * AV) % 2 != 1 or s * eu + t * ev == 0:
            return
        w = tuple(s * u + t * v for u, v in zip(U, V))
        F = tuple(s * f + t * g for f, g in zip(FU, FV))
        rec = (lt.weight_price(w, rho), -ar.Qfrac(F, z), w, F, s, t)
        if best is None or rec < best:
            best = rec

    for s in range(-2, 3):
        for t in range(-2, 3):
            consider(s, t)
    need(best is not None, 'odd nonzero vector in rank-two bank')
    a, b, c = (lat.gram(U, U, rho), lat.gram(U, V, rho), lat.gram(V, V, rho))
    tmax = isqrt(best[0] ** 2 * a // (a * c - b * b))
    if 2 * tmax + 1 > cap:
        return dict(z=z, R=R, verdict='price_envelope_too_large', tmax=tmax)
    for t in range(-tmax, tmax + 1):
        if AU % 2 == 0 and t * AV % 2 != 1:
            continue
        for q in [Fraction(-t * v, u) for u, v in zip(U, V) if u]:
            f = q.numerator // q.denominator
            for s in range(f - 4, f + 5):
                consider(s, t)
    price, negQ, w, F, _, _ = best
    zero = tuple(ev // gcd(eu, ev) * u - eu // gcd(eu, ev) * v
                 for u, v in zip(U, V))
    zero_odd = ker.dot(zero, aa) % 2 == 1
    zp = lt.weight_price(zero, rho) if zero_odd else None
    for j in range(J):
        need(ker.val(ker.mix(w, rows(bank, H, j, beta)), z) == 0, 'all earlier zeros')
    for j in range(min(40, len(H) - max(e['T'] for e in bank) - 1)):
        FF = ker.mix(w, rows(bank, H, j, beta))
        need(FF[0] % 2 == 1 and gcd(*FF) % 2 == 1, 'exact odd content at all tested shifts')
        ee = ker.val(FF, z)
        if ee:
            need(ar.v2(ee // gcd(*FF)) >= min(e['T'] for e in bank) + j + 1,
                 'linear primitive lower precision')
    out = dict(z=z, R=R, J=J, times=[e['T'] for e in bank], weights=w,
               multiplier=ker.dot(w, aa), price=price, row=F, content=gcd(*F),
               precision=ar.v2(ker.val(F, z) // gcd(*F)), Q=-negQ,
               zero_odd=zero_odd, zero_minimum_price=zp,
               cheaper_than_odd_zero=zp is None or price < zp,
               output_rank=int(Matrix([FU, FV]).det() != 0) + 1,
               verdict='complete_price_minimum')
    # A separate complete full-content Q census at twice the exact minimum.
    budget = 2 * price
    tmax = isqrt(budget * budget * a // (a * c - b * b))
    scanned = 0
    qbest = best
    for t in range(-tmax, tmax + 1):
        lows, highs = [], []
        for u, v, rr in zip(U, V, rho):
            if u:
                ends = sorted((Fraction(-budget, rr) - t * v, Fraction(budget, rr) - t * v))
                ends = sorted(x / u for x in ends)
                lows.append(-((-ends[0].numerator) // ends[0].denominator))
                highs.append(ends[1].numerator // ends[1].denominator)
        lo, hi = max(lows), min(highs)
        scanned += max(0, hi - lo + 1)
        if scanned > cap:
            out['quality_search'] = dict(verdict='envelope_too_large', budget=budget,
                                         candidate_bound_so_far=scanned)
            return out
        for s in range(lo, hi + 1):
            if (s * AU + t * AV) % 2 != 1 or s * eu + t * ev == 0:
                continue
            ww = tuple(s * u + t * v for u, v in zip(U, V))
            pp = lt.weight_price(ww, rho)
            if pp > budget:
                continue
            FF = tuple(s * f + t * g for f, g in zip(FU, FV))
            rec = (pp, -ar.Qfrac(FF, z), ww, FF, s, t)
            if (rec[1], rec[0]) < (qbest[1], qbest[0]):
                qbest = rec
    out['quality_search'] = dict(verdict='complete', budget=budget, candidates=scanned,
                                 Q=-qbest[1], price=qbest[0], weights=qbest[2], row=qbest[3],
                                 content=gcd(*qbest[3]))
    return out


def pair_tests():
    counts = dict(single_root=0, first_correction=0, tied_formula=0,
                  same_shift_content=0, nonrepeated_nonzero=0)
    controls = []
    for z, p, beta in ((28, 3, 1), (704, 3, 1), (77032, 3, 1),
                       (63728128, 3, 1), (2, 3, 1), (4, 3, -1), (8, 3, -1),
                       (40, 3, -1), (22, 5, 1)):
        H = ker.generalized_history(z, 600, p, beta, False)
        E = [e for e in ker.generalized_exits(z, H, beta) if e['u'] + 32 < len(H)][:55]
        for e in E:
            need(rows([e], H, 0, beta)[0] == (e['a'], -z * e['a']), 'linear exit root')
            counts['single_root'] += 1
        for i in range(len(E) - 1):
            for j in range(i + 1, min(i + 5, len(E))):
                bank = [E[i], E[j]]
                e0, e1 = bank
                n0, n1 = (e['a'] * z + e['b'] for e in bank)
                hh = gcd(n0, n1)
                w = (n1 // hh, -n0 // hh)
                A = sum(ww * e['a'] for ww, e in zip(w, bank))
                need(A % 2 == 1, 'odd pair multiplier')
                k = min(e['u'] - e['T'] for e in bank)
                predicted = [A, -z * A]
                for ww, e in zip(w, bank):
                    if e['u'] - e['T'] == k:
                        cc = -beta * e['y']
                        predicted[0] += ww * cc * (p - 1) * e['a']
                        predicted[1] += ww * cc * ((p - 1) * e['b'] + beta * (p - 2) * 2 ** e['u'])
                F = ker.mix(w, rows(bank, H, k, beta))
                need(tuple(predicted) == F, 'changed p and beta branch correction')
                for jj in range(k):
                    need(ker.mix(w, rows(bank, H, jj, beta)) == (A, -z * A), 'moment plateau')
                counts['first_correction'] += 1
                if e0['u'] - e0['T'] == e1['u'] - e1['T']:
                    q0, q1 = e0['q'], e1['q']
                    rhs = -beta * Fraction(2 ** e1['u'], gcd(q0, q1)) * (q0 - q1) * (
                        (p - 1) * 2 ** k * q0 * q1 - (p - 2))
                    need(ker.val(F, z) == rhs, 'complete tied pair evaluation')
                    counts['tied_formula'] += 1
                if e0['y'] != e1['y']:
                    need(ker.val(F, z) != 0, 'distinct positive exits give first failure')
                    counts['nonrepeated_nonzero'] += 1
                for jj in range(12):
                    FF = ker.mix(w, rows(bank, H, jj, beta))
                    need(FF[0] % 2 and gcd(*FF) % 2, 'all-shift odd pair content')
                    counts['same_shift_content'] += 1
        if z in (2, 4):
            bank = E[:2]
            ns = [e['a'] * z + e['b'] for e in bank]
            gg = gcd(*ns)
            w = (ns[1] // gg, -ns[0] // gg)
            need(all(ker.val(ker.mix(w, rows(bank, H, j, beta)), z) == 0 for j in range(80)),
                 'cycle vanishing control')
            controls.append(dict(z=z, p=p, beta=beta, times=[e['T'] for e in bank], weights=w))
    return dict(counts=counts, controls=controls)


def main():
    pair = pair_tests()
    minima = []
    for z, p in ((28, 3), (704, 3), (63728128, 3), (22, 5)):
        H = ker.generalized_history(z, 800, p, 1, False)
        seen = set()
        repeat = len(H)
        for t, (y, *_) in enumerate(H):
            if y in seen:
                repeat = t
                break
            seen.add(y)
        E = [e for e in ker.generalized_exits(z, H) if e['T'] + 45 < repeat][:50]
        for R in (0, 1, 2, 4, 8):
            rec = optimize(z, H, E, R)
            rec['p'] = p
            minima.append(rec)
    # This audit uses the square construction exactly as retained, now on p=5.
    transfer = []
    H = ker.generalized_history(22, 800, 5, 1, False)
    need(all(y % 3 == 1 for y, *_ in H), 'quinary original-integer shifted lattice')
    E = [e for e in ker.generalized_exits(22, H) if e['T'] > ar.v2(22)][:50]
    for R in (0, 1, 2, 4, 8, 12):
        transfer.append(df.construct(22, H, E, R))
    return dict(pair=pair, minima=minima, quinary_square_transfer=transfer)


if __name__ == '__main__':
    result = main()
    dest = output_path(Path(__file__).stem + '.json')
    dest.write_text(json.dumps(result, indent=2, default=str) + '\n')
    print(json.dumps(dict(pair=result['pair'], minima=[
        {k: r.get(k) for k in ('z', 'p', 'R', 'J', 'times', 'verdict', 'price', 'Q',
                              'zero_minimum_price', 'cheaper_than_odd_zero', 'quality_search')}
        for r in result['minima']],
        quinary_transfer_count=len(result['quinary_square_transfer'])), default=str, indent=2))
