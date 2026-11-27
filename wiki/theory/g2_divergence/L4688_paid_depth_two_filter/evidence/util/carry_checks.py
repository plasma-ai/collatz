"""Exact author checks for negative-carry repair and bounded macro intake.

All original sources are retained during each replay. Finite prefixes do not
certify divergence, and no sampled parameter is a universal quantifier.
"""

from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
import sys

ROOT = Path(__file__).resolve().parents[6]
HERE = Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(exist_ok=True)
spec = importlib.util.spec_from_file_location(
    'sparse_evidence', ROOT/'wiki/theory/g2_divergence/L4686_guarded_sparse_gap_descent/evidence/main.py')
ev = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ev)


def require(c, msg):
    if not c:
        raise ValueError(msg)


def v2(q):
    q = F(q)
    if not q:
        return None
    p, r = abs(q.numerator), q.denominator
    return (p & -p).bit_length() - (r & -r).bit_length()


def replay(n, m, a0, length):
    x, y, px, py, b = n, m, F(1), F(1), F(m+1)-a0*(n+1)
    a, sx, sy = a0, F(0), F(0)
    rows = []
    for t in range(length+1):
        require(y+1 == a*(x+1)+b, 'literal two-coordinate identity')
        require(b/py == F(m+1)-a0*(n+1)+sy-a0*sx, 'pre-step even deposits')
        if v2(a0) == -8 and ev.depth(x) < 8:
            require(v2(256*b) == ev.depth(x), 'forced saturation')
        rows.append((t, x, y, a, b, px, py))
        eps, eta = x % 2, y % 2
        if not eps:
            sx += 1/px
        if not eta:
            sy += 1/py
        an = a*F(3)**(eta-eps)
        b = (3**eta*b+1-eta-an*(1-eps))/2
        a = an
        px *= F(3**eps, 2)
        py *= F(3**eta, 2)
        x, y = ev.step(x), ev.step(y)
    return rows


def valuation_tests():
    rows = []
    for size in (6, 12, 24, 48, 96):
        # One fixed three-divisible input has a long shallow prefix and a
        # complete initial D certificate; its fixed paid Mersenne source
        # simultaneously has a long all-odd prefix.
        n = ev.completed_original(ev.I*size)
        h = 3*size-2
        m = (1 << h)-1
        tr = replay(n, m, F(129, 256), h)
        require(n % 3 == 0 and ev.depth(n) == 2, 'prescribed input')
        require(ev.price(m) < ev.price(n), 'original source is paid')
        require(all(row[4] < 0 for row in tr), 'persistent finite negative carry')
        require(all(ev.depth(row[1]) <= 2 for row in tr), 'input is shallow')
        require(all(v2(256*row[4]) <= 2 for row in tr), 'bounded carry valuation')
        require(ev.depth(m) == h, 'unbounded initial output depth')
        full_d = ev.full_depth(n)
        require(full_d == 6, 'complete input depth equals six')
        rows.append(dict(S=size, output_initial_depth=h, input_bits=n.bit_length(),
                         input_full_D=full_d, output_D_lower=3*h,
                         source_is_mersenne=True, input_three_divisible=True,
                         negative_carry_through=h, carry_valuation_bound=2,
                         n=str(n), m=str(m)))
    # Two independent originals also show the factor-of-two error in post-step normalization.
    # At t=0 x=3 is odd, y=2 is even, a0=1/2 and b0=1.
    tr = replay(3, 2, F(1, 2), 1)
    require(tr[1][4]/tr[1][6] == 2, 'one even deposit is one')
    require(1+1/tr[1][6] == 3, 'incorrect post-step formula gives three')
    return rows


