"""Exact ordinary block-lattice, threshold and compressed context controls.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/full_u_weighted_selection/evidence/circuit_controls/main.py

Reads assets/certificates.json and recomputes every used constant, CRT
class, logarithm enclosure, Farey endpoint and compressed source count.
Uses gmpy2 exact integers/rationals and repository Checker/parser; under a
minute and 1 GiB, no writes. The owning mathematical proofs provide the
infinite implications. Author evidence, not independent verification.
"""
import json
from pathlib import Path

import gmpy2 as g

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)
evidence_parser(__doc__, quick=False).parse_args()
p, r, q = g.mpz(3)**27, g.mpz(2)**43, g.mpz(265188496472939)
P, R, Q = 3*p, 2*r, g.mpz(660012150190657)
G, kappa = g.mpz(2)**17*g.mpz(3)**31, g.mpz(26852353)
h, c = P-R, r-p
STATE = Q*pow(G, -1, h) % h
BM = [(p, kappa, r), (P, g.mpz(0), R)]
SM = [(p, q, r), (P, Q, R)]


def need(x, msg):
    if not CHECKER.check(msg, bool(x)):
        raise ValueError(msg)


def compose(word, maps=BM):
    a, b, d = g.mpz(1), g.mpz(0), g.mpz(1)
    for bit in word:
        aa, bb, dd = maps[bit]
        a, b, d = aa*a, aa*b+bb*d, dd*d
    return a, b, d


def phases(word):
    a, b, d = compose(word)
    v0 = g.mpq(b, d-a)
    ans = [v0]
    for bit in word:
        aa, bb, dd = BM[bit]
        ans.append((aa*ans[-1]+bb)/dd)
    need(ans[-1] == v0, 'V closure')
    return ans[:-1]


def crt(a, m, b, n):
    need(g.gcd(m, n) == 1, 'CRT coprime moduli')
    return (a + m*((b-a)*pow(m, -1, n) % n)) % (m*n), m*n


def log_interval(z, count=900):
    """ln((1+z)/(1-z)), exact positive series with geometric tail."""
    z = g.mpq(z)
    part, term = g.mpq(0), z
    for j in range(count):
        part += 2*term/(2*j+1)
        term *= z*z
    return part, part+2*term/((2*count+1)*(1-z*z))


def cf_interval(lo, hi, maxden):
    prevp, pp, prevq, qq = g.mpz(0), g.mpz(1), g.mpz(1), g.mpz(0)
    out = []
    while qq <= maxden:
        digit = g.floor(lo)
        need(digit == g.floor(hi), 'certified continued fraction digit')
        pn, qn = digit*pp+prevp, digit*qq+prevq
        out.append((pn, qn, int(digit)))
        prevp, pp, prevq, qq = pp, pn, qq, qn
        lo, hi = 1/(hi-digit), 1/(lo-digit)
    return out


result = {}
need(c*Q+h*q == G*kappa, 'conjugacy identity')
need(g.gcd(h, G) == 1, 'state modulus prime to six')
need((p*STATE+kappa-r*STATE) % h == 0, 'A preserves physical state')
need((P-R)*STATE % h == 0, 'B preserves physical state')
result['state'] = dict(h=str(h), residue=str(STATE),
                       S_mod_2_17=str(-Q*pow(h, -1, 2**17) % 2**17))

# The restricted common factor (S+d)/2^k on the forced ordinary S class.
def decode_unit(num, length, clock):
    if num <= 0 or num % 2 == 0:
        return None
    word = []
    for j in range(length-1, 0, -1):
        residual = int(num-3**j)
        if residual <= 0:
            return None
        e = (residual & -residual).bit_length()-1
        if e < 1:
            return None
        word.append(e)
        num = residual >> e
    if num != 1 or sum(word) >= clock:
        return None
    return word+[clock-sum(word)]


