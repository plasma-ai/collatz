"""Test a selected-direction repair after a genuine native departure.

The family first follows EEC and then (EEEC EEC). Every letter belongs to
the same explicitly constructed positive integer source. Full pd is checked
against its entire computed ordinary future to the known cycle. The sources
vary; no cofinal obstruction on one infinite original is claimed.
"""
from fractions import Fraction as F
from math import gcd
import json
import sys

from body_arithmetic import need


def v2(n):
    need(n != 0, 'nonzero valuation')
    n = abs(n)
    return (n & -n).bit_length()-1


def native_content(n, p, cap):
    n, result, i = abs(n), 1, 0
    while i < cap and n % p == 0:
        n //= p
        result *= p
        i += 1
    return result, i


def word_affine(word, p=3):
    a, E = 1, 0
    for t, letter in enumerate(word):
        if letter == 'E':
            a, E = p*a, p*E
        else:
            E += 2**t
    return a, E, 2**len(word)


def source_for(word, p=3):
    a, E, two = word_affine(word, p)
    z = (-E*pow(a, -1, two)) % two
    if z <= 1:
        z += two
    return z


def finish(z, p=3, cap=100000):
    ys = [z]
    seen = {}
    while ys[-1] not in seen:
        need(len(ys) < cap, 'finite fixture reached an actual cycle within cap')
        seen[ys[-1]] = len(ys)-1
        y = ys[-1]
        ys.append(p*y//2 if y % 2 == 0 else (y+1)//2)
    start = seen[ys[-1]]
    cycle = ys[start:-1]
    ys.extend(cycle[1:]+cycle[:1])
    return ys, start, cycle


def run(K, J, q=2, P=16, p=3):
    first, second = 'EEC', 'EEECEEC'
    word = first*K+second*J
    z = source_for(word, p)
    ys, cycle_start, cycle = finish(z, p)
    need(cycle == [2, 3] or cycle == [3, 2], 'native-three eventual known cycle')
    N0, N = len(first)*K, len(word)
    actual = ''.join('E' if y % 2 == 0 else 'C' for y in ys[:N])
    need(actual == word and min(ys[:N+1]) >= z, 'one actual source and entire floor')
    departure = next(t for t in range(N0, len(ys))
                     if ('E' if ys[t] % 2 == 0 else 'C') != first[t % 3])
    need(departure == N0+2, 'first actual departure from old root shadow')
    pd = [False]*len(ys)
    suffix = -10**10
    for t in range(len(ys)-1, -1, -1):
        score = 3*v2(ys[t])-2*t
        suffix = max(suffix, score)
        pd[t] = score == suffix
    first_drop = next(t for t, y in enumerate(ys) if y < z)
    box = [(al, be) for al in range(1, P+1) for be in range(-P, P+1)
           if gcd(al, be) == 1]
    a, E, two, k = 1, 0, 1, 0
    eligible = pairtests = 0
    first_pair = first_pair_any = None
    early_counts = []
    macro_exclusions = []
    max_count_second = 0
    end_search = max(first_drop, N)+30
    end_search = min(end_search, cycle_start)
    Ablock, Eblock, Bblock = word_affine(second, p)
    Delta = Ablock-Bblock
    need((Ablock, Eblock, Bblock, Delta) == (243, 136, 128, 115), 'native block data')
    rho_start = F(2, 3)**(2*K)*2**K
    need(rho_start == F(8, 9)**K, 'whole old prefix density')
    for t in range(end_search+1):
        Y = ys[t]
        need(a*z+E == two*Y, 'unchanged-source prefix at every test')
        if t >= departure:
            good = []
            for al, be in box:
                S = al*Y+be
                if S <= 0:
                    continue
                j, w = v2(S), v2(al)
                if w > t or t+j-w < v2(z):
                    continue
                native, i = native_content(S, p, k)
                numerator = two*2**j*native
                denominator = a*al+abs(E*al+two*be)
                pairtests += 1
                if q*numerator >= denominator:
                    good.append((al, be, j, i, F(numerator, denominator)))
            if t <= N:
                max_count_second = max(max_count_second, len(good))
            if t < departure+22:
                early_counts.append({'t': t, 'full_pd': pd[t], 'depth': v2(Y),
                                     'good': [[a_, b_] for a_, b_, *_ in good]})
            if len(good) >= 2 and first_pair_any is None:
                first_pair_any = t
            if pd[t] and 1 <= v2(Y) <= 3:
                eligible += 1
                if len(good) >= 2 and first_pair is None:
                    rows = []
                    for al, be, j, i, Q in good[:2]:
                        rawA, rawB = a*al, E*al+two*be
                        G = gcd(rawA, rawB)
                        A, B = rawA//G, rawB//G
                        need(A % 2 and Q == F(2**v2(A*z+B), A+abs(B)), 'direct original quality')
                        rows.append({'local': [al, be], 'A': A, 'B': B, 'Q': str(Q),
                                     'nu': v2(A*z+B), 'local_two': j, 'local_native': i,
                                     'original_odd_core': (A*z+B)//2**v2(A*z+B)})
                    first_pair = {'t': t, 'wait': t-departure, 'Y': Y, 'depth': v2(Y),
                                  'Y_over_source': str(F(Y, z)), 'H': str(F(a+E, two)),
                                  'before_floor_loss': t < first_drop, 'rows': rows}
            if t >= N0 and (t-N0) % len(second) == 0:
                jmacro = (t-N0)//len(second)
                if 0 <= jmacro < J:
                    Dbound = (Delta+Eblock)*P
                    quality_bound = rho_start*F(Bblock, Ablock)**jmacro*(Delta*P+Eblock)
                    applies = (Dbound < 2**(len(second)*(J-jmacro))
                               and Dbound < p**(second.count('E')*jmacro)
                               and q*quality_bound < 1)
                    if applies:
                        need(not good, 'complete-box exclusion predicted by two contents')
                        macro_exclusions.append({'j': jmacro, 't': t, 'full_pd': pd[t],
                                                 'depth': v2(Y), 'Q_upper': str(quality_bound)})
        if Y % 2 == 0:
            a, E, k = p*a, p*E, k+1
        else:
            E += two
        two *= 2
    return {'K': K, 'J': J, 'q': q, 'P': P, 'source_z': z,
            'source_bits': z.bit_length(), 'departure': departure,
            'second_block_end': N, 'first_floor_loss': first_drop,
            'cycle_entry': cycle_start, 'first_pair_any_cut': first_pair_any,
            'first_full_pd_pair': first_pair, 'complete_local_pairs_checked': pairtests,
            'eligible_pd_cuts_checked': eligible, 'early_counts': early_counts,
            'max_good_during_second_block': max_count_second,
            'macro_exclusions': macro_exclusions}


if __name__ == '__main__':
    jobs = [(64, 16), (64, 32), (64, 64), (64, 128)]
    if len(sys.argv) > 1:
        jobs = [(int(sys.argv[1]), int(sys.argv[2]))]
    print(json.dumps([run(*args) for args in jobs], indent=2))
