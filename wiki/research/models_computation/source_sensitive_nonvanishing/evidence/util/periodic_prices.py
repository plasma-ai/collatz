"""Exact paid periodic-comparator determinants; finite calibration only."""
import json
import math
from fractions import Fraction as F
from itertools import combinations, product

from checks import require
from fixtures import V0, EPS_WORD, least_t0, chain, pred, native_ok

p, q, R = 243, 128, 115
mu, tail_bound = F(q, p), F(47488, 106537)
sep = 1-2*tail_bound
checks = 0


def need(ok, message):
    global checks
    checks += 1
    require(ok, message)


def val(n, prime):
    n = abs(n)
    if n == 0:
        raise ValueError('valuation at zero')
    k = 0
    while n % prime == 0:
        n //= prime
        k += 1
    return k


def cap2(w):
    return all(not (w[i] == w[(i+1) % len(w)] == w[(i+2) % len(w)])
               for i in range(len(w)))


def comparator(w, tau=None):
    n = len(w)
    if tau is None:
        tau = F(R*sum(e*q**j*p**(n-1-j) for j, e in enumerate(w)), p**n-q**n)
    E, D = tau.numerator, tau.denominator
    content = math.gcd(R*D, E-9*D)
    A, b = R*D//content, (E-9*D)//content
    need(R % content == 0 and content % 2 and math.gcd(D, 6) == 1,
         'entire native primitive content and periodic denominator')
    need(math.gcd(A, b) == 1 and 0 < tau < 1, 'primitive nonzero mixed comparator')
    return dict(word=tuple(w), E=E, D=D, content=content, A=A, b=b, tau=tau)


def mismatch(w, z):
    for B in range(len(w)+len(z)):
        if w[B % len(w)] != z[B % len(z)]:
            return B
    raise AssertionError('distinct rational references did not mismatch')


def pair(a, b):
    B = mismatch(a['word'], b['word'])
    S = next(j for j in range(len(a['word'])+len(b['word']))
             if a['word'][(-1-j) % len(a['word'])] != b['word'][(-1-j) % len(b['word'])])
    g = math.gcd(a['A'], b['A'])
    J = (b['A']*a['b']-a['A']*b['b'])//g
    W = F(R*a['D']*b['D'], a['content']*b['content']*g)
    need(J == W*(a['tau']-b['tau']), 'source cancellation with primitive annihilator')
    need(val(J, 2) == 7*B, 'exact precision at first reference mismatch')
    need(val(J, 3) == 5*S, 'exact ternary precision from the entire common past')
    need(sep*W*mu**B <= abs(J) <= W*mu**B, 'separated two-sided real price')
    need(W >= p**B, 'no unpriced determinant gain')
    need(W >= p**(B+S), 'two-sided gain charges the whole common word')
    need(math.gcd(0, J) == abs(J) and abs(J)//math.gcd(0, J) == 1,
         'entire resultant-form content removes its dyadic precision')
    common_den = math.lcm(a['D'], b['D'])
    need(W == F(common_den, math.gcd(a['content'], b['content'])),
         'full common-denominator/native-content simplification')
    need(B < len(a['word'])+len(b['word'])-math.gcd(len(a['word']), len(b['word'])),
         'Fine-Wilf threshold, not a source-conditioned gain')
    need(B+S < len(a['word'])+len(b['word'])-math.gcd(len(a['word']), len(b['word'])),
         'two-sided overlap pays the same complete word length')
    return B, J, W, g