simple_hits = []
lo_d, hi_d = -((q-1)//c), (Q-1)//h
need((lo_d, hi_d) == (-226, 124), 'complete positive affine shift interval')
for shift_bits in range(20):
    if (q+c*hi_d)//2**shift_bits < 3**27-2**27:
        break
    for d in range(int(lo_d), int(hi_d)+1):
        if (d-17-2**shift_bits) % 2**(shift_bits+1):
            continue
        na, nb = q+c*d, Q-h*d
        if na % 2**shift_bits or nb % 2**shift_bits:
            continue
        wa = decode_unit(na//2**shift_bits, 27, 43)
        wb = decode_unit(nb//2**shift_bits, 28, 44)
        if wa or wb:
            simple_hits.append((shift_bits, d, wa, wb))
need(shift_bits == 6, 'complete dyadic factor exponent bound')
need(len(simple_hits) == 1 and simple_hits[0][:2] == (1, -93)
     and simple_hits[0][2] is not None and simple_hits[0][3] is None,
     'restricted common factor family has no B word')

# Complete local ordinary S and full-U boundary realization.
past, future = [0, 0, 0], [1, 1, 0]
af, bf, df = compose(future)
ab, bb, db = compose(past)
rf, rb = -bf*pow(af, -1, df) % df, bb*pow(db, -1, ab) % ab
root, period = crt(rf, df, rb, ab)
root, period = crt(root, period, STATE, h)
locals_out = []
for j in range(3):
    v0 = root+(j+1)*period
    vals = [v0]
    for bit in future:
        aa, b, d = BM[bit]
        need((aa*vals[-1]+b) % d == 0, 'forward V integrality')
        vals.append((aa*vals[-1]+b)//d)
    v = v0
    back = []
    for bit in reversed(past):
        a, b, d = BM[bit]
        need((d*v-b) % a == 0, 'backward V integrality')
        v = (d*v-b)//a
        back.append(v)
    need(all(v > v0 for v in back+vals[1:]), 'strict local minimum')
    V = back[::-1]+vals
    S = [(G*v-Q)//h for v in V]
    need(all((G*v-Q) % h == 0 for v in V), 'complete physical slice')
    need(all(s > 15 and (s+15) % 2 == 0 and (s-15) % 32 == 0 for s in S),
         'positive integral physical pairs')
    need(all(((s+15)//2) % 2 and ((s-15)//32) % 2 for s in S),
         'odd physical pairs')
    for i, bit in enumerate(past+future):
        a, b, d = SM[bit]
        need(a*S[i]+b == d*S[i+1], 'ordinary S transition')
    locals_out.append(dict(V0=str(v0), S0=str(S[3]),
                           start=str(V[0]), finish=str(V[-1])))
result['local'] = dict(past=past, future=future, root=str(root),
                       modulus=str(period), representatives=locals_out)

# The actual two-circuit determinant formula, with preceding A-run indexing.
twos = []
for a1, b1, a2, b2 in [(2, 1, 3, 1), (3, 1, 4, 2), (7, 3, 10, 4)]:
    word = [1]*b1+[0]*a2+[1]*b2+[0]*a1
    a, b, d = compose(word)
    need(d > a, 'positive two-circuit control')
    V = phases(word)
    v1, v2 = V[0], V[b1+a2]
    nu1, nu2 = (c*v1-kappa)/3**(27*a1), (c*v2-kappa)/3**(27*a2)
    Delta = d-a
    form1 = g.mpq(kappa*((3**(28*b1)-2**(44*b1))*3**(28*b2+27*a2)
                  + 2**(44*b1+43*a2)*(3**(28*b2)-2**(44*b2))), Delta)
    need(nu1 == form1 and nu1 > 0 and nu2 > 0, 'two-circuit formula')
    need(3**(28*b1)*(3**(27*a1)*nu1+kappa)
         == 2**(44*b1)*(2**(43*a2)*nu2+kappa), 'circuit 1')
    need(3**(28*b2)*(3**(27*a2)*nu2+kappa)
         == 2**(44*b2)*(2**(43*a1)*nu1+kappa), 'circuit 2')
    twos.append(dict(runs=[a1, b1, a2, b2], V0=str(v1),
                     ordinary=all(v.denominator == 1 for v in V)))
result['two_circuit'] = twos

# Repair the occupancy calibration without extrapolating its three tests.
la, lb = g.mpq(p, r), g.mpq(P, R)
rho = la*lb
fix = g.mpq(q, c)
shift = (lb*g.mpq(q, r)+g.mpq(Q, R))/(rho-1)
M = (fix+la**2*shift)/(1-la**2)
need(M < 2735, 'uniform family minimum below 2735')
result['uniform_family_minimum'] = str(M)

# Exact logarithm interval and a single rational separation certificate.
l2, u2 = log_interval(g.mpq(1, 3))
l3, u3 = log_interval(g.mpq(1, 2))
lo, hi = l3/u2, u3/l2
need(hi-lo < g.mpq(1, g.mpz(2)**1790), 'log interval width')
cf = cf_interval(lo, hi, g.mpz(2)**700)
rows = []
for pp, qq, digit in cf:
    if qq > 2**350:
        rows.append(dict(p=str(pp), q=str(qq), bits=int(qq).bit_length(), digit=digit))
certs = []
for bound_bits in [350, 355, 360, 361, 362]:
    bound = g.mpz(2)**bound_bits
    for pp, qq, digit in cf:
        if qq <= bound:
            continue
        err = max(abs(g.mpq(pp, qq)-lo), abs(g.mpq(pp, qq)-hi))
        sep = g.mpq(1, qq)-bound*err
        if sep > g.mpq(1, g.mpz(2)**363):
            certs.append(dict(bound_bits=bound_bits, p=str(pp), q=str(qq),
                              separation_gt_2_neg_363=True))
            break
result['log_certificates'] = certs
result['convergents'] = rows

# A one-sided Farey certificate avoids importing a best-approximation theorem.
T0 = g.mpz('51433346272965975580604042578834457882126349073545341789908697193894502873023320168507206013027098965182347459')
lp, lq, up, uq = g.mpz(1), g.mpz(1), g.mpz(2), g.mpz(1)
steps = 0
while lq+uq < T0:
    mp, mq = lp+up, lq+uq
    if mp < mq*lo:
        lp, lq = mp, mq
    elif mp > mq*hi:
        up, uq = mp, mq
    else:
        raise ValueError('log interval insufficient for Farey decision')
    need(up*lq-lp*uq == 1, 'Farey determinant')
    steps += 1
need(lq+uq == T0, 'first untested denominator is T0')
need(up-uq*hi > g.mpq(1, g.mpz(2)**364), 'all smaller positive errors exceed 2^-364')
need(0 < lp+up-(lq+uq)*hi < lp+up-(lq+uq)*lo < g.mpq(1, g.mpz(2)**364),
     'T0 crosses the positive error threshold')
need(3**54 > 2**85 and G > 2**66 and 4*g.mpq(Q, R) < 152,
     'rational occupancy constants')
need(152**4 < 2**29 and g.mpq(29, 4)-380+g.mpq(644, 85) < -365,
     'occupancy forces 1-Lambda below 2^-365')
need(g.mpq(2, 3) < l2 < u2 < g.mpq(7, 10), 'elementary log2 bounds')
need(T0 < 2**365 and g.mpq(1)+361*g.mpq(7,10) < 256,
     'H_(J-1) below 256 for t<T0 and J<t/27')
small_err = max(abs(g.mpq(24727,15601)-lo), abs(g.mpq(24727,15601)-hi))
need(g.mpq(1,15601)-14364*small_err > g.mpq(1,2**15), 'small J rational separation')
need(g.mpq(29,4)-147+g.mpq(84*2,85) < -137,
     'small J occupancy gap')
result['T0_certificate'] = dict(T0=str(T0), farey_steps=steps,
    lower_p=str(lp), lower_q=str(lq), upper_p=str(up), upper_q=str(uq),
    all_positive_errors_below_T0_gt_2_neg_364=True)

# Constants in the conditional circuit-count estimate.
need(3**2800 < 2**4444, 'rho = 28 log2(3)/44 < 101/100')
need(c < 2**41, 'A-run additive logarithm')
need(g.mpq(28,44)+g.mpq(27*101,43*100) < g.mpq(13,10),
     'circuit length coefficient')
need(g.mpq(27*41,43) < 26, 'circuit length constant')
need(79*h+Q < G, 'minimum V is below physical minimum u')
need(2**355 > 3*(18440+6*355)+52, 'two-circuit contradiction threshold')
result['conditional_two_circuit_constants'] = True

# Exact first compressed source: B^m A^n at a certified positive near-cell.
for pp, qq, digit in cf:
    elow, ehigh = 16*(pp-qq*hi), 16*(pp-qq*lo)
    if (pp-qq) % 2 == 1 and g.mpq(1,2**210) < elow < ehigh < g.mpq(1,2**184):
        t, a = 16*qq, 16*pp
        J, m, n = pp-qq, 43*qq-27*pp, 28*pp-44*qq
        if J > 2**187:
            break
else:
    raise ValueError('no certified one-valley source')
need(m > 10 and n > 32 and J == m+n and g.gcd(J,m) == 1,
     'primitive one-valley block counts')
need(27*J+m == t and 43*J+m == a, 'one-valley half totals')
need(la**32 < g.mpq(1,8), 'small A-tail bound')
cb = g.mpq(Q,h)
need(cb/2+fix-(cb+fix)/8 > 100 and cb+fix < 2**9,
     'one-valley numerator lies between 100 and 512')
need(g.mpq(69,100) < l2 and 187*g.mpq(69,100) > 128 and G < 2**67,
     'one-valley harmonic factor above 128 and x above 2^130')
need(fix < 227 and g.mpq(2**190,2**190-227) < g.mpq(1001,1000),
     'one-valley occupancy coefficient')
Oupper = lb/(lb-1)+g.mpq(1001,1000)*la/(1-la)
need(Oupper < 11, 'one-valley occupancy less than 11')
for L in range(4):
    need(2**L*(1+g.mpq(2**130,3**(27*L))) > 11, 'one-valley harmonic inequality')
need((lb-1)*(1+cb/g.mpq(2**190)) < 1, 'one-valley adjacent difference below s')
need(44*(m-1) > 220, 'one-valley ordinary context divisor exceeds s')
need(t < 2**200 and g.mpq(t,3*2**420) < g.mpq(2,3)*elow,
     'one-valley scalar B=2^420 from log(1+1/(3B))<1/(3B)')
need((lb-1)*cb < (2-lb)*2**190, 'one-valley S1 below 2s')
need(2**190-15 > 2**189 and 44*(m-1) > 800,
     'one-valley all-root mass below 2^-341')
result['symbolic_one_valley'] = dict(t=str(t), a=str(a), J=str(J), m=str(m), n=str(n),
    epsilon_interval='2^-210 < a-t*log2(3) < 2^-184',
    s_interval='2^190 < s < 2^220', occupancy_upper=str(Oupper),
    harmonic_all_L=True, ordinary_S=False, all_root_paired_bound='less than 2^-341',
    conductor_nonzero_reason='0 < S1-S0 < s < 2^220 < G*2^(44(m-1))')

# A tested repair: many short runs, large s, small O, all run size bounds.
# C=BBA expands, E=BAA contracts. This still fails *actual* long contexts.
ac, bc, dc = compose([1,1,0], SM)
ae, be, de = compose([1,0,0], SM)
lc, le = g.mpq(ac,dc), g.mpq(ae,de)
cc, fe = g.mpq(bc,ac-dc), g.mpq(be,de-ae)
need(lc > 1 and 0 < le < 1 and cc > 0 and fe > 0, 'two macro directions')
need(le**128 < g.mpq(1,8), 'long E-run tail')
need(3*cc/8+(la**2-g.mpq(1,8))*fe > 100 and cc+fe+fix < 2**15,
     'short-run source numerator bounds')
Oshort = 3/(1-1/lc)+3*g.mpq(1001,1000)/(1-le)+2
need(Oshort < 256, 'short-run occupancy bound')
for pp, qq, digit in cf:
    elow, ehigh = 16*(pp-qq*hi), 16*(pp-qq*lo)
    if (pp-qq) % 2 and g.mpq(1,2**660) < elow < ehigh < g.mpq(1,2**600):
        tt, aa = 16*qq, 16*pp
        JJ, mm = pp-qq, 43*qq-27*pp
        tail = int(JJ % 3)
        kk, ll = mm-(JJ-tail)//3, 2*(JJ-tail)//3-mm
        if JJ > 2**595:
            break
else:
    raise ValueError('no short-run near-cell')
need(kk > 128 and ll > 128 and 3*(kk+ll)+tail == JJ and 2*kk+ll == mm,
     'short-run counts and tail')
need(JJ % 2 and g.gcd(JJ,mm) == 1, 'short-run full U and primitivity')
need(27*JJ+mm == tt and 43*JJ+mm == aa, 'short-run half totals')
need(fe < 2**15 and g.mpq(2**606,2**606-2**15) < g.mpq(1001,1000),
     'short-run reverse-geometric bound')
for L in range(8):
    need(2**L*(1+g.mpq(2**539,3**(27*L))) > 256, 'short-run harmonic inequality')
need(h > 2**42 and G < 2**67 and c > 2**40 and 3**108 < 2**172,
     'short-run y and nu are above one at every run')
need(tt < 2**700 and g.mpq(tt,3*2**1400) < g.mpq(2,3)*elow,
     'short-run scalar certificate')
need(lc < g.mpq(3,2) and g.mpq(bc,dc) < 2**605 and 131*(kk-1)>2000,
     'short-run macro context gives paired bound below 2^-521')
result['symbolic_short_runs'] = dict(t=str(tt), a=str(aa), J=str(JJ),
    B_count=str(mm), C_count=str(kk), E_count=str(ll), A_tail=tail,
    word='(BBA)^C_count (BAA)^E_count A^A_tail',
    epsilon_interval='2^-660 < a-t*log2(3) < 2^-600',
    s_interval='2^606 < s < 2^676', occupancy_upper=str(Oshort),
    all_B_runs_at_most=2, all_A_runs_at_most=4,
    all_run_size_bounds=True, harmonic_all_L=True, ordinary_S=False,
    all_root_paired_bound='less than 2^-521')
expected = json.loads((HERE/'assets/certificates.json').read_text())
for key, value in expected.items():
    need(result[key] == value, 'retained mathematical certificate: '+key)
raise SystemExit(CHECKER.finish())
