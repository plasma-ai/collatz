"""L2112 exact arithmetic and finite lattice controls; no cycle enumeration."""

from fractions import Fraction as F
import json
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
P, Q, S, R = 3**12, 2**17, 3**10, 2**16
K = 111031013
C = 288 * K


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ValueError(label)


def valuation(value, prime):
    value = F(value)
    need(value != 0, 'valuation of nonzero rational')
    count = 0
    numerator, denominator = abs(value.numerator), value.denominator
    while numerator % prime == 0:
        numerator //= prime
        count += 1
    while denominator % prime == 0:
        denominator //= prime
        count -= 1
    return count


def log_bounds(x):
    z = (F(x) - 1) / (F(x) + 1)
    partial = 2 * sum((z ** (2*j+1) / (2*j+1) for j in range(240)), F(0))
    tail = 2 * z**481 / (481 * (1-z*z))
    need(0 < z < 1 and tail > 0, 'positive logarithm series remainder')
    return partial, partial+tail


def composite(word):
    p, c, q = 1, 0, 1
    for letter in word:
        a, b, d = (P, 607537, Q) if letter == 'A' else (S, 70025, R)
        p, c, q = a*p, a*c+b*q, d*q
    return p, c, q


def finite_lift(runs):
    word = ''.join('A'+'B'*ell for ell in runs) * 2
    p, c, q = composite(word)
    start = ((q-c) * pow(p, -1, 2*q)) % (2*q)
    y = start + 2*q
    previous_run = None
    previous_v = None
    previous_preceding_run = None
    for letter in word:
        if letter == 'A':
            z = 6487*y-70025
            need(valuation(z, 2) == 5, 'ordinary pre-A binary valuation')
            if previous_run is not None:
                need(valuation(z, 3) == 2+10*previous_run,
                     'ordinary pre-A ternary valuation')
                need((z/288).denominator == 1, 'ordinary scaled W')
                value = z / (288*S**previous_run)
                need(value.denominator == 1 and valuation(value, 2) == valuation(value, 3) == 0,
                     'ordinary variable quotient is a unit at two and three')
                if previous_v is not None:
                    need(Q*R**previous_run*value == P*S**previous_preceding_run*previous_v+K,
                         'variable quotient transport on ordinary finite lift')
                previous_v, previous_preceding_run = value, previous_run
                if previous_run == 13:
                    need((z/(288*S**14)).denominator > 1,
                         'fixed minimum division does not propagate')
            numerator, denominator = P*y+607537, Q
            previous_run = 0
        else:
            numerator, denominator = S*y+70025, R
            previous_run += 1
        y = F(numerator, denominator)
        need(y > 0 and y.denominator == 1, 'positive integral finite lift')
    need(y != start+2*q, 'finite lift is not falsely reported as closed')


def compressed_control():
    data = json.loads((Path(__file__).parent / 'assets/large_minimum_control.json').read_text())
    k, ell = int(data['k']), int(data['ell'])
    need(k > 0 and ell > 0 and ell % 2 == 1, 'compressed primitive control domain')
    need(data['log_series_terms'] == 240, 'stated series coverage')
    l2, u2 = log_bounds(2)
    l3, u3 = log_bounds(3)
    ulo, uhi = 142*l3-225*u2, 142*u3-225*l2
    vlo, vhi = 241*l2-152*u3, 241*u2-152*l3
    need(0 < ulo < uhi and 0 < vlo < vhi, 'composite slope signs')
    pc, cc, qc = composite('A'+'B'*13)
    pe, ce, qe = composite('A'+'B'*14)
    need(F(pc, qc) == F(3**142, 2**225), 'expanding composite coefficients')
    need(F(pe, qe) == F(3**152, 2**241), 'contracting composite coefficients')
    a, b = F(cc, pc-qc), F(ce, qe-pe)
    target = F(288*3**140+70025, 6487)
    low, high = ell*vlo-k*uhi, ell*vhi-k*ulo
    need(0 < low < high < b/(2*target), 'compressed positive closure above integer minimum')
    need(ell*vlo > u2, 'contracting block power below one half')
    lower = b/(2*high)
    need((6487*lower-70025)/288 > 3**140, 'all pre-A W exceed largest run factor')
    need(k+ell >= 52993280844451350647418443999010, 'control exceeds count lower bound')

    # Scope check for the raw L2108 witness, whose own retained conclusion
    # cancels the terminal power of three but not the fixed factor 288.
    old_k = 268636701236249071400525872415961736365859793212664140643013
    old_ell = 202731953145716422861108593392723448043497915311229344194415
    old_low = old_ell*vlo-old_k*uhi
    old_high = old_ell*vhi-old_k*ulo
    need(0 < old_low < old_high < 1, 'raw witness slope interval')
    old_upper = 2*(a+b)/old_low
    need(old_upper < target, 'raw witness does not defeat full cancellation')
    need((6487*old_upper-70025)*25 < 288*3**140,
         'raw witness fully cancelled ratio below one twenty-fifth')


