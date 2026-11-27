"""Exact LC/QG and separated-shadow first tests; no infinite realizer inferred."""
import json
import math
from fractions import Fraction as F
from itertools import product

from checks import require
from fixtures import V0, EPS_WORD, least_t0, chain, pred, native_ok
from switch_compression import root_history, valuation, free
from source_inputs import bounded_run_source

p, q, R = 243, 128, 115
mu = F(q, p)
checks = 0


def need(ok, label):
    global checks
    checks += 1
    require(ok, label)


def exact_ladder(source, word, selected=None):
    s, ds = root_history(source, word)
    ts, actual = chain(s, len(ds))
    need(actual == ds and pred(s)[0] is None, 'complete unchanged positive source')
    need(all(x > 0 for x in ts), 'all positive integral endpoints')
    powers = [1]
    for _ in ds:
        powers.append(powers[-1] * p)
    switches, rows, f, u, num = [], [], None, None, None
    for B in range(1, len(ds) + 1):
        if B > 1 and ds[B-1] != ds[B-2]:
            switches.append(B-1)
            if f is None:
                f = B-1
                a = R*s-ds[0]
                need(a % q**f == 0, 'first run divisibility')
                u = a // q**f
                num = powers[B-1]*u-(ds[B-1]-ds[B-2])
            else:
                num = p*num-(ds[B-1]-ds[B-2])*(1 << (7*(B-1-f)))
        elif num is not None:
            num *= p
        if f is None or (selected is not None and B not in selected):
            continue
        l = B-switches[-1]
        b = R*ts[B]-ds[B-1]
        need(b % powers[l] == 0, 'last run divisibility')
        v = b // powers[l]
        alpha, beta = valuation(u, 3), valuation(v, 2)
        need(u % 2 == 1 and alpha <= 4 and v % 3 != 0, 'exact boundary valuations')
        need(num == (v*powers[l-1]) << (7*(B-f)), 'LC partial-sum numerator')
        A, D = powers[B-l]*u, v << (7*(B-f))
        M, P = max(A, D), free(u)*free(v)
        # The two QG inequalities, with all logarithms eliminated.
        need(M*M*(R*s)**4*powers[B-l] >= P**3*(1 << (21*B)), 'QG lower exactly')
        need(M*M*powers[B-l]*(R*s-9)**6
             <= P**3*(1 << (21*(B+f)+3*beta))*(R*s)**2*81**3, 'QG upper exactly')
        k = B.bit_length()
        bins = {}
        for i in switches:
            bins.setdefault(i//k, []).append(i)
        coeffs, units = [], []
        for inds in bins.values():
            a0, b0 = inds[0], inds[-1]
            c = sum(-(ds[i]-ds[i-1])*q**(i-a0)*powers[b0-i] for i in inds)
            x = powers[B-l-b0] << (7*(a0-f))
            need(c != 0 and math.gcd(c, 6) == 1, 'full nonzero coefficient')
            coeffs.append(c)
            units.append(x)
        H, n = max(1, *map(abs, coeffs)), len(bins)+1
        need(D == A+sum(c*x for c, x in zip(coeffs, units)), 'exact LC regrouping')
        need(H <= powers[k-1] and n <= (B+k-1)//k+1, 'QG-minus full bin prices')
        need(math.gcd(A, *units) == 1, 'primitive variable vector')
        Q = math.log2(M)-1.5*math.log2(P)-2*math.log2(H)-4*n
        rows.append(dict(B=B, f=f, l=l, alpha=alpha, beta=beta, k=k, n=n,
                         Q=Q, root_bits=s.bit_length(),
                         H_bits=H.bit_length(), P_bits=P.bit_length(),
                         fits_C1=M*M <= 256**n*H**4*P**3))
    return dict(B=len(ds), checked=len(rows), last=rows[-1] if rows else None,
                minQ=min((x['Q'] for x in rows), default=None),
                maxQ=max((x['Q'] for x in rows), default=None))


def cyclic_cap(w, cap):
    return all(len({w[(j+k) % len(w)] for k in range(cap+1)}) > 1
               for j in range(len(w)))


def period_tail(w):
    return (1-mu)*sum(e*mu**i for i, e in enumerate(w))/(1-mu**len(w))


def db_word(order):
    a = [0]*(2*order)
    out = []
    def visit(t, per):
        if t > order:
            if order % per == 0:
                out.extend(a[1:per+1])
        else:
            a[t] = a[t-per]
            visit(t+1, per)
            for j in range(a[t-per]+1, 2):
                a[t] = j
                visit(t+1, t)
    visit(1, 1)
    return out


def main():
    global checks
    checks = 0
    out = {}
    short_switched = 0
    for B in range(1, 13):
        for ww in product((8, 9), repeat=B):
            ww = list(ww)
            source = least_t0(ww)
            s, whole = root_history(source, ww)
            row = exact_ladder(source, ww, {len(whole)})
            short_switched += row['checked'] > 0
    need(short_switched == 8166, 'all switched short words')
    out['short'] = dict(words=8190, switched=short_switched)
    print('short exact QG done', flush=True)

    for name, source, ds in (
        ('direct', 1510035, [9, 9, 8]),
        ('zero_line', V0, [9-int(c) for c in EPS_WORD]),
        ('thue256', None, [9-i.bit_count()%2 for i in range(256)]),
    ):
        source = least_t0(ds) if source is None else source
        out[name] = exact_ladder(source, ds)

    w, source = bounded_run_source()
    ds = [9-int(c) for c in w]
    need(native_ok(source, ds), '8192-letter native Collatz guards')
    selected = set(range(64, len(w)+1, 64))
    selected.update(b for b in range(2, len(w)+1) if b.bit_length() != (b-1).bit_length())
    selected.update({2, 3, len(w)})
    out['bounded8192'] = exact_ladder(source, ds, selected)
    print('long exact QG done', flush=True)

    # The separation candidate, including its exact failure at run cap three.
    c2 = (mu+mu**2)/(1+mu+mu**2)
    c3 = (mu+mu**2+mu**3)/(1+mu+mu**2+mu**3)
    gap = 1-mu-c2
    need(mu+mu**2+mu**3 < 1 and gap > 0, 'strict cap-two gap')
    need(mu+mu**2+mu**3+mu**4 > 1, 'cap-three gap condition fails')
    need(c2 == period_tail([0, 1, 1]), 'cap-two extremal periodic tail')
    need(c3 == period_tail([0, 1, 1, 1]), 'cap-three extremal periodic tail')
    need(1-mu < c3 < mu, 'cap-three periodic tail is in the real overlap')
    cyclic = 0
    for B in range(2, 13):
        for ww in product((0, 1), repeat=B):
            if not cyclic_cap(ww, 2):
                continue
            tail = period_tail(ww)
            for j in range(B):
                need((tail <= c2 if ww[j] == 0 else tail >= 1-c2), 'separated actual tail interval')
                need(tail < 1-mu or tail > mu, 'no forward ambiguity')
                tail = (tail-(1-mu)*ww[j])/mu
            source0 = least_t0([9-e for e in ww])
            need(native_ok(source0, [9-e for e in ww]), 'finite native realizer of cyclic word')
            cyclic += 1
    out['separation'] = dict(c2=str(c2), c3=str(c3), gap=str(gap),
                             error_gap=str(gap/p), cyclic_words=cyclic)

    # A separated word can still have exponentially many factors.
    h = 8
    db = db_word(h)
    encoded = [e for b in db for e in ((0, 1) if b == 0 else (1, 0))]
    need(len(db) == 2**h and cyclic_cap(encoded, 2), 'encoded de Bruijn cycle')
    m = 2*h+2
    extended = encoded+encoded[:m-1]
    factors = {tuple(extended[j:j+m]) for j in range(len(encoded))}
    even_factors = {tuple(extended[j:j+m]) for j in range(0, len(encoded), 2)}
    need(len(even_factors) == 2**h, 'each aligned encoded factor is distinct')
    need(p**len(factors) > q**len(factors)*(1 << (7*m)),
         'factor count exceeds repetition-consumer slope exactly')
    period = len(encoded)
    whole = encoded*2 + [1-encoded[0]]
    source0 = least_t0([9-e for e in whole])
    need(native_ok(source0, [9-e for e in whole]), 'one finite native source for separated repetition')
    need(pred(source0)[0] is None, 'comparison original is a complete native root')
    y0 = R*source0-9
    yp = -period_tail(encoded)
    den = p**period-q**period
    dep = sum(e*q**i*p**(period-1-i) for i, e in enumerate(encoded))
    need(yp == F(-R*dep, den) and -1 < yp < 0, 'full periodic rational original')
    cross = den*y0+R*dep
    match = 2*period
    need(valuation(cross, 2) == 7*match, 'exact paid comparison at first mismatch')
    need((1 << (7*match)) <= cross < p**period*(y0+1), 'full periodic denominator and source price')
    content = math.gcd(den, R*dep)
    reduced_den, reduced_cross = den//content, cross//content
    need(content % 2 == 1 and math.gcd(reduced_den, reduced_cross) == 1,
         'whole periodic primitive content')
    need(valuation(reduced_cross, 2) == 7*match,
         'primitive content preserves exact dyadic precision')
    need((1 << (7*match)) <= reduced_cross < reduced_den*(y0+1),
         'entire reduced denominator remains priced')
    out['noncollision'] = dict(period=period, factor_length=m,
                               distinct_factors=len(factors), distinct_aligned=len(even_factors),
                               matched_letters=match, source_bits=source0.bit_length(),
                               period_denominator_bits=den.bit_length(),
                               whole_primitive_content=str(content),
                               reduced_denominator_bits=reduced_den.bit_length(),
                               v2_numerator=valuation(cross, 2),
                               height_slack_bits=period*math.log2(p)+math.log2(y0+1)-7*match,
                               primitive_height_slack_bits=math.log2(reduced_den)+math.log2(y0+1)-7*match)

    # Exact constants, conventions and the published ceiling-map dictionary.
    need(81**150*(115**3)**100 < (1 << 987)*106**300, '9.87 is a strict uniform upper constant')
    need({(t-1) % q for t in range(1, q+1) if p*t % q in (8, 9)} == {18, 87}, 'published residue dictionary')
    for t in range(1, 1025):
        d = p*t % q
        if d in (8, 9):
            need((p*t-d)//q-1 == (p*(t-1)+q-1)//q, 'ceiling map in m=t-1')
    need(out['direct']['last']['fits_C1'], 'direct least C_s is exactly one')
    out['checks'] = checks
    out['claims'] = dict(QG_exact=True, overlap_cap2=True, overlap_implies_low_complexity=False,
                         sourcewise_height_proved=False, infinite_source_supplied=False)
    return out
