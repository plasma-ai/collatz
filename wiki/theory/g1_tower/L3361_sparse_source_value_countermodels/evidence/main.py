"""Exact finite recursions for the one-value and two-value countermodels.

Full fixed domain: a=3,5; 24 single-deposit and 16 two-deposit blocks.
Only exact integers and Fraction; less than a second. Infinite claims use proof.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from tools import Checker, evidence_parser
CHECKER = Checker(quiet=True)

def check(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)


def sparse_rational_source(Y=4, a=3, blocks=24):
    """Positive sparse f with f(2/a)=-Y in Z_2 and bounded real sum.

    No word-source claim: the first nonzero coefficient already violates
    the consecutive binary-block condition in the a=3,Y=4 example.
    """
    f = [0] * ((blocks + 1)**2)
    carry = Y
    trace = []
    for j in range(blocks):
        m, nxt = j*j, (j+1)*(j+1)
        gap = nxt-m
        value = (-carry) % 2**gap
        f[m] = value
        check((carry+value) % 2**gap == 0, "sparse block cancels exact dyadic digits")
        carry = a**gap * (carry+value) // 2**gap
        partial = sum(F(f[i]*2**i, a**i) for i in range(m+1))
        scaled = (Y+partial) * F(a**nxt, 2**nxt)
        check(scaled.denominator == 1 and scaled == carry, "full prefix carry equality")
        check(0 <= value < 2**gap, "subexponential coefficient height")
        trace.append(dict(m=m, next=nxt, coefficient=str(value), carry=str(carry),
                          real_partial=str(partial)))
    if Y == 4 and a == 3:
        check(f[0] == 0 and f[1] == 2 and f[4] == 5 and f[9] == 13,
              "initial analytic countermodel data")
        check(1 + sum(f[:2]) == 3, "exact word-prefix power-of-two obstruction")
    return dict(Y=Y, a=a, f=list(map(str,f)), trace=trace,
                real_partial=str(sum(F(f[i]*2**i,a**i) for i in range(len(f)))))


def two_point_source(Y=4, a=3, blocks=16):
    """A second repair test: also f(1)=-1 in Z_2.

    Each two-coefficient block ends at a power-of-two prefix sum. Full
    word-source conditions between its two deposits are NOT asserted.
    """
    f = [0] * ((blocks + 2)**2)
    total = 0
    partial = F(0)
    trace = []
    for j in range(1, blocks + 1):
        m, nxt = j*j, (j+1)*(j+1)
        gap = nxt-m
        # The first block begins at m=1, so Y must be even. Previous
        # blocks paid the current precision exactly.
        C = (Y+partial)*F(a**m,2**m)
        check(C.denominator == 1, "two-point starting carry integral")
        check(int(C) % 2**(j-1) == 0, "inherited reserve for coefficient valuations")
        precision = gap+j
        J = 3*j+2
        T = 2**J-1-total
        check(T >= 2**precision-1, "both split coefficients can be nonnegative")
        check(T % 2**(j-1) == 0, "prefix sum retains the coefficient reserve")
        # Pay the next block's growing coefficient valuation as well as its gap.
        yy = (a*(int(C)+T)*pow(a-2,-1,2**precision)) % 2**precision
        xx = T-yy
        f[m], f[m+1] = xx, yy
        partial += F(xx*2**m,a**m)+F(yy*2**(m+1),a**(m+1))
        total += T
        scaled = (Y+partial)*F(a**nxt,2**nxt)
        check(scaled.denominator == 1, "two-point bank congruence")
        check(int(scaled) % 2**j == 0, "next carry includes a growing precision reserve")
        check(xx % 2**(j-1) == yy % 2**(j-1) == 0,
              "individual coefficients tend to zero at the unit argument")
        check(total == 2**J-1, "two-point unit argument congruence")
        check(xx >= 0 and yy >= 0, "positive two-point coefficients")
        trace.append(dict(m=m,J=J,x=str(xx),y=str(yy),total=str(total),
                          bank_precision=nxt+j,coefficient_valuation_lower=j-1,
                          carry=str(scaled)))
    first_bad = None
    total = 0
    for i, value in enumerate(f):
        total += value
        if (total+1) & total:
            first_bad = dict(index=i,prefix_sum_plus_one=str(total+1))
            break
    check(first_bad is not None, "full word condition must not be smuggled into the countermodel")
    return dict(Y=Y,a=a,f=list(map(str,f)),trace=trace,first_bad_word_prefix=first_bad,
                real_partial=str(partial))



def main():
    evidence_parser(__doc__,quick=False).parse_args()
    sparse=[sparse_rational_source(a=a) for a in (3,5)]
    simultaneous=[two_point_source(a=a) for a in (3,5)]
    check(simultaneous[0]['first_bad_word_prefix']==dict(index=1,prefix_sum_plus_one='17'),
          'two-value repair fails at exactly the declared first prefix')
    output=Path(__file__).parent/'output'
    output.mkdir(exist_ok=True)
    (output/'countermodels.json').write_text(json.dumps(dict(sparse=sparse,two_point=simultaneous),indent=2)+'\n')
    return CHECKER.finish()

if __name__=='__main__':
    raise SystemExit(main())
