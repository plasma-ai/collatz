"""Complete first-integer cycle heads on dyadic shadows, no depth cutoff."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json
import sys
F = {'o': lambda v: 3 * v / 2, 'u': lambda v: (3 * v - 1) / 4, 'p': lambda v: (v - 1) / 4}
C = {'o': -1, 'u': 1, 'p': 4, 'V': -1, 'U': 1, 'P': 4}
AB = {'o': (1, 1), 'u': (1, 2), 'p': (0, 2), 'V': (1, 1), 'U': (1, 2), 'P': (0, 2)}

def normalize(a, d):
    while d > 0 and a % 2 == 0:
        a //= 2
        d -= 1
    return (a, d)

def branches(a, d):
    den = 1 << d
    if a % 3 == 0:
        yield ('V', normalize(2 * a // 3, d))
    if (4 * a + den) % 3 == 0:
        yield ('U', normalize((4 * a + den) // 3, d))
    yield ('P', normalize(4 * a + den, d))

@lru_cache(maxsize=400000)
def head(a, d, cap):
    """Return one head reaching v=2 with charge <= cap, or None completely.

    At the first integer only v=2 and v=3 can reach 2; the final V at
    v=3 has charge -1. Noninteger steps strictly lower d. The lower
    charge bound is -d-1 and all successful paths remain positive.
    """
    if d == 0:
        if a == 2 and cap >= 0:
            return ''
        if a == 3 and cap >= -1:
            return 'V'
        return None
    if cap < -d - 1:
        return None
    if a * 2 ** d > 3 * 3 ** d * (1 << d):
        return None
    for l, (aa, dd) in branches(a, d):
        if not dd < d:
            raise AssertionError('Exact mathematical check failed')
        w = head(aa, dd, cap - C[l])
        if w is not None:
            return l + w
    return None

def state(word):
    v = Q(2)
    for l in word:
        v = F[l](v)
    return v

def paying_head(word):
    v = state(word)
    return head(v.numerator, v.denominator.bit_length() - 1, sum((C[l] for l in word)) - 1)

def replay(v, word):
    for l in word:
        found = dict(branches(v.numerator, v.denominator.bit_length() - 1))
        if not l in found:
            raise AssertionError((v, l))
        a, d = found[l]
        v = Q(a, 1 << d)
    return v

@lru_cache(maxsize=400000)
def zero_head(a, d):
    if d == 0:
        return '' if a == 0 else None
    if d == 1 or -4 * a < 1 << d or -a > 3 ** (d - 2):
        return None
    for l, (aa, dd) in branches(a, d):
        if not dd < d:
            raise AssertionError('Exact mathematical check failed')
        w = zero_head(aa, dd)
        if w is not None:
            return l + w
    return None

@lru_cache(maxsize=400000)
def zero_spectrum(a, d):
    if d == 0:
        return ((0, ''),) if a == 0 else ()
    if d == 1 or -4 * a < 1 << d or -a > 3 ** (d - 2):
        return ()
    found = {}
    for l, (aa, dd) in branches(a, d):
        for j, w in zero_spectrum(aa, dd):
            found.setdefault(j + (l != 'P'), l + w)
    return tuple(sorted(found.items()))

def test_blocks(prefix, depth):
    counts = []
    for d in range(depth + 1):
        covered = []
        for blocks in product(('o', 'ou'), repeat=d):
            word = prefix + ''.join(blocks)
            w = paying_head(word)
            v = state(word)
            h0 = zero_head(v.numerator, v.denominator.bit_length() - 1)
            if h0 is not None:
                if not replay(v, h0) == 0:
                    raise AssertionError('Exact mathematical check failed')
                covered.append({'forward': word, 'zero_head': h0})
            if w is not None:
                if not replay(state(word), w) == 2:
                    raise AssertionError('Exact mathematical check failed')
                covered.append({'forward': word, 'head': w})
        row = {'depth': d, 'tested': 2 ** d, 'covered': len(covered), 'witnesses': covered[:5], 'cache': str(head.cache_info())}
        counts.append(row)
        print(json.dumps(row), flush=True)
        if covered:
            break
    return counts

def finite_spectra(depth):
    """Generate every non-cycle formal image of v=2 at denom exponent <=depth.

    Each value stores its least charge. Every successful inverse head
    reverses to one of the four departures below, preceded by zero-charge
    cycle loops. This is independent of the inverse recursion.
    """
    rows = [{} for _ in range(depth + 1)]
    for v, c, w in [(Q(5, 4), 1, 'u'), (Q(1, 4), 4, 'p'), (Q(9, 2), -2, 'oo'), (Q(1, 2), 3, 'op')]:
        d = v.denominator.bit_length() - 1
        if d <= depth:
            rows[d][v] = (c, w)
    for d in range(1, depth + 1):
        for v, (c, w) in list(rows[d].items()):
            for l in F:
                dd = d + AB[l][1]
                if dd > depth:
                    continue
                vv = F[l](v)
                if not vv.denominator.bit_length() - 1 == dd:
                    raise AssertionError('Exact mathematical check failed')
                old = rows[dd].get(vv)
                if old is None or c + C[l] < old[0]:
                    rows[dd][vv] = (c + C[l], w + l)
    return rows

def dominance(depth):
    rows = finite_spectra(depth)
    checked = 0
    failures = []
    for d in range(1, depth + 1):
        for v, (c, w) in rows[d].items():
            if head(v.numerator, d, c) is None or head(v.numerator, d, c - 1) is not None:
                raise AssertionError(('two-way mismatch', v, c, w))
            checked += 1
            if v <= 2:
                continue
            for suffix in ['o', 'ou']:
                vv = v
                for l in suffix:
                    vv = F[l](vv)
                dd = vv.denominator.bit_length() - 1
                if dd > depth:
                    continue
                cc, ww = rows[dd][vv]
                expected = c + sum((C[l] for l in suffix))
                if cc < expected:
                    failures.append({'v': str(v), 'charge': c, 'word': w, 'suffix': suffix, 'actual_charge': cc, 'alternative': ww, 'head': head(vv.numerator, dd, expected - 1)})
    print(json.dumps({'checked': checked, 'failures': len(failures), 'examples': failures[:20], 'last': failures[-5:]}), flush=True)
if __name__ == '__main__':
    if sys.argv[1] == 'dominance':
        dominance(int(sys.argv[2]))
    else:
        test_blocks(sys.argv[1], int(sys.argv[2]))