def quotient_lift_control():
    data = json.loads((Path(__file__).parent / 'assets/small_quotient_lift.json').read_text())
    value, length = data['V_middle'], int(data['L'])
    need(value == 211 and length >= 14, 'small quotient control domain')
    need((288*pow(S, length, 6487)*value+70025) % 6487 == 0,
         'middle Y is ordinary')
    need((P*P*pow(S, length, Q*Q)*value+(P+Q)*K) % (Q*Q) == 0,
         'two future A boundaries are ordinary')
    need((Q*pow(R, length, P)*value-K) % P == 0,
         'previous A boundary is ordinary')
    need((Q*pow(R, length, 3*P)*value-K) % (3*P) != 0,
         'previous variable quotient has ternary valuation zero')
    # R == S mod 6487 transports the Y congruence throughout the B run;
    # the centered A identity transports it across A.  No giant integer
    # or exponent word is materialized.
    need(R % 6487 == S % 6487, 'ordinary Y congruence through B run')
    need((Q*R**14-P)*value > K, 'previous quotient exceeds the middle')
    need(P*S**14 > Q, 'following quotient exceeds the middle')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    need(C == 6487*607537+70025*(P-Q), 'centered A forcing')
    need(valuation(C, 2) == 5 and valuation(C, 3) == 2, 'forcing valuations')
    need(3**142 > 2**225 and 3**152 < 2**241, '13 and 14 run slopes')
    need(F(12974, 124585) > F(1, 10), 'elementary beta lower bound')

    l2, u2 = log_bounds(2)
    l3, u3 = log_bounds(3)
    al, au = 12*l3-17*u2, 12*u3-17*l2
    bl, bu = 16*l2-10*u3, 16*u2-10*l3
    need(0 < al < au and 0 < bl < bu, 'positive slope logarithm brackets')
    lo, hi = al/bu, au/bl
    a = 279381282087961759783229684351813
    b = 20802633308993831700033771569789
    c = 432323362437464325445995008654466
    d = 32190647535457518947384672429221
    need(b*c-a*d == 1, 'adjacent Farey fractions')
    need(F(a, b) < lo, 'Farey lower endpoint below theta')
    need(hi + F(10*K, 3**152) < F(c, d), 'Farey upper endpoint above interval')
    need(b+d == 52993280844451350647418443999010, 'stated denominator floor')

    for m in range(1, 13):
        n = (m*hi.numerator)//hi.denominator+1
        need(F(n-1, m) < lo < hi < F(n, m), 'least positive-conductor B count')
        power2, power3 = 2**(17*m+16*n), 3**(12*m+10*n)
        need(power2 > power3, 'first-test positive conductor')
        w_upper = F(K*m*power2, P*(power2-power3))
        need((288*w_upper+70025)/6487 < 2**71,
             'arbitrary-order first-test minimum upper bound')

    for runs in ((0, 1, 14), (12, 14, 16), (13, 14), (14, 15)):
        finite_lift(runs)

    # Rational cycles have the local 2/3-valuations as well; they lack the
    # ordinary integer needed to turn ternary divisibility into a size floor.
    runs = (12, 14, 16)
    word = ''.join('A'+'B'*ell for ell in runs)
    p, c, q = composite(word)
    y = F(c, q-p)
    start = y
    pre_a = []
    for ell in runs:
        pre_a.append((6487*y-70025)/288)
        y = (P*y+607537)/Q
        for _ in range(ell):
            y = (S*y+70025)/R
    need(y == start and start > 0, 'rational control closes positively')
    need(start.denominator > 1, 'rational control is not an ordinary source')
    for i, value in enumerate(pre_a):
        need(valuation(value, 2) == 0, 'rational W is a binary unit')
        need(valuation(value, 3) == 10*runs[i-1], 'rational W ternary valuation')
        current = value/S**runs[i-1]
        following = pre_a[(i+1) % len(runs)]/S**runs[i]
        need(Q*R**runs[i]*following == P*S**runs[i-1]*current+K,
             'variable quotient transport on rational closed control')
        need(current.denominator == start.denominator,
             'variable quotient retains ordinary denominator')
    need(min(pre_a) < 3**140, 'ordinary minimum inequality fails on rational control')
    compressed_control()
    quotient_lift_control()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
