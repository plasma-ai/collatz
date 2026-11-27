"""Exact finite tests and symbolic checks for fixed-original terminal transport.

No finite panel is promoted to universal coverage. Large exponent examples are
checked by modular word arithmetic, without materializing exponential inputs.
"""
from fractions import Fraction
import json
from pathlib import Path
from terminal_panel import T, trace, words, affine, require, rho, kappa, v
from terminal_repairs import build_sources

HERE = Path(__file__).resolve().parents[1] / "output"


def replay(n, word):
    result = [n]
    for c in word:
        require(n % 2 == (c == 'O'), 'native word')
        n = T(n)
        result.append(n)
    return result


def native_residue(word):
    a, b, d = affine(word)
    return (-b * pow(a, -1, d)) % d, d


def full_source_fixtures():
    labels = build_sources(7936)
    result = []
    for R in (28, 704, 872, 1696, 2752, 4256, 7936):
        i = v(R, 2); U = 3**i * (R // 2**i)
        xs = trace(U - 1)
        lower = trace(U // 3 - 1)
        t = len(lower) - 1
        pc = next(c for c, y in enumerate(xs) if labels.get(y, 7937) < R)
        qpay = labels[xs[pc]]
        ds = trace(qpay - 1) + [2]
        dc = ds.index(xs[pc])
        row = {'R': R, 'active_q': R//2, 'deadline': t,
               'terminal': xs[t], 'first_full_payment_clock': pc,
               'paying_q': qpay, 'donor_head_clock': dc,
               'meeting': xs[pc], 'upper_from_terminal': words(xs[t:pc+1]),
               'donor_word': words(ds[:dc+1])}
        if R == 28:
            union = set()
            witnesses = []
            for q in range(2, R, 2):
                if q % 3 == 0: continue
                path = trace(q-1) + [2]
                union.update(path)
                witnesses.append({'q': q, 'path': path})
            require(not set(xs[:t+1]) & union, 'complete deadline exclusion')
            row.update({'source_prefix': xs[:t+1], 'all_smaller_states': sorted(union),
                        'all_smaller_traces': witnesses})
        if R == 2752:
            K = kappa(xs[t]+1); qnew = K//4
            require(K == 5960 and qnew == 1490 and R//2 < qnew < R,
                    'larger but originally admissible companion')
            dsnew = trace(qnew-1) + [2]
            cc = next(c for c, y in enumerate(xs) if c >= t and y in dsnew)
            dd = dsnew.index(xs[cc])
            row['direct_repair_1490'] = {
                'source_clock': cc, 'donor_clock': dd, 'meeting': xs[cc],
                'upper_word_from_terminal': words(xs[t:cc+1]),
                'donor_word': words(dsnew[:dd+1])}
        result.append(row)
    return result


def val2_fraction(x):
    require(x != 0, 'nonzero valuation')
    return v(abs(x.numerator), 2) - v(x.denominator, 2)


def power_exponent(vv):
    # k = 1 mod 2^vv, k = 5 mod 18, and v2(k-1) = vv exactly.
    a = (2 * pow(pow(2, vv-1, 9), -1, 9)) % 9
    if a % 2 == 0: a += 9
    k = 1 + (2**vv)*a
    require(k >= 5 and k % 18 == 5 and v(k-1, 2) == vv,
            'power exponent simultaneous guards')
    return k


def bounded_clock_obstruction():
    result = []
    for N in (2, 4, 8, 16, 32, 64):
        vv = N+4
        k = power_exponent(vv)
        bits = N+6
        umod = pow(3, k, 2**bits)
        require(umod == 3, 'high precision shadow')
        uw = ('EO' * (N//2+1))[:N]
        lw = ('EO' + 'E'*N)[:N]
        ur, ud = native_residue(uw)
        lr, ld = native_residue(lw)
        require((umod-1-ur) % ud == 0, 'source native shadow')
        require((umod*pow(9,-1,2**bits)-1-lr) % ld == 0,
                'quarter native shadow')
        uu = []; ll = []
        for t in range(N+1):
            au,bu,du = affine(uw[:t]); al,bl,dl = affine(lw[:t])
            uu.append(Fraction(au*2+bu, du))
            ll.append((al*Fraction(-2,3)+bl)/dl)
        require(all(x != y for x in uu for y in ll), 'rational shadows separated')
        vmax = max(val2_fraction(x-y) for x in uu for y in ll)
        require(vmax == 3 and vv+2-N > vmax,
                'perturbation cannot cancel a shadow difference')
        result.append({'clock_bound': N, 'k': k, 'valuation_k_minus_one': vv,
                       'max_shadow_difference_v2': vmax,
                       'min_perturbation_v2': vv+2-N,
                       'upper_word': uw, 'quarter_word': lw})
    return result


def valuation_macro():
    result = []
    for vv in range(1, 13):
        k = power_exponent(vv)
        U = 3**k
        d = (U-3)//(3*2**(vv+2))
        require(3*2**(vv+2)*d == U-3 and d % 2 == 1 and d >= 5,
                'positive odd deflated driver')
        t = vv+2
        uw = ('EO' * (t//2) + ('E' if t%2 else ''))
        lw = 'EO' + 'E'*vv
        up = replay(U-1, uw); low = replay(U//9-1, lw)
        aa = vv//2+2; delta = 2 if vv%2==0 else 1
        require(low[-1] == d and up[-1] == 3**aa*d+delta,
                'valuation macro relation')
        require(min(low)>1, 'no first-hit clock overrun')
        up1 = T(up[-1]); lo1 = T(d)
        a1 = aa if delta==2 else aa-1
        b1 = Fraction(7-3**a1,2) if delta==2 else Fraction(1-3**a1,2)
        require(up1 == 3**a1*lo1+b1 and b1.denominator==1 and b1<0,
                'negative defect follow-up')
        result.append({'v':vv, 'k':k, 'clock':t, 'upper_word':uw,
                       'lower_word':lw, 'new_multiplier_exponent':aa,
                       'new_offset':delta, 'following_multiplier_exponent':a1,
                       'following_offset':int(b1), 'driver_bits':d.bit_length()})
    return result


def second_terminal():
    R=28; old_q=14; k=5; new_q=2**(k-2)
    upper=trace(3**k-1); lower=trace(3**(k-2)-1)
    t=len(lower)-1; y=upper[t]; K=kappa(y+1)
    require(new_q<old_q<R and t==8 and y==233 and K==104,
            'second terminal on same original')
    require(2*(K//(2**v(K,2)))==26>new_q,
            'same-unit decrease fails after legitimate first decrease')
    return {'R':R,'first_companion':old_q,'second_companion':new_q,
            'source_word':words(upper[:t+1]),'companion_word':words(lower),
            'second_deadline':t,'second_terminal':y,'incoming_rank':K,
            'smallest_same_unit_rank':26}


def main():
    output = {'qualification': 'Finite witnesses and exact algebraic guards only; no universal selector.',
              'full_source_fixtures':full_source_fixtures(),
              'bounded_clock_obstruction':bounded_clock_obstruction(),
              'valuation_macro':valuation_macro(),
              'second_terminal':second_terminal()}
    (HERE/'terminal_transport.json').write_text(json.dumps(output,indent=2)+'\n')
    for row in output['full_source_fixtures']:
        print({k: val for k,val in row.items() if k not in
               ('all_smaller_traces','all_smaller_states','donor_word','upper_from_terminal')})
    print('bounded-clock tests',len(output['bounded_clock_obstruction']))
    print('valuation-macro tests',len(output['valuation_macro']))


if __name__ == '__main__':
    main()
