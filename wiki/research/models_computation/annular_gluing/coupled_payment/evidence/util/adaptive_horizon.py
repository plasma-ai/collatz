"""Exact original-dependent horizon, continued fractions and native witnesses."""

from bisect import bisect_right
from fractions import Fraction as F
import itertools
from burst_native import check, orbit, word_source


def exact_ok(t, p, three, K, beta):
    return (p*p*(three-(1 << K)) >= t*three
            and (1 << (2*K+2))*three*(p**3-p*t) >= (three*p+beta)**3)


def thresholds(T):
    out = []
    three, beta = 1, 0
    for t in range(1, T+1):
        beta = 3*beta+(1 << (three.bit_length()-1))
        three *= 3
        K = three.bit_length()-1
        lo, hi = 2, 3
        while not exact_ok(t, hi, three, K, beta):
            hi *= 2
        while hi-lo > 1:
            mid = (lo+hi)//2
            if exact_ok(t, mid, three, K, beta):
                hi = mid
            else:
                lo = mid
        out.append(hi)
    return out

def atanh_log_bounds(inv_r, terms):
    """2 atanh(1/inv_r), using a positive series and a geometric tail."""
    z = F(1, inv_r)
    power = z
    partial = F(0)
    for k in range(terms):
        partial += 2 * power / (2 * k + 1)
        power *= z * z
    remainder = 2 * power / ((2 * terms + 1) * (1 - z * z))
    return partial, partial + remainder


