"""Complete native paired-source Pade tests, all original arithmetic paid."""
import json
import sys
from fractions import Fraction as F
from math import gcd, lcm, log2
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpz

HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(exist_ok=True)
ROOT = next(path for path in HERE.parents if (path/'pyproject.toml').is_file()
            and (path/'wiki').is_dir())
SOURCE_UTIL = ROOT/'wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/util'
sys.path.insert(0, str(SOURCE_UTIL))
import paired_forcing as p

sys.set_int_max_str_digits(0)
CHECKS = 0


def check(test, message):
    global CHECKS
    CHECKS += 1
    if not test:
        raise ArithmeticError(message)


def frac(x):
    return F(int(x.p), int(x.q))


def fmp(x):
    return fmpq(x.numerator, x.denominator)


def valuation(x, prime):
    if not x:
        return None
    if isinstance(x, F):
        return valuation(x.numerator, prime) - valuation(x.denominator, prime)
    x = abs(int(x))
    v = 0
    while x % prime == 0:
        x //= prime
        v += 1
    return v


def norm_bits(x):
    return log2(abs(x.numerator)) - log2(x.denominator)


def pade(cs, n):
    """Q(0)=1, deg Q<=n, deg R<n, QF-R=O(z^(2n))."""
    mat = fmpq_mat([[fmp(cs[n+i-j]) for j in range(1, n+1)]
                   for i in range(n)])
    rhs = fmpq_mat([[-fmp(cs[n+i])] for i in range(n)])
    sol = mat.solve(rhs)
    q = [F(1)] + [frac(sol[i, 0]) for i in range(n)]
    conv = [sum(q[j]*cs[k-j] for j in range(min(k, n)+1))
            for k in range(len(cs))]
    check(all(not conv[k] for k in range(n, 2*n)), 'complete contact')
    check(bool(q[-1]), 'normal denominator degree')
    return q, conv[:n], conv


def original(q, r, a, u):
    w = p.q4**a
    qv, rv = p.val(q, w), p.val(r, w)
    raw = [qv*u[0]+rv, qv*u[1]]
    den = lcm(*(x.denominator for x in raw))
    nums = [int(x*den) for x in raw]
    content = gcd(*nums)
    poly = [x//content for x in nums]
    if poly[-1] < 0:
        poly = [-x for x in poly]
    h = sum(map(abs, poly))
    precision = max(h.bit_length()+128, 256)
    source, terms = p.fast_source('thue', precision)
    value = (poly[0]+poly[1]*source) % (1 << precision)
    check(bool(value), 'exact nonzero source value decided')
    v = valuation(value, 2)
    return dict(polynomial=list(map(str, poly)), V=v,
                norm_bits=h.bit_length(), gain=v-log2(h),
                negative_root=poly[0]*poly[1]>0,
                source_precision=precision, source_terms=terms,
                clearing_v2=valuation(den, 2), clearing_v3=valuation(den, 3),
                content_v2=valuation(content, 2), content_v3=valuation(content, 3),
                remaining_content_bits=(content // (2**valuation(content, 2))
                                        // (3**valuation(content, 3))).bit_length())


def trial(a, n):
    u, aa, bb, gg = p.setup(a+2*n+5)
    cs = [p.q4**p.h.choose2(j)*gg[a+j] for j in range(2*n+3)]
    q, r, conv = pade(cs, n)
    qq, rr, _ = pade(cs, n+1)
    cross = p.add(p.mul(q, rr), [-x for x in p.mul(qq, r)])
    check(all(not x for x in cross[:2*n]), 'cross has complete contact')
    check(len(cross)==2*n+1 and bool(cross[-1]), 'monomial nonzero cross')
    w = p.q4**a
    check(p.val(cross, w)!=0, 'actual-clock cross nonzero')
    pair = [original(q, r, a, u[a]), original(qq, rr, a, u[a])]
    check(int(pair[0]['polynomial'][0])*int(pair[1]['polynomial'][1]) !=
          int(pair[1]['polynomial'][0])*int(pair[0]['polynomial'][1]),
          'complete original pair independent')
    # A fully paid original norm, not the size of rational Q/R alone.
    result = dict(start=a, n=n, pair=pair,
                  cross_v2=valuation(cross[-1], 2),
                  cross_v3=valuation(cross[-1], 3),
                  error_lead_v2=valuation(conv[2*n], 2))
    print(json.dumps({**{k:v for k,v in result.items() if k!='pair'},
                      'pair':[{k:v for k,v in r.items() if k!='polynomial'}
                              for r in pair]}), flush=True)
    return result


def main():
    rows=[]
    for a,n in [(a,n) for a in (0,1,2,4,8) for n in (1,2,4,8)]:
        rows.append(trial(a,n))
        (HERE/'native_contact.json').write_text(json.dumps(
            dict(checks=CHECKS, rows=rows),indent=2)+'\n')
    print('PASS',CHECKS,flush=True)


if __name__=='__main__':
    main()