def main():
    global checks
    checks = 0
    words, references = 0, {}
    for n in range(2, 13):
        for w in product((0, 1), repeat=n):
            if cap2(w):
                words += 1
                a = comparator(w)
                references.setdefault(a['tau'], a)

    count, units, no3, max_B, content_values = 0, 0, 0, 0, set()
    unit_examples = []
    for a, b in combinations(references.values(), 2):
        B, J, W, g = pair(a, b)
        count += 1
        units += abs(J) == q**B
        no3 += J % 3 != 0
        max_B = max(max_B, B)
        content_values.update((a['content'], b['content']))
        if abs(J) == q**B and B >= 2 and len(unit_examples) < 8:
            unit_examples.append(dict(first=''.join(map(str, a['word'])),
                                      second=''.join(map(str, b['word'])), B=B,
                                      J=str(J), W=str(W)))

    a, b = comparator((0, 1)), comparator((0, 1, 0))
    B, J, W, g = pair(a, b)
    need(B == 3 and J == q**3 and W == 39525227, 'tight explicit determinant')
    need(J % 3 != 0, 'no extra ternary valuation in the tight example')
    word = [0, 1, 0, 0]
    ds = [9-e for e in word]
    source = least_t0(ds)
    while pred(source)[0] is not None:
        source += q**len(word)
    ts, actual = chain(source, len(ds))
    need(actual == ds and all(t > 0 for t in ts), 'one complete positive source and every endpoint')
    need(pred(source)[0] is None and native_ok(source, ds), 'complete inverse root and native guards')
    Na, Nb = a['A']*source+a['b'], b['A']*source+b['b']
    need(Na > 0 and Nb > 0 and val(Na, 2) == 21 and val(Nb, 2) >= 28,
         'both nonzero original-source forms with their actual precision')
    need((b['A']//g)*Na-(a['A']//g)*Nb == q**3,
         'full annihilator evaluated at the unchanged source')

    fixture_rows = []
    for name, s, letters in (
        ('direct', 1510035, [0, 0, 1]),
        ('L4292_x_and_real_gap_zeta', V0, [int(c) for c in EPS_WORD]),
    ):
        need(native_ok(s, [9-e for e in letters]), 'unchanged fixture native guards')
        entries = []
        for item in (a, b, comparator(letters)):
            N = item['A']*s+item['b']
            K = 0
            while K < len(letters) and letters[K] == item['word'][K % len(item['word'])]:
                K += 1
            need(N > 0 and N % q**K == 0, 'actual-source comparator including full primitive price')
            if K < len(letters):
                need(val(N, 2) == 7*K, 'actual-source first mismatch precision')
            entries.append(dict(period=len(item['word']), matched=K, content=item['content'],
                                A=str(item['A']), b=str(item['b']),
                                value_bits=N.bit_length(), v2=val(N, 2)))
        fixture_rows.append(dict(name=name, source=str(s), forms=entries))

    family, shifts = [], 0
    for k in range(1, 129):
        period = [0, 1]*k+[0]
        item = comparator(period)
        L = len(period)
        BB, JJ, WW, gg = pair(a, item)
        S = (p**L-q**L)//R
        need(item['D'] == S and BB == L and JJ == q**L and WW == (p+q)*S,
             'all-order tight residual family with full primitive contents')
        whole = period+[0]
        letters = [9-e for e in whole]
        s = least_t0(letters)
        while pred(s)[0] is not None:
            s += q**len(letters)
        tt, dd = chain(s, len(letters))
        need(dd == letters and pred(s)[0] is None and all(t > 0 for t in tt),
             'one complete ordinary source per finite family instance')
        need(native_ok(s, letters), 'all native blocks of the family instance')
        N1, N2 = a['A']*s+a['b'], item['A']*s+item['b']
        need(N1 > 0 and N2 > 0 and val(N1, 2) == 7*L and val(N2, 2) >= 7*(L+1),
             'family original-source precisions including the terminal endpoint')
        need((item['A']//gg)*N1-(a['A']//gg)*N2 == q**L,
             'native primitive annihilator pays exactly the shared precision')
        ta, tb, deposit = a['tau'], item['tau'], 0
        for h in range(L+1):
            aw = a['word'][h % 2:]+a['word'][:h % 2]
            bw = item['word'][h % L:]+item['word'][:h % L]
            ar, br = comparator(aw, ta), comparator(bw, tb)
            Bh, Jh, Wh, gh = pair(ar, br)
            need(Bh == L-h and Jh == q**(L-h)*p**h and Wh == WW,
                 'two-sided tight residual at every actual cut')
            for old, new in ((a, ar), (item, br)):
                need(old['D'] == new['D'] and old['content'] == new['content'],
                     'rotation retains all periodic denominator and native content')
                ca, cb = new['A']*p**h, new['b']*q**h-new['A']*deposit
                need((ca, cb) == (p**h*old['A'], p**h*old['b']),
                     'exact pullback to the unchanged original source')
                need(math.gcd(ca, cb) == p**h,
                     'whole transported coefficient content including the3-power')
                need(q**h*(new['A']*tt[h]+new['b']) == p**h*(old['A']*s+old['b']),
                     'actual positive endpoint transport, not independent CRT representatives')
            need(q**h*Jh//p**h == q**L, 'ternary gain is spent by original-source transport')
            shifts += 1
            if h < L:
                ta = (p*ta-R*whole[h])/q
                tb = (p*tb-R*whole[h])/q
                deposit = p*deposit+letters[h]*q**h
        family.append(dict(L=L, source_bits=s.bit_length(), content=item['content']))

    out = dict(checks=checks, cyclic_words=words, distinct_references=len(references),
               distinct_pairs=count, unit_residual_pairs=units, non3divisible_pairs=no3,
               max_common_prefix=max_B, native_primitive_contents=sorted(content_values),
               separator=str(sep), examples=unit_examples,
               explicit=dict(source=str(source), endpoints=list(map(str, ts)),
                             epsilon=word, y=str(R*source-9),
                             first=dict(A=a['A'], b=a['b'], D=a['D'], E=a['E']),
                             second=dict(A=b['A'], b=b['b'], D=b['D'], E=b['E']),
                             values=[str(Na), str(Nb)], valuations=[val(Na, 2), val(Nb, 2)],
                             annihilator=[b['A']//g, -a['A']//g], J=str(J), W=str(W)),
               fixtures=fixture_rows,
               all_order_family=dict(instances=len(family), last=family[-1],
                                     shifts=shifts,
                                     contents=sorted({r['content'] for r in family})))
    return out