def certified_cf(count):
    l2, u2 = atanh_log_bounds(3, 600)
    l3, u3 = atanh_log_bounds(2, 600)
    lo, hi = l3 / u2, u3 / l2
    qs = []
    parts = []
    a, b = 1, 0
    for _ in range(count):
        c = lo.numerator // lo.denominator
        check(c == hi.numerator // hi.denominator, "CF interval insufficient")
        parts.append(c)
        a, b = b, c * b + a
        qs.append(b)
        lo, hi = 1 / (hi - c), 1 / (lo - c)
    return parts, qs


def horizon_and_blocks():
    out = {}
    P = thresholds(6000)
    M = list(itertools.accumulate(P, max))
    three, beta = 1, 0
    records = []
    last = 0
    for t, p in enumerate(P, 1):
        beta = 3 * beta + (1 << (three.bit_length() - 1))
        three *= 3
        K = three.bit_length() - 1
        check(exact_ok(t, p, three, K, beta), "threshold does not pass")
        if p > 3:
            check(not exact_ok(t, p - 1, three, K, beta), "threshold not least")
        if p > last:
            records.append([t, p])
            last = p
    out['threshold_records'] = records
    out['threshold_count'] = len(P)

    def horizon(p):
        return bisect_right(M, p)

    parts, qs = certified_cf(220)
    bounds = [(3 * qs[i+1] * (qs[i] + qs[i+1]), qs[i+1] - 1)
              for i in range(len(qs)-1)]
    power_fail = []
    tested_spans = 0
    for i, (b, h) in enumerate(bounds[:-1]):
        low = max(b, 2**30)
        high = min(bounds[i+1][0] - 1, 2**731 - 1)
        if high < low:
            continue
        tested_spans += 1
        if h**1000 < high**363:
            power_fail.append([i, str(low), str(high), str(h)])
    check(bounds[-1][0] >= 2**731 or bounds[-1][1]**1000 >= (2**731-1)**363,
          "last CF span needs another convergent")
    check(not power_fail, 'certified finite power bound failed')
    check(bounds[0][0] <= 2**30, 'CF staircase lower endpoint uncovered')
    out['certified_cf'] = {'count': len(parts), 'first_denominators': qs[:16],
                           'max_partial_quotient': max(parts[1:]),
                           'tested_spans': tested_spans, 'power_fail': power_fail}

    exceptional = [3, 7, 27, 31, 47, 63, 71, 91, 103, 111, 155, 703, 1055]
    rows_out = []
    late_hugs = []
    for p in exceptional:
        rows = orbit(p)
        sigma = rows[-1][0]
        check(rows[-1][1] < p, "exception did not descend")
        hp = horizon(p)
        tau = next(t for t,n,A,C,b,a in rows if t and (1 << A) > b)
        check(tau == sigma, "coefficient/descent mismatch")
        minimum = None
        near = None
        hugs = []
        for t,n,A,C,b,a in rows[1:]:
            slack = F(p**3 * b - (1 << A) * min(p,n)**3, p*t*b)
            check(slack >= 1, "CCP counterexample")
            if minimum is None or slack < minimum:
                minimum, near = slack, [t,n,A]
            if t < tau and A == b.bit_length()-1:
                entry = [t,n,A,str(F(C,b)),str(slack)]
                hugs.append(entry)
                if t > hp:
                    late_hugs.append([p, hp, *entry])
        t,n,A,C,b,a = rows[-1]
        rows_out.append({'p':p,'h':hp,'tau':tau,'ccp_min_ratio':str(minimum),
                         'argmin':near,'cross_carry':str(F(C,b)),
                         'hugs':hugs})
    out['exceptional_residuals'] = rows_out
    out['late_hugs'] = late_hugs

    # First-test the proposed N2 inequality exactly, including t=0's source.
    dtests = []
    for p in (3, 7, 27, 31, 63, 703, 1055):
        rows = orbit(p)
        prefix = [n for t,n,A,C,b,a in rows[:-1]]
        check(len(set(prefix)) == len(prefix), "repeated excursion state")
        mass = sum((F(1, n*n) for n in prefix), F(0))
        bound = F(1, 2*(p-1))
        check(mass < bound, "N2 square-reciprocal bound")
        # The pointwise bound from N2 is x_t/(p+E_t) < sqrt(bound),
        # which does not exclude x_t approximately 1 for p >= 3.
        check(p*p*bound > 1, "pointwise N2 bound unexpectedly excludes 1")
        dtests.append([p,len(prefix),str(mass),str(bound)])
    out['distinctness_tests'] = dtests

    # Few-block words: maximal strings of valuation 1 followed by a>=2.
    # Test exact least positive sources, not concatenations of different starts.
    counts = {'words':0,'first_cross':0,'paid_least_source':0,
              'tau_exceeds_h':0,'non_descent':0,'small_exception':0}
    ex = []
    for k in (1,2):
        for lengths in itertools.product(range(1,17), repeat=k):
            for exits in itertools.product(range(2,19), repeat=k):
                word = tuple(a for l,b in zip(lengths,exits) for a in ([1]*(l-1)+[b]))
                p, A, C, base = word_source(word)
                counts['words'] += 1
                AA = 0
                first_cross = None
                bb = 1
                for t,a in enumerate(word,1):
                    AA += a
                    bb *= 3
                    if first_cross is None and (1 << AA) > bb:
                        first_cross = t
                if first_cross != len(word):
                    continue
                counts['first_cross'] += 1
                q = (base*p+C) >> A
                check((1 << A)*q == base*p+C, "word endpoint")
                check(F(C,base) < k, "block carry ceiling")
                if p == 1:
                    counts['small_exception'] += 1
                    continue
                if p**3*base - (1 << A)*min(p,q)**3 >= p*len(word)*base:
                    counts['paid_least_source'] += 1
                else:
                    raise RuntimeError(f'few-block CCP counterexample {p,word}')
                if q >= p:
                    counts['non_descent'] += 1
                if len(word) > horizon(p):
                    counts['tau_exceeds_h'] += 1
                    ex.append([p,list(word),q])
    out['few_block'] = counts
    out['few_block_exceptions'] = ex[:40]
    out['control_laps'] = []
    for mult,sign,p,L in ((3,-1,5,2),(3,-1,17,7),(5,1,13,3),(5,1,17,3)):
        rows = orbit(p,mult,sign,cap=4*L,stop_descent=False)
        t,n,A,C,b,a = rows[L]
        check(n==p,'control lap failed')
        out['control_laps'].append([mult,sign,p,L,(1 << A)-sign*C-b,
                                   str(F(1 << A,b)),
                                   len(set(n for _,n,_,_,_,_ in rows))])
    check(len(P) == 6000 and horizon(2**20) == 2965, 'horizon coverage')
    check(counts['words'] == 74256, 'few-block word coverage')
    return out

def rational_horizon_and_bank():
    out = {}
    # A positive rational native cycle for 3n+1, above the original cutoff.
    # The prefix coefficients are the maximal admissible pre-crossing powers.
    length = 3631
    powers = [3**i for i in range(length+1)]
    vals = [b.bit_length()-1 for b in powers]
    vals[-1] += 1
    beta = 0
    for i in range(length):
        beta = 3*beta + (1 << vals[i])
    delta = (1 << vals[-1])-powers[-1]
    p = F(beta,delta)
    check(p > 2**20, 'rational original below cutoff')
    n = p
    for i in range(length):
        a = vals[i+1]-vals[i]
        raw = 3*n+1
        actual_a = (raw.numerator & -raw.numerator).bit_length()-1
        check(raw.denominator % 2 == 1 and actual_a == a, 'rational word not native')
        n = raw/(1 << a)
        if i < length-1:
            check(n > p, 'rational cycle original not minimal')
    check(n == p, 'rational word not closed')
    Ps = thresholds(length)
    M = []
    for v in Ps:
        M.append(max(v,M[-1] if M else 0))
    hp = bisect_right(M,p)
    check(length > hp, 'rational cycle covered by horizon')
    out['rational_cycle'] = {'length':length,'A':vals[-1],
                             'source_floor':p.numerator//p.denominator,
                             'source_numerator_bits':p.numerator.bit_length(),
                             'source_denominator_bits':p.denominator.bit_length(),
                             'horizon':hp,'native_checked_steps':length,
                             'source_formula':'beta_3631/(2^5755-3^3631)'}

    # Full one-bank tests on the commissioned fixtures, with no original reset.
    fixtures = [27,41]
    fixtures += [(2**(6*k+2)-13)//9 for k in range(1,25)]
    fixtures += [(-19*pow(11,-1,2**depth)) % (2**depth) for depth in (8,16,32,64)]
    costs = []
    for m in fixtures:
        n,A,base,t = m,0,1,0
        maxratio = F(0)
        B = 4*m**3
        while True:
            G = t+8*((n.bit_length()-1)-(m.bit_length()-1))
            need = G*base+(1 << A)*(n+1)
            check(need <= B*base, 'same original cubic bank failed')
            maxratio = max(maxratio,F(need,B*base))
            if n == 1:
                break
            check(t < 20000, 'fixture total stopping cap')
            raw = 3*n+1
            a = (raw & -raw).bit_length()-1
            n = raw >> a
            A += a
            base *= 3
            t += 1
        costs.append([str(m),t,str(maxratio)])
    out['one_bank_fixture_count'] = len(costs)
    out['one_bank_fixtures'] = costs
    return out
