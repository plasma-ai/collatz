"""Exact rounding, nonseparation, and repair diagnostics for L1118-L1119."""

from collections import Counter
from fractions import Fraction as F
from math import comb, floor, gcd
import json

from .exact import WIKI, check, period, rho, rotate, words, path


def direct_numerators(w, multiplier=3, forcing=1):
    """Literal ordered-position formula, separate from the rotation recurrence."""
    k = sum(w)
    result = []
    for i in range(len(w)):
        positions = [j for j, bit in enumerate(rotate(w, i)) if bit]
        result.append(forcing * sum(multiplier**(k-1-j) * 2**p
                                    for j, p in enumerate(positions)))
    return result


def coordinates(w, multiplier=3, forcing=1):
    length, weight = len(w), sum(w)
    d = 2**length - multiplier**weight
    nums, current = [], forcing * rho(w, multiplier)
    initial = current
    for bit in w:
        nums.append(current)
        value = multiplier**bit * current + forcing*d*bit
        check(value % 2 == 0, 'integral rotation recurrence')
        current = value//2
    check(current == initial, 'cyclic numerator closure')
    g = gcd(abs(d), abs(initial))
    q = abs(d)//g
    sign = 1 if d > 0 else -1
    reduced = [sign*v//g for v in nums]
    check(gcd(*reduced) == 1, 'primitive reduced coordinate vector')
    check(all(gcd(v, q) == 1 for v in reduced), 'common reduced denominator')
    return d, nums, q, reduced


def rounding(w, modulus=None, multiplier=3, forcing=1):
    length, weight = len(w), sum(w)
    check(length >= 2 and weight > 0, 'rounding word domain')
    d, nums, q, reduced = coordinates(w, multiplier, forcing)
    if modulus is None:
        check(multiplier == 3 and forcing == 1, 'transfer modulus specialization')
        depth = (3**weight//2**weight - 1).bit_length()
        modulus = 2**(length+depth)
    check(modulus >= 1 and modulus & (modulus-1) == 0, 'dyadic modulus')
    s = max(range(length), key=lambda i: abs(reduced[i]))
    amax, odd = abs(reduced[s]), [i for i, bit in enumerate(w) if bit]
    alpha = modulus*pow(amax, -1, q) % q if q > 1 else 0
    beta = (modulus-alpha*amax)//q
    cstar = [0]*length
    cstar[s] = alpha*(1 if reduced[s] > 0 else -1)

    def addrow(vector, i, coefficient):
        vector[i] -= multiplier**w[i]*coefficient
        vector[(i+1) % length] += 2*coefficient

    addrow(cstar, odd[0], forcing*beta)
    check(sum(c*v for c, v in zip(cstar, reduced)) == modulus, 'integer fiber point')
    v = [F(-c) for c in cstar]
    v[s] += F(modulus, reduced[s])
    affine, a, b = [], F(0), F(1)
    for i, bit in enumerate(w):
        a, b = (2*a-v[i])/multiplier**bit, 2*b/multiplier**bit
        affine.append((a, b))
    ylast = a/(1-b)
    y = [a+b*ylast for a, b in affine]
    check(all(2*y[i-1]-multiplier**w[i]*y[i] == v[i] for i in range(length)),
          'dual recurrence solves the residual')
    check(sum(y[i] for i in odd) == 0, 'odd row coefficients have zero sum')
    correction = [0]*length
    for i, bit in enumerate(w):
        if not bit:
            addrow(correction, i, floor(y[i]+F(1, 2)))
    partial, sigma = F(0), 3*(length-weight)
    for first, second in zip(odd, odd[1:]):
        partial += y[first]
        rounded = floor(partial+F(1, 2))
        addrow(correction, first, rounded)
        addrow(correction, second, -rounded)
        row = [0]*length
        addrow(row, first, 1)
        addrow(row, second, -1)
        sigma += sum(map(abs, row))
    c = [a+b for a, b in zip(cstar, correction)]
    norm, height = sum(map(abs, c)), F(amax, q)
    mu = norm*height/modulus
    check(sum(a*b for a, b in zip(c, reduced)) == modulus, 'rounded vector stays in fiber')
    check(sum(a*b for a, b in zip(c, nums)) == d//q*modulus, 'nonzero modular numerator')
    check(F(1, q) <= mu <= F(1, q)+F(sigma, 2)*height/modulus, 'two-sided size bound')
    return dict(c=c, q=q, X=height, M=modulus, mu=mu, Sigma=sigma,
                N=length, K=weight, D=d, rho=nums, n=reduced)


def fixed_modulus():
    count, exceptions = 0, []
    for length in range(3, 400):
        for weight in range(length//2+1, length):
            d = 2**length-3**weight
            if d <= 0:
                continue
            count += 1
            b = 2**(length-weight)*(3**weight-2**weight)//d+1
            modulus = 2**(length+(3**weight//2**weight-1).bit_length())
            sigma = 3*(length-weight)+10*(weight-1)
            if 3*sigma*b > 4*modulus:
                exceptions.append((length, weight, d, b, modulus, sigma))
    check(count == 10348, 'complete finite cell count')
    check(exceptions == [(5, 3, 5, 16, 128, 26), (8, 5, 13, 130, 2048, 49)],
          'exact exceptional cell set')
    check(2**4000 > 21600**10*400**143, 'effective tail base comparison')
    check(2**10*400**143 > 401**143, 'effective tail propagation comparison')
    small = []
    for length, weight, *_ in exceptions:
        tested = 0
        for w in words(length, weight):
            if period(w) != length:
                continue
            result = rounding(w)
            check(result['rho'] == direct_numerators(w), 'independent small-word numerator formula')
            check(result['q'] > 1 and result['mu'] < 1, 'exceptional word has strict certificate')
            tested += 1
        check(tested == {(5, 3): 10, (8, 5): 56}[(length, weight)], 'all indexed exceptional words')
        small.append(tested)
    for start in (75870, 76664, 76746, 77112, 77193, 77621, 80595):
        _, w = path(start, 46)
        result = rounding(w)
        check(sum(w) == 29 and period(w) == 46, 'retained long-word domain')
        check(result['rho'] == direct_numerators(w), 'independent long-word numerator formula')
        check(result['q'] == result['D'] and result['mu'] < 1, 'full-denominator certificate')
    for r in (7, 8):
        p, s = r, r+1
        blocks = 2*p*s
        beta = [int(j % 2 == 0 and j//2 % p == 0 or j % 2 == 1 and j//2 % s == 0)
                for j in range(blocks)]
        gaps = [gap for j in range(blocks) for gap in (1, 2, 2+beta[(j+1) % blocks]-beta[j])]
        w = tuple(bit for gap in gaps for bit in (1,)+(0,)*(gap-1))
        result = rounding(w)
        check(period(w) == len(w) == 10*r*(r+1) and sum(w) == 6*r*(r+1), 'decorated primitive fixture')
        closed = F(23, 2)*(F(1, 5)+F(27**(2*p-1), 32**(2*p)-27**(2*p))
                           +F(32*27**(2*s-2), 32**(2*s)-27**(2*s)))
        check(F(result['rho'][0], result['D']) == closed, 'independent decorated phase formula')
        b = 2**(len(w)-sum(w))*(3**sum(w)-2**sum(w))//result['D']+1
        check(result['q'] > 1 and result['mu'] < 1, 'decorated word-height certificate')
        check(sum(map(abs, result['c']))*(b-1) >= result['M'], 'global height still fails')
    controls = control_words()
    for multiplier, forcing, _, states, w in controls:
        for h in (0, len(w), len(w)+5, len(w)+20):
            result = rounding(w, 2**h, multiplier, forcing)
            check(result['q'] == 1 and result['mu'] >= 1, 'literal integral control not excluded')
            check(result['rho'] == [result['D']*v for v in states], 'literal control phase identity')
    retained_coefficients()
    return dict(cells=count, exceptions=exceptions, indexed_words=small,
                long_words=7, decorated_instances=2, controls=len(controls))


def retained_coefficients():
    source = WIKI/'theory/g0_cycles/L1118_fixed_modulus_auxiliary_completeness/evidence/assets/coefficients.json'
    data = json.loads(source.read_text())
    check(data['modulus'] == 2048 and len(data['fixtures']) == 2, 'coefficient fixture coverage')
    for item in data['fixtures']:
        w = tuple(map(int, item['word']))
        result = rounding(w)
        check(result['q'] == 13 and result['M'] == data['modulus'], 'required coefficient cell')
        for kind in ('signed', 'positive'):
            c = item[kind]
            check(len(c) == len(w), 'literal vector dimension')
            dot = sum(a*b for a, b in zip(c, result['rho']))
            check(dot != 0 and dot % result['M'] == 0, 'retained nonzero modular relation')
            check(sum(map(abs, c))*result['X'] < result['M'], 'retained strict height')
        positive = item['positive']
        check(min(positive) >= 0, 'nonnegative coefficients')
        check(sum(a*b for a, b in zip(positive, result['n'])) == item['positive_quotient']*result['M'],
              'positive dot product quotient')
        check(sum(positive)*result['X']/result['M'] == F(*item['positive_mu']), 'positive exact size')


def pair_minimum(w):
    nums = direct_numerators(w)
    d, best, pairs = 2**len(w)-3**sum(w), None, 0
    for i in range(len(w)):
        for j in range(i+1, len(w)):
            ell = 0
            while ell < len(w) and w[(i+ell) % len(w)] == w[(j+ell) % len(w)]:
                ell += 1
            check(ell < len(w), 'distinct primitive rotations')
            difference = abs(nums[i]-nums[j])
            check(difference % 2**ell == 0 and difference//2**ell % 2 == 1, 'maximal prefix valuation')
            row = (F(difference, abs(d)*2**ell), i, j, ell)
            best = row if best is None or row < best else best
            pairs += 1
    return best, pairs


def nonseparation():
    source = WIKI/'theory/g0_cycles/L1119_nonseparation_run_obstruction/evidence/assets/word.json'
    data = json.loads(source.read_text())
    w = tuple(map(int, data['word']))
    check(data['word'] == '111101111010111011010100100', 'literal obstruction word')
    check(len(w) == data['N'] == 27 and sum(w) == data['K'] == 17, 'obstruction cell')
    check(all(rotate(w, i) != w for i in range(1, len(w))), 'all rotations prove primitivity')
    check(sum(w[i] and not w[i-1] for i in range(len(w))) == data['runs'] == 8, 'eight cyclic odd runs')
    d, nums, q, _ = coordinates(w)
    check(d == data['D'] == 5077565 and q == data['q'] == 1015513, 'obstruction denominator')
    check(nums == direct_numerators(w), 'independent obstruction numerators')
    check(nums[0] == 206835955 and nums[5] == 533867315, 'attaining numerator pair')
    best, pairs = pair_minimum(w)
    check(pairs == data['pair_count'] == 351, 'complete pair coverage')
    check(best[0] == F(*data['minimum']) == F(1021973, 1015513) > 1, 'exact nonseparating minimum')
    check(list(best[1:]) == data['attaining_pair'] == [0, 5, 6], 'specified attaining pair')
    return dict(word=data['word'], pairs=pairs, runs=8, minimum=str(best[0]))


def control_words():
    result = []
    for multiplier, forcing, start, length in ((3, -1, 5, 3), (3, -1, 17, 11),
                                               (5, 1, 13, 7), (5, 1, 17, 7),
                                               (3, 1, -17, 11), (3, 1, 1, 2)):
        states, w = path(start, length, multiplier, forcing)
        check(states[-1] == start and len(set(states[:-1])) == length, 'literal control closure')
        result.append((multiplier, forcing, start, states[:-1], w))
    return result


def shadow(w, multiplier=3, forcing=1):
    d, nums, q, _ = coordinates(w, multiplier, forcing)
    h = 2**len(w)
    residues = [v*pow(d, -1, h) % h for v in nums]
    past = [v*pow(d, -1, multiplier) % multiplier for v in nums]
    e = [(a-b) % multiplier for a, b in zip(residues, past)]
    carry = []
    for i, bit in enumerate(w):
        difference = residues[(i+1) % len(w)]-(multiplier**bit*residues[i]+forcing*bit)//2
        check(difference % (h//2) == 0, 'shadow integral carry lift')
        carry.append(difference//(h//2))
    for i, bit in enumerate(w):
        check((2*e[(i+1) % len(w)]-multiplier**bit*e[i]-h*carry[i]) % multiplier == 0,
              'exact residue shadow recurrence')
        allowed = range(-(multiplier-1), 2) if bit else (0, 1)
        check(carry[i] in allowed, 'bounded carry alphabet')
    check(any(e) == any(carry), 'shadow and carry have the same zero set')
    bounded = all(v % d == 0 and 0 <= v//d < h for v in nums)
    check((not any(carry)) == bounded, 'zero set is bounded nonnegative integer closure')
    return q, e, carry


def auxiliary_repairs():
    retained_coefficients()
    small = []
    for length, weight, expected, expected_nonsep in ((8, 5, 7, 2), (13, 8, 99, 0), (16, 10, 497, 0)):
        count = detected = nonsep = 0
        for w in words(length, weight):
            if any(rotate(w, i) <= w for i in range(1, length)):
                continue
            q, e, _ = shadow(w)
            check(q > 1 and any(e), 'retained small-word shadow detects nonclosure')
            best, _ = pair_minimum(w)
            nonsep += best[0] >= 1
            count += 1
            detected += bool(any(e))
        check(count == detected == expected and nonsep == expected_nonsep, 'complete retained cell profile')
        small.append((length, weight, count, nonsep))
    controls = []
    for multiplier, forcing, start, states, w in control_words():
        q, e, _ = shadow(w, multiplier, forcing)
        check(q == 1, 'shadow control is integral')
        check(bool(any(e)) == (start in (5, 13, -17)), 'literal shadow height exceptions')
        controls.append((multiplier, forcing, start, max(states), bool(any(e))))
    cosets = []
    for start, counts, pairs, runs in (
            (187, [5, 10, 7, 5], [1, 4, 4, 6, 6, 1, 1, 4], [6, 3, 2, 1, 1, 4]),
            (347, [4, 9, 9, 5], [2, 2, 2, 7, 6, 3, 2, 3], [5, 5, 1, 1, 2, 2, 1])):
        states, w = path(start, 27, 3, 5)
        check(states[-1] == start and len(set(states[:-1])) == 27 and sum(w) == 17,
              'literal denominator-five cycle')
        d, nums, q, reduced = coordinates(w)
        check(q == 5 and reduced == states[:-1] and nums == [d//5*v for v in states[:-1]],
              'denominator-conditioned correspondence')
        residues = [v % 5 for v in reduced]
        check([residues.count(i) for i in range(1, 5)] == counts, 'coset occupation counts')
        joint = Counter((residues[i], residues[(i+1) % 27]) for i in range(27))
        check(sorted(joint) == [(1, 3), (1, 4), (2, 1), (2, 3), (3, 2), (3, 4), (4, 1), (4, 2)],
              'adjacent coset table keys')
        check([joint[key] for key in sorted(joint)] == pairs, 'dependent adjacent coset counts')
        actual_runs = []
        for i, bit in enumerate(w):
            if bit and not w[i-1]:
                size = 1
                while w[(i+size) % 27]:
                    size += 1
                actual_runs.append(size)
        check(actual_runs == runs, 'literal odd-run composition')
        check(all(residues[(i+1) % 27] == 3**w[i]*pow(2, -1, 5)*residues[i] % 5 for i in range(27)),
              'exact coset transport')
        check(F(5*comb(27, 17), 27*d) == F(312455, 1015513) < 1, 'heuristic is not a count bound')
        cosets.append(dict(start=start, counts=counts, pairs=pairs))
    return dict(small_cells=small, controls=controls, denominator_five=cosets)