def bank_tests():
    # Preserve one original through the fixed failing prefix, then compare
    # noncanonical slopes. All a0 choices below are fixed at the original.
    word = ev.Q+ev.w(16)+ev.w(32)+ev.w(40)+ev.w(6)*4+ev.I*3
    n = ev.completed_original(word)
    length = len(word)
    sources = [('A', (129*n-239)//256, F(129, 256)),
               ('half', (n-1)//2, F(1, 2)),
               ('translate32', n-32, F(1)),
               ('mersenne', (1 << (n.bit_length()-3))-1, F(1, 4))]
    # A deeper paid original can be larger than the input. Use its exact
    # initial ratio, then double it once at the ORIGINAL, never at a cut.
    depth = min(n.bit_length()+4, ev.price(n).bit_length()-2)
    deep = (1 << depth)-1
    sources.append(('deep', deep, F(deep+1, n+1)))
    result = []
    for label, m, base in sources:
        require(m > 0 and ev.price(m) < ev.price(n), 'bank payment')
        for multiple in (1, 2, 16):
            a0 = base*multiple
            tr = replay(n, m, a0, length)
            negatives = [r for r in tr if r[4] <= 0]
            final = tr[-1]
            result.append(dict(source=label, multiplier=multiple, a0=str(a0),
                               original_depth=ev.depth(m), original_bits=m.bit_length(),
                               negative_cuts=len(negatives), total_cuts=len(tr),
                               final_b_over_a=str(final[4]/final[3]),
                               final_output_depth=ev.depth(final[2]),
                               maximum_output_depth=max(ev.depth(r[2]) for r in tr),
                               first_positive=next((r[0] for r in tr if r[4]>0), None)))
    return dict(input_bits=n.bit_length(), input_full_D=ev.full_depth(n),
                prefix_length=length, comparisons=result)


def macro_census(bound_bits=40):
    # Enumerate every odd 0<u<2^bound_bits and 6<=S<=40 that admits
    # TWO further grammar blocks, without scanning 2^bound_bits integers.
    # Solve the length-two binary cylinder before constructing integers.
    bound = 1 << bound_bits
    initial = []
    for s in range(6, 41):
        max_r = ((9**s*bound+5).bit_length()-2)//3
        for r in range(6, max_r+1):
            max_u1 = (9**s*bound+5) >> (3*r+1)
            max_t = ((9**r*max_u1+5).bit_length()-2)//3
            for t in range(6, max_t+1):
                exponent = 3*(r+t)+2
                modulus = 1 << (exponent+1)
                offset = 5*9**r+5*(1 << (3*r+1))
                residue = ((1 << exponent)-offset)*pow(9**(s+r), -1, modulus) % modulus
                for u in range(residue or modulus, bound, modulus):
                    if u % 2 == 0:
                        continue
                    u1 = (9**s*u+5) >> (3*r+1)
                    u2 = (9**r*u1+5) >> (3*t+1)
                    require(9**s*u+5 == u1*(1 << (3*r+1)), 'first exact division')
                    require(9**r*u1+5 == u2*(1 << (3*t+1)), 'second exact division')
                    require(u1 % 2 and u2 % 2, 'both valuations exact')
                    n = (1 << (3*s))*u-5
                    m = 129*(1 << (3*s-8))*u-1
                    require(ev.price(m) < ev.price(n), 'A source is originally paid')
                    sizes, uu, ss = [s, r, t], u2, t
                    for _ in range(30):
                        num = 9**ss*uu+5
                        val = (num & -num).bit_length()-1
                        if val < 19 or val % 3 != 1:
                            break
                        ss, uu = (val-1)//3, num >> val
                        sizes.append(ss)
                    delta, q = 0, F(-1)
                    first_positive = None
                    for j, size in enumerate(sizes[:-1]):
                        delta, q, _ = ev.reset(delta, q, size)
                        if q > 0 and first_positive is None:
                            first_positive = j+1
                    initial.append(dict(S=s, u=u, sizes=sizes, first_positive=first_positive,
                                        final_q=str(q), final_delta=delta,
                                        n_three_divisible=n % 3 == 0))
    require(len({(r['S'], r['u']) for r in initial}) == len(initial), 'no duplicate originals')
    hist = {}
    for row in initial:
        key = str(len(row['sizes']))
        hist[key] = hist.get(key, 0)+1
    return dict(bound_bits=bound_bits, S_range=[6, 40],
                originals=len(initial), grammar_length_histogram=hist,
                captured=sum(r['first_positive'] is not None for r in initial),
                rows=initial)


def controls():
    out = []
    for p, sigma, initials in ((3, -1, (1, 5, 17)), (5, 1, (1, 13, 17))):
        for n in initials:
            x, seen, word = n, {}, ''
            while x not in seen:
                seen[x] = len(word)
                eps = x % 2
                z = (p-2)*x+sigma
                xn = (p*x+sigma)//2 if eps else x//2
                zn = (p-2)*xn+sigma
                require(2*zn == p**eps*z+sigma*(1-eps), 'native coordinate law')
                word += str(eps)
                x = xn
            out.append(dict(p=p, sign=sigma, source=n, word=word, repeat=x))
    return out


def growth_tests():
    rate = F(149, 100)
    ratio = F(3, 2)/rate
    h = 1
    while ratio**h <= 6:
        h += 1
    require(F(3**65, 2**66) < rate**66, 'bounded-run grammar has slower growth')
    require(64**40 < 2*63**40, 'L6000 K is below 512')
    rows = []
    # The same finite original source is replayed with twice its canonical
    # comparison slope. This changes no input/output parity or original cost.
    words = {
        'repaired': ev.Q+ev.w(16)+ev.w(17)+ev.w(15)+ev.w(100)
                    +ev.w(20)+ev.w(70)+ev.w(500)+ev.I*3,
        'F': ev.Q+ev.w(16)+ev.w(32)+ev.w(40)+ev.w(6)*4+ev.I*3,
    }
    for label, word in words.items():
        n = ev.completed_original(word)
        m = (129*n-239)//256
        tr = replay(n, m, F(129, 128), len(word))
        require(all(r[4] < 0 for r in tr), 'negative over entire finite test')
        minimum, maximum, min_clock, witness = None, F(1), None, None
        for row in tr:
            t, _, _, _, b, _, _ = row
            normalized = -b/rate**t
            if minimum is not None and normalized/minimum > maximum:
                maximum = normalized/minimum
                witness = (min_clock, t)
            if minimum is None or normalized < minimum:
                minimum, min_clock = normalized, t
        rows.append(dict(case=label, clocks=len(tr), least_finite_K=str(maximum),
                         least_finite_K_float=float(maximum), witness=witness,
                         max_output_depth=max(ev.depth(r[2]) for r in tr),
                         all_future_bound_claimed=False))
    family = []
    for size in (6, 12, 24, 48, 96):
        length = 3*size-2
        family.append(dict(S=size, output_run=length,
                           required_K_lower=str(ratio**length),
                           lower_float=float(ratio**length)))
    # Positive reference alone is not the b/a > C6 absorption certificate.
    first = next(((d, size, ev.reset(d, F(1), size))
                  for d in range(13) for size in range(6, 13)
                  if ev.reset(d, F(1), size)[1] < 0), None)
    require(first is not None, 'positive-reference search produces a counterexample')
    start_delta, size, (delta, q, _) = first
    local = ev.local_positive_replay(ev.state_from_reference(start_delta, F(1)), size)
    require(local[:2] == ev.state_from_reference(delta, q), 'actual guard replay')
    require(q < 0, 'a positive reference can return negative outside certified criterion')
    return dict(rate=str(rate), uniform_late_K_for_restricted_grammar=6,
                renewal_h=h, resulting_D_bound=str(F(15*h+27, 4)),
                finite_comparisons=rows, unbounded_K_family=family,
                positive_reference_counterexample=dict(start_delta=start_delta, start_q=1,
                    size=size, next_delta=delta, next_q=str(q),
                    reachable_from_paid_A_claimed=False))


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'valuation':
        result = dict(valuation=valuation_tests(), bank=bank_tests(), controls=controls())
    elif mode == 'census':
        result = macro_census()
    else:
        result = growth_tests()
    (HERE/f'attack_{mode}.json').write_text(json.dumps(result, indent=2)+'\n')
    if mode == 'valuation':
        print(json.dumps(dict(valuation=[{k:v for k,v in row.items() if k not in ('n','m')}
                                        for row in result['valuation']],
                              bank=result['bank'], controls=result['controls']), indent=2))
    elif mode == 'census':
        print(json.dumps({k:v for k,v in result.items() if k != 'rows'}, indent=2))
    else:
        brief = dict(result)
        brief['finite_comparisons'] = [{k:v for k,v in r.items() if k != 'least_finite_K'}
                                      for r in result['finite_comparisons']]
        brief['unbounded_K_family'] = [{k:v for k,v in r.items() if k != 'required_K_lower'}
                                      for r in result['unbounded_K_family']]
        print(json.dumps(brief, indent=2))
