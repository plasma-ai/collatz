"""Native rational control, heterogeneous returns and exact reset quotients."""
import random
from fractions import Fraction as F

from .core import affine, replay, rational_cycle

def v2(n):
    if not n:
        raise ValueError('valuation of zero')
    return (abs(n) & -abs(n)).bit_length() - 1


def native_rational_control():
    word = [2, 1] * 17 + [1] * 7
    values = rational_cycle(word)
    root = values[0]
    if not F(11) < root < F(251, 17):
        raise ValueError('rational root height changed')
    if min(values[:-1]) != root or values.count(root) != 2:
        raise ValueError('control is not a strict minimum-rooted zero return')
    y0 = 17 * root + 5
    if not 192 < y0 < 256 or 2**17 <= y0*y0:
        raise ValueError('rational control does not violate ERB')
    rows = 0
    for label, before, after in zip(word, values, values[1:]):
        x = 18 * before + 1
        for exponent in [1] * label + [2, 2]:
            numerator = 3*x+1
            if numerator.denominator % 2 == 0 or v2(numerator.numerator) != exponent:
                raise ValueError('literal rational native row failed')
            x = numerator / 2**exponent
            rows += 1
        if x != 18 * after + 1:
            raise ValueError('native row and block disagree')
        if label == 2:
            y = 17*before+5
            if v2(y.numerator) < 6 or y < 64:
                raise ValueError('a local run hypothesis failed')
    return {'word': ''.join(map(str, word)), 'minimum_z': str(root),
            'literal_rows_checked': rows, 'aggregate_ERB': 'false for this rational cycle',
            'local_divisibility_and_real_run_prices': 'all pass'}


def reset_audit(word, values):
    runs = []
    pos = 0
    while pos < len(word):
        if word[pos] != 2:
            pos += 1
            continue
        j = pos
        while j < len(word) and word[j] == 2:
            j += 1
        r = j-pos
        y = 17*values[pos]+5
        if y % 64**r:
            raise ValueError('run quotient is not an integer')
        q = y // 64**r
        yy = 81**r*q
        if yy != 17*values[j]+5:
            raise ValueError('pure run quotient formula failed')
        # Collapse the complete following descending word as (3^k*y+c)/2^a.
        k = a = c = 0
        h = j
        while h < len(word) and word[h] != 2:
            kk, aa, cc = ((2, 4, 35), (3, 5, 42))[word[h]]
            c = 3**kk*c + 2**a*cc
            k += kk
            a += aa
            h += 1
        end = 17*values[h]+5
        if 2**a*end != 3**(4*r+k)*q+c:
            raise ValueError('reset quotient equation failed')
        runs.append({'start_index': pos, 'run': r, 'quotient': q,
                     'descent_word': word[j:h], 'reset_k': k, 'reset_a': a,
                     'reset_c': c, 'next_y': end})
        pos = h
    return runs


def heterogeneous_returns():
    # Equal counts, unequal forcing. These are not repetitions of one map.
    macros = ([2, 1, 2, 1], [2, 2, 1, 1])
    if affine(macros[0])[:2] != affine(macros[1])[:2] or affine(macros[0])[2] == affine(macros[1])[2]:
        raise ValueError('heterogeneous macro control degenerated')
    rng = random.Random(19419)
    out = []
    for length in (2, 3, 7, 16, 31, 64, 127, 256):
        bits = [n.bit_count() % 2 for n in range(length)]
        for kind, sequence in (('thue_morse', bits), ('seeded', [rng.randrange(2) for _ in bits])):
            if length >= 3 and len(set(sequence)) != 2:
                sequence[-1] = 1-sequence[0]
            word = [i for bit in sequence for i in macros[bit]]
            k, a, tau = affine(word)
            while 3**k >= 2**a:
                word.append(0)
                k, a, tau = affine(word)
            P, Q = 2**a, 3**k
            root = (-tau*pow(Q, -1, P)) % P
            threshold = max(11, tau//(P-Q)+1)
            root += max(0, (threshold-root+P-1)//P)*P
            values = replay(root, word)
            if any(z <= root for z in values[1:-1]) or values[-1] >= root:
                raise ValueError('heterogeneous witness is not a first return')
            r = word.count(2)
            if 2**r > (17*root+5)**2:
                raise ValueError('heterogeneous ERB counterexample')
            runs = reset_audit(word, values)
            out.append({'kind': kind, 'macro_count': length, 'block_count': len(word),
                        'root_bits': root.bit_length(), 'expansions': r,
                        'runs': len(runs), 'root': str(root),
                        'word': ''.join(map(str, word))})
    return out


def repetition_price():
    results = []
    for copies in (1, 2, 3, 7, 17, 64):
        word = [2, 1]*copies
        k, a, tau = affine(word)
        root = (-tau*pow(3**k, -1, 2**a)) % 2**a
        if (139*root+199) % 2048**copies:
            raise ValueError('repeated macro exact divisibility failed')
        if 139*root+199 < 2048**copies:
            raise ValueError('repeated macro integer price failed')
        results.append({'copies': copies, 'root_bits': root.bit_length()})
    return results


def local_run_consumer():
    # a = log(81)/log(64) < 317/300, certified by integer powers.
    if 81**300 >= 64**317:
        raise ValueError('run height exponent enclosure failed')
    a = F(317, 300)
    S13 = sum(a**j for j in range(13))
    if 203*S13 >= 4096:
        raise ValueError('13-run exclusion constant failed')
    # In the certified CF range, log2 m < 16 + 2 log2 B.
    bound = []
    for t in range(1, 60):
        if 38*sum(a**j for j in range(t)) < 4096:
            bound.append(t)
    return {'unrestricted_max_excluded_runs': 13,
            'certified_CF_max_excluded_runs': max(bound)}
