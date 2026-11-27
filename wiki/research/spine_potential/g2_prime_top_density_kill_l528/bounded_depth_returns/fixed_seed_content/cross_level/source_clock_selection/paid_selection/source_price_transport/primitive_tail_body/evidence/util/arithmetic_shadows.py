"""First tests for dynamics-sensitive repairs of the price supplier.

Word entropy and finite ordinary lifts do not assert an infinite ordinary
counterexample. Rational-tail comparisons are expressly formal extensions.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, log2
from pathlib import Path
import json

from body_arithmetic import orbit, need


def rat_word(num, den, length, p=3):
    need(den > 0 and den % 2, '2-adic rational denominator')
    word = []
    for _ in range(length):
        if num % 2 == 0:
            num = p*num//2
            word.append('E')
        else:
            num = (num+den)//2
            word.append('C')
    return ''.join(word)


def shadow_test(m, P):
    ell = m//2
    roots = [(a, b) for a in range(1, P+1, 2) for b in range(-P, P+1)
             if gcd(a, b) == 1]
    forbidden = {rat_word(-b, a, ell) for a, b in roots}

    @lru_cache(None)
    def count(t, k, run):
        if t == m:
            return int(run == 0)  # end in C for the periodic formal continuation
        ans = 0
        if run < 3:
            ans += count(t+1, k+1, run+1)
        if 3**k >= 2**(t+1):
            ans += count(t+1, k, 0)
        return ans

    total = count(3, 3, 3)  # initial EEE gives depth three at the first cut
    union_bound = (m-ell+1)*len(forbidden)*2**(m-ell)
    need(total > union_bound, 'high-density full-pd-compatible words exceed all small shadows')
    fixtures = json.loads((Path(__file__).resolve().parent.parent/'assets'/'acquisition_fixtures.json').read_text())
    witness = next(r['word'] for r in fixtures['shadows'] if (r['m'], r['P']) == (m, P))
    need(len(witness) == m and set(witness) == {'E', 'C'}, 'retained exact shadow word')
    need(witness.startswith('EEE') and witness.endswith('C')
         and max(map(len, (witness+witness).split('C'))) <= 3, 'word boundary and run conditions')
    a, E, k = 1, 0, 0
    for t, letter in enumerate(witness):
        if letter == 'E':
            a *= 3
            E *= 3
            k += 1
        else:
            E += 2**t
        need(a >= 2**(t+1), 'all-prefix real multiplier floor')
    mod = 2**m
    residue = (-E*pow(a, -1, mod)) % mod
    z = residue+mod
    ys, aa, ee, ks = orbit(z, 3, m)
    actual_word = ''.join('E' if y % 2 == 0 else 'C' for y in ys[:-1])
    need(actual_word == witness and min(ys) >= z, 'one ordinary finite original and full observed floor')
    need(all((witness+witness)[j:j+ell] not in forbidden for j in range(m)),
         'all cyclic positions checked, not only the initial word')
    # The infinite periodic formal source is exactly negative rational.
    rational_source = F(-E, a-mod)
    need(rational_source < 0 and rat_word(rational_source.numerator,
                                         rational_source.denominator, 2*m) == witness+witness,
         'signed rational periodic control; no positive ordinary extension')
    return {'m': m, 'P': P, 'shadow_length': ell, 'roots': len(roots),
            'distinct_forbidden_blocks': len(forbidden), 'admissible_words': total,
            'shadow_union_upper_bound': union_bound, 'strict_ratio': str(F(total, union_bound)),
            'witness': witness, 'E_count': k, 'source_z': z,
            'finite_final_state': ys[-1], 'periodic_rational_source': str(rational_source)}


def window_test(maxdepth):
    points = [0]
    out = []
    for n in range(1, maxdepth+1):
        mod = 8**n
        inv9 = pow(9, -1, mod)
        points = [((8*y-e)*inv9) % mod for y in points for e in (0, 1)]
        survivors = 0
        for residue in points:
            y0 = residue if residue else mod
            ys, es = [y0], []
            for _ in range(n):
                y = ys[-1]
                need(y % 8 in (0, 7), 'finite G98 residue')
                e = int(y % 8 == 7)
                es.append(e)
                ys.append((9*y+e)//8)
            # Both terminal tail extrema, all future zero or all future one,
            # obey the proposed real-size constraint at every finite time.
            for terminal in (F(0), F(1)):
                ds = [terminal]
                for e in reversed(es):
                    ds.append((e+8*ds[-1])/9)
                ds.reverse()
                K = y0+ds[0]
                for i in range(n+1):
                    need(0 <= ds[i] <= 1 and K*F(9, 8)**i == ys[i]+ds[i],
                         'real shadow inequality is automatic, endpoint included')
            survivors += 1
        need(survivors == 2**n, 'adding the real constraint removes no class')
        out.append({'n': n, 'before': len(points), 'after': survivors})
    return out


def finite_tail_test():
    # Actual observed five-map source through H only. There is no claimed
    # infinite tail for that source. Formal suffixes compare missing input.
    z, p, H = 22, 5, 1200
    ys, aa, ee, ks = orbit(z, p, H)
    C, rho, Y = F(ee[H], aa[H]), F(2**H, aa[H]), ys[H]
    need(aa[H]*z+ee[H] == 2**H*Y, 'one actual observed source')
    rstar = F(4, p*p-8)
    L_EEC = z+C+rho*rstar
    J = (Y//z).bit_length()-1
    need(J >= 1 and Y >= 2**J*z, 'C stretch keeps the formal real floor')
    L_stretch = z+C+rho*((2**J-1)+2**J*rstar)
    difference = L_stretch-L_EEC
    need(difference == rho*(2**J-1)*(1+rstar) and difference > F(1, 4),
         'formal tail uncertainty is macroscopic despite a tiny rho')
    # Compare finite rational proxies, without estimating the actual L.
    data = json.loads((Path(__file__).resolve().parent.parent/'assets'/'native_five_proxy_rows.json').read_text())
    errors = []
    for row in data:
        t = row['cut']
        rt = F(2**t, aa[t])
        for selected in row['selected']:
            A, B = selected['A'], selected['B']
            al, be = selected['local']
            G = gcd(2**t*A, aa[t]*B-A*ee[t])
            need(gcd(A, B) == 1 and A % 2 == 1, 'retained primitive original')
            need((2**t*A//G, (aa[t]*B-A*ee[t])//G) == (al, be), 'actual proxy-row local pullback')
            need(row['Y'] == ys[t] and max(al, abs(be)) == selected['price'], 'actual proxy-row state and price')
            val = A*z+B
            nu = (val & -val).bit_length()-1
            d = val//2**nu
            # A=p^r*h, an exact S-unit approximation to L has numerator
            # 2^nu*d/p^r and denominator h, and its tail error is explicit.
            r = 0
            h = A
            while h % p == 0:
                h //= p
                r += 1
            approx = F(2**nu*d, A)
            err = abs(approx-L_EEC)
            al, be = selected['local']
            Rformal = (L_EEC-z-F(ee[t], aa[t]))/rt
            need(err == rt*abs(F(be, al)-Rformal), 'tail approximation exact error')
            errors.append({'cut': t, 'local': [al, be],
                           'proxy_error_log2': log2(err.numerator)-log2(err.denominator)
                           if err else None,
                           'rho_log2': log2(rt.numerator)-log2(rt.denominator),
                           'Rformal': float(Rformal)})
    return {'actual_prefix_H': H, 'Y_bits': Y.bit_length(),
            'partial_C': float(C), 'rho_log2': log2(rho.numerator)-log2(rho.denominator),
            'formal_C_stretch': J, 'formal_L_difference': str(difference),
            'formal_L_difference_float': float(difference), 'proxy_errors': errors,
            'actual_infinite_L_certified': False}


res = {'shadow_entropy': [shadow_test(128, 16), shadow_test(192, 32)],
       'window_plus_real_size': window_test(12),
       'tail_precision_first_test': finite_tail_test()}
print(json.dumps(res, indent=2))
