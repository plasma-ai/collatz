"""Exact closing-depth evidence for L10105--L10108 and the adjacent research.

From the repository root:
  uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/evidence/main.py

Uses Python integers and Fractions, tools.Checker, and the retained two-root
cylinder certificate. Full domains are in evidence/_index.md. Expected runtime
below three minutes. No output files, external data, or discovery solver.
The finite controls do not settle arbitrary closing. The symbolic proofs give
the infinite family and the reductions behind the certified length floor.
"""

from fractions import Fraction as F
from itertools import combinations
import json
from math import gcd, lcm
from pathlib import Path

from tools import Checker, evidence_parser


CHECKER = Checker(quiet=True)
ASSETS = Path(__file__).resolve().parent / 'assets'


def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise ValueError(message)


def v2(value):
    require(value != 0, 'nonzero valuation input')
    return (abs(value) & -abs(value)).bit_length() - 1


def mechanical(m, n):
    return [13 + (j + 1) * n // m - j * n // m for j in range(m)]


def closing(word):
    numerator = bits = 0
    for t in word:
        numerator = 3**t * numerator + (1 << (t + 5 + bits))
        bits += t + 8
    return numerator, (1 << bits) - 3**sum(word)


def period(word):
    prefix = [0] * len(word)
    for i in range(1, len(word)):
        j = prefix[i - 1]
        while j and word[i] != word[j]:
            j = prefix[j - 1]
        if word[i] == word[j]:
            j += 1
        prefix[i] = j
    candidate = len(word) - prefix[-1]
    return candidate if len(word) % candidate == 0 else len(word)


def small_rotation_tests():
    count = 0
    for m in range(2, 81):
        for n in range(1, m):
            if gcd(m, n) != 1:
                continue
            word = mechanical(m, n)
            numerator, denominator = closing(word)
            require(gcd(numerator, denominator) == 1, 'mechanical closing coprimality')
            r = pow(n, -1, m)
            other = word[r:] + word[:r]
            changed = [j for j in range(m) if word[j] != other[j]]
            require(len(changed) == 2, 'exactly two exchanged positions')
            require(changed[1] - changed[0] in (1, m - 1), 'cyclically adjacent exchange')
            start = changed[0] if changed[1] - changed[0] == 1 else changed[1]
            a, b = word[start:] + word[:start], other[start:] + other[:start]
            require(a[2:] == b[2:] and a[:2] == b[:2][::-1], 'common suffix')
            na, da = closing(a)
            nb, db = closing(b)
            require(da == db and abs(na - nb) == 2**18 * 3 ** (13 + sum(a[2:])),
                    'exact full-rotation defect')
            count += 1
    require(count == 1965, 'complete coprime pair domain through m=80')
    perturbed = mechanical(11, 5)
    perturbed[3], perturbed[4] = perturbed[4], perturbed[3]
    n, d = closing(perturbed)
    require(perturbed == [13, 13, 14, 14, 13, 13, 14, 13, 14, 13, 14]
            and d > 0 and gcd(n, d) == 7, 'exact L10107 one-swap refutation')
    print('Mechanical words: 1965 exact rotation tests.', flush=True)


def replay_control(word, expected_gcd, expected_bits, expected_phases,
                   minimum_interval, depth_test=False):
    numerator, raw_denominator = closing(word)
    require(raw_denominator > 0, 'positive rational closing')
    common = gcd(numerator, raw_denominator)
    if expected_gcd is not None:
        require(common == expected_gcd, 'exact raw gcd')
    denominator = raw_denominator // common
    numerator //= common
    require(denominator.bit_length() == expected_bits and denominator > 1,
            'exact reduced-denominator size and nonintegrality')
    require(gcd(denominator, 6 * numerator - denominator) == 1,
            'common physical denominator starts reduced')
    value = numerator
    failures = {1: 0, 2: 0, 3: 0}
    floor_pair = None
    for j, t in enumerate(word):
        require(v2(value) == t + 5, 'exact return valuation')
        require((3**t * (value >> (t + 5)) + denominator) % 8 == 0,
                'exact return mod-eight condition')
        floor = (1 << (t + 5)) * (5 if t % 2 else 7)
        if floor_pair is None or value * floor_pair[1] < floor_pair[0] * floor:
            floor_pair = value, floor
        if depth_test:
            for depth in failures:
                bits = sum(word[(j + h) % len(word)] + 8 for h in range(depth))
                modulus = 1 << bits
                residue = value * pow(denominator, -1, modulus) % modulus
                failures[depth] += residue * denominator > value
                if depth == 2:
                    require(residue * denominator > 450000 * value,
                            'all depth-two residue/value ratios exceed 450000')
        following = 3**t * value + (denominator << (t + 5))
        require(following % (1 << (t + 8)) == 0, 'exact return numerator row')
        value = following >> (t + 8)
    require(value == numerator, 'full return closing row')
    require(4 * floor_pair[0] > 7 * denominator * floor_pair[1],
            'all depth-one floor ratios exceed seven quarters')
    if depth_test:
        require(failures == {1: 0, 2: len(word), 3: len(word)},
                'complete depth-one/two/three phase comparison')

    high_prefix = [1, 1, 1, 1, 1, 3, 3, 1, 3, 3]
    exponents = []
    for tour in range(2 if len(word) % 2 else 1):
        for j, t in enumerate(word):
            exponents.extend([1] * t if (j + tour * len(word)) % 2 == 0
                             else high_prefix + [7] + [1] * (t - 12) + [3])
    require(period(word) == len(word), 'primitive return word')
    require(period(exponents) == len(exponents) == expected_phases,
            'primitive literal exponent word and phase count')
    require(sum(exponents) == (2 if len(word) % 2 else 1) * (sum(word) + 8*len(word)),
            'exact physical exponent sum')
    value = start = 6 * numerator - denominator
    shifted_gcd = 0
    minimum = value
    for e in exponents:
        require(value > denominator and value % 2 == 1, 'positive odd literal phase above one')
        shifted_gcd = gcd(shifted_gcd, value + denominator)
        following = 3 * value + denominator
        require(v2(following) == e and e % 2 == 1, 'exact literal allowed exponent')
        value = following >> e
        minimum = min(minimum, value)
    require(value == start and shifted_gcd == 6, 'literal closing row and shifted gcd six')
    low, high = minimum_interval
    require(low * denominator < minimum < high * denominator, 'certified physical minimum interval')
    print(f'Literal control: {expected_phases} phases, {expected_bits}-bit denominator, G=6.',
          flush=True)
    return common, raw_denominator


def near_balance_controls():
    a = mechanical(4563, 3085)
    r = pow(3085, -1, 4563)
    b = a[r:] + a[:r]
    replay_control(a, 1, 98895, 124808, (38659306, 38659307), depth_test=True)
    common, raw_d = replay_control(a + a + b + b, None, 296709, 249616,
                                  (38657588, 38657589))
    p, q = 3**sum(a), 1 << (sum(a) + 8 * len(a))
    na, unused = closing(a)
    nb, unused = closing(b)
    nw, dw = closing(a + a + b + b)
    require(nw == (p + q) * (p * p * na + q * q * nb) and dw == raw_d == q**4 - p**4,
            'whole four-block geometric identity')
    require(common % (p + q) == 0 and common.bit_length() == 98912,
            'retained large common geometric factor')
    perturbed = a[:]
    for j in (0, 6):
        require(perturbed[j:j + 2] == [13, 14], 'retained disjoint swap positions')
        perturbed[j:j + 2] = [14, 13]
    require(gcd(sum(perturbed), len(perturbed)) == 1, 'coprime total obstructs nonconstant equal blocking')
    replay_control(perturbed, 25, 98890, 124808, (38653210, 38653211))


def two_sided_floor():
    def residue(t, past=11):
        modulus = 3**past
        a, b = pow(2, -t - 8, modulus), -pow(3, -t, 8) % 8
        return a + modulus * ((b - a) * pow(modulus, -1, 8) % 8)

    rows = [(t, residue(t), 3**t * residue(t), (1 << (t + 5)) * residue(t))
            for t in range(11, 81)]
    require(min(rows, key=lambda row: row[2]) == (12, 128743, 68419308663, 16874602496),
            'complete finite weighted X minimum')
    require(min(rows, key=lambda row: row[3]) == (12, 128743, 68419308663, 16874602496),
            'complete finite weighted U minimum')
    for t, f, unused_x, unused_u in rows:
        require(0 < f < 8 * 3**11 and (2**(t + 8) * f - 1) % 3**11 == 0
                and (3**t * f + 1) % 8 == 0, 'CRT representative and exact residues')
    floor = 68419308663
    require(5 * 3**81 > floor and 5 * 2**86 > 16874602496, 'unbounded weighted tail cutoff')
    require(min(residue(t, p) for p in range(11, 21) for t in range(11, 21)) == 128743,
            'complete bounded-alphabet two-sided first test')

    def logs(x):
        z = F(x - 1, x + 1)
        low = 2 * sum((z**(2*j + 1) / (2*j + 1) for j in range(80)), F(0))
        return low, low + 2 * z**161 / (161 * (1 - z*z))

    l2, h2 = logs(2)
    l3, h3 = logs(3)
    alo, ahi = 8*l2/(h3-l2), 8*h2/(l3-h2)
    common = lcm(l2.denominator, h2.denominator, l3.denominator, h3.denominator)
    a, b, c, d = [int(x * common) for x in (l2, h2, l3, h3)]
    for m in range(1, 111458):
        low_t = alo.numerator * m // alo.denominator
        high_t = ahi.numerator * m // ahi.denominator
        require(low_t == high_t and low_t >= 11*m, 'certified least-positive-gap total')
        t = low_t
        gap_low, gap_high = (t+8*m)*a-t*d, (t+8*m)*b-t*c
        require(gap_low > 0, 'positive exact lower logarithm gap')
        if m < 111457:
            require(gap_low * floor >= m * common, 'every smaller return count is excluded')
        else:
            require(t == 1524296 and t+8*m == 2415952 and gap_high*floor < m*common,
                    'first scalar passing aggregate pair')
    print('Two-sided floor: complete 111457-length logarithm certificate.', flush=True)


def physical_affine(a, c, word):
    for e in word:
        require(e % 3 == 1 and a % 2**e == 0 and (3*c+5) % 2**e == 0,
                'allowed exact affine physical row')
        a, c = 3*a//2**e, (3*c+5)//2**e
        require(a % 2 == 0 and c % 2 == 1, 'exact valuation over entire cylinder')
    return a, c


def signature(states):
    (a, c), (aa, cc) = sorted(states)
    ratio = F(aa, a)
    level = 0
    while ratio > 1 and ratio % 8 == 0:
        ratio /= 8
        level += 1
    require(ratio == 1, 'paired slopes have an exact power-of-eight ratio')
    offset = F(8**level * (c+5) - (cc+5), 14)
    require(offset.denominator == 1, 'integer pair offset')
    return (level, int(offset)), (F(a, 14), F(c+5, 14))


def first_repeat_covers():
    records = json.loads((ASSETS/'consumer_first_repeats.json').read_text())
    require([r['a'] for r in records] == [66280, 67210], 'two retained zero-shadow roots')
    for rec, expected in zip(records, [(297, 26), (78, 8)]):
        require((rec['delta'], rec['d'], rec['l']) == (3, 5, 6), 'exact cell and level')
        require(not rec['capped'] and not any(rec[k] for k in ('survivors', 'unresolved', 'transitions', 'mergers')),
                'complete uncapped first-repeat partition')
        leaves = rec['leaves']
        require((len(leaves), len(rec['returns'])) == expected, 'exact cover domain')
        require(rec['nodes'] == 2*len(leaves)-1, 'complete binary partition node count')
        require(sum((F(1, 2**x['bits']) for x in leaves), F(0)) == 1, 'exact full cylinder mass')
        for x, y in combinations(leaves, 2):
            require((x['residue']-y['residue']) % 2**min(x['bits'], y['bits']) != 0,
                    'disjoint leaf cylinders')
        returns = {(x['residue'], x['bits']): x for x in rec['returns']}
        require(len(returns) == len(rec['returns']), 'unique return records')
        signature_counts = {}
        for ret in rec['returns']:
            key = tuple(ret['signature'])
            signature_counts[key] = signature_counts.get(key, 0) + 1
        expected_signatures = (
            {(4, 1575): 6, (3, 295): 3, (1, 0): 11, (3, 215): 2, (2, 40): 2, (2, 60): 2}
            if rec['a'] == 66280 else {(4, 1575): 3, (1, 0): 2, (3, 295): 3}
        )
        require(signature_counts == expected_signatures, 'exact held-state absorption and residual cylinders')
        used = set()
        for leaf in leaves:
            r, bits = leaf['residue'], leaf['bits']
            require(0 <= r < 2**bits, 'canonical cylinder representative')
            starts = [(14 * 2**bits, 14*r-5),
                      (14 * 8**6 * 2**bits, 14*(8**6*r-rec['a'])-5)]
            if leaf['kind'] == 'reject':
                a, c = physical_affine(*starts[leaf['path']], leaf['word'])
                e = v2(3*c+5)
                require(e == leaf['valuation'] and e < v2(a) and e % 3 != 1,
                        'forced forbidden exponent on rejected cylinder')
                continue
            require(leaf['kind'] == 'return' and (r, bits) in returns, 'complete leaf classification')
            ret = returns[r, bits]
            used.add((r, bits))
            require(all(len(w) == ret['step'] for w in ret['word']), 'synchronous return prefix')
            states = starts
            history = {}
            for i in range(ret['step'] + 1):
                sig, affine = signature(states)
                if i < ret['step']:
                    require(sig not in history and sig != (0, 0), 'no earlier repeat or merger')
                    history[sig] = i, affine
                    states = [physical_affine(*st, [w[i]]) for st, w in zip(states, ret['word'])]
                else:
                    require(sig == tuple(ret['signature']) and sig in history, 'actual first repeated signature')
                    oldstep, (old_a, old_c) = history[sig]
                    require(oldstep == ret['oldstep'], 'exact previous occurrence')
                    slope = affine[0] / old_a
                    const = affine[1] - slope * old_c
                    require((slope, const) == (F(ret['slope']), F(ret['const'])), 'full common-input return map')
                    require(slope != 1 and F(ret['fixed']) == const/(1-slope), 'exact rational fixed coordinate')
                    if sig == (1, 0):
                        require((slope, const) == (F(3, 2), 0), 'sole expanding repeat form')
                    else:
                        require(0 < slope < 1, 'all other observed repeats contract')
            require(len(used) <= len(returns), 'return coverage accounting')
        require(used == set(returns), 'every retained return is replayed')
    print('Consumer covers: 375 disjoint leaves and 34 complete first repeats.', flush=True)


def shadow_tests():
    def shadow(offset):
        value = -offset
        seen, word = set(), []
        for unused in range(10000):
            if value == 0:
                return 'zero', word
            if value in seen:
                return 'cycle', word
            seen.add(value)
            s = v2(21*value-5)
            if s % 3:
                return 'reject', word + [s+1]
            following = 3*value + 5*((1 << s)-1)//7
            require(following % (1 << (s+1)) == 0, 'ordinary signed-shadow row')
            value = following >> (s+1)
            word.append(s+1)
        raise ValueError('shadow cutoff exhausted; no conclusion certified')

    roots, counts = [], {}
    for a in range(5, 200001, 5):
        result, word = shadow(a)
        counts[result] = counts.get(result, 0) + 1
        if result != 'zero':
            continue
        level = 1
        while 5*(8**level-1) < 21*a:
            if 14*a < 5*(8**level-1):
                roots.append((level, a, word))
            level += 1
    require(counts == {'reject': 39959, 'zero': 41}, 'complete declared signed-shadow scan')
    require([(l, a) for l, a, w in roots] == [(4, 1050), (5, 8380), (5, 8855),
                                           (6, 66280), (6, 67210), (6, 67215)],
            'exact strict crossing roots in the finite scan')
    require(67215 == 64*1050+15, 'last root is the retained sibling lift')
    for level in range(1, 257):
        for k in range(1, 17):
            offset = 5 * 8**level * ((8**k-1)//7) // 2
            require(shadow(offset)[0] == 'reject', 'post-zero family has a forbidden shadow row')
    print('Shadow templates: all 40000 scan inputs and 4096 post-zero tests.', flush=True)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    small_rotation_tests()
    near_balance_controls()
    two_sided_floor()
    first_repeat_covers()
    shadow_tests()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
