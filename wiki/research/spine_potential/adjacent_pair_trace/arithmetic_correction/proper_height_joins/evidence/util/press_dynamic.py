"""Exact dynamic-length centre templates and ordinary mixed-clock cylinders."""
from fractions import Fraction
import json
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parents[1] / 'output'
OUTPUT_DIR.mkdir(exist_ok=True)


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def v2(n):
    need(n > 0, 'positive valuation input')
    return (n & -n).bit_length()-1


def height(n):
    d = v2(n+1)
    return (1 << d)*((n+1) >> d)**9


def trace(n):
    states, bits, seen = [], [], set()
    while n not in seen:
        need(len(states) < 30000, 'unresolved finite trace')
        states.append(n)
        seen.add(n)
        b = n % 2
        bits.append(str(b))
        n = (3*n+1)//2 if b else n//2
    need(n in (1, 2), 'unclassified finite cycle')
    return states, ''.join(bits)


def affine(w):
    p, C = 0, 0
    for i, bit in enumerate(w):
        if bit == '1':
            C = 3*C+(1 << i)
            p += 1
    return p, C


def decode(C, p, length):
    """Unique possible increasing odd positions for the exact carry C."""
    original = C
    positions = []
    for r in range(p-1, -1, -1):
        if C <= 0:
            return None
        i = v2(C)
        if i >= length or (positions and i <= positions[-1]):
            return None
        positions.append(i)
        C -= 3**r * (1 << i)
    if C:
        return None
    word = ''.join('1' if i in positions else '0' for i in range(length))
    need(affine(word) == (p, original), 'carry decoding')
    return word


def centre_heads(u, D=None):
    p0, C0 = affine(u)
    N = C0-3**p0
    hits = []
    for p in range(p0+1, len(u)+1):
        c = p-p0
        if D is not None and c >= D:
            continue
        C = N+3**p
        w = decode(C, p, len(u))
        if w is not None:
            hits.append({'c': c, 'v': w})
    return hits


# Exact matched-centre templates at the first odd state after the LTE reset.
# These are symbolic formulas for arbitrary D with v2(D+1)=k; enormous
# Mersenne integers are not instantiated in this loop.
first_reset = []
for k in range(2, 257):
    u = '01'+'0'*k+'1'
    heads = centre_heads(u)
    if heads:
        first_reset.append({'k': k, 'u': u, 'heads': heads})


# Complete convergence traces of the finite list of Mersennes.  The invariant
# is necessary and sufficient for a homogeneous-centre join to an earlier
# Mersenne, with any word lengths and any later traversals of the 1/2 cycle.
traces, invariants, first_same = {}, {}, {}
new_minima = []
for D in range(1, 1025):
    n = (1 << D)-1
    states, w = trace(n)
    if D in (3, 7, 15, 31, 63, 127, 997):
        traces[D] = (states, w)
    t = states.index(1)
    I = t-2*w[:t].count('1')-D
    invariants[D] = I
    first_same[D] = next((E for E in range(1, D) if invariants[E] == I), None)
    need(5*I+2*D < 1200, 'finite test of qualified reciprocal-bound consequence')
    if not new_minima or I < new_minima[-1]['I']:
        new_minima.append({'D': D, 'I': I, 'first_one_time': t,
                           'first_one_odds': w[:t].count('1')})

# Qualified fixed-anchor classification.  The analytic L6000 consequence is
# 2D < 1200-5I_E for every homogeneous join to a known convergent base E.
# Every D in those finite domains is covered by the fresh traces above.
need(2*59**40 > 60**40, 'K<480 exact rational check')
need(3**5 < 2**8 and 121 < 128, 'elementary constants in I bound')
anchor_classes = []
for E in (1, 3, 5, 7, 15, 31, 63):
    twice_bound = 1200-5*invariants[E]
    need(twice_bound <= 2*1024, 'finite anchor domain completely traced')
    members = [D for D in invariants if invariants[D] == invariants[E]]
    need(all(2*D < twice_bound for D in members), 'anchor class cutoff')
    anchor_classes.append({'E': E, 'I': invariants[E],
                            'strict_bound_on_twice_D': twice_bound,
                            'all_class_members': members})

rows = []
for D in (3, 7, 15, 31, 63, 127):
    states, w = traces[D]
    first = None
    # Complete among the homogeneous pair templates at each stated horizon.
    # This stops at the first such template, or after the first visit to 1.
    for L in range(1, len(w)-D+1):
        heads = centre_heads(w[D:D+L], D)
        if heads:
            first = {'post_burst_length': L, 'u': w[D:D+L], 'heads': heads}
            break
    rows.append({'D': D, 'I': invariants[D], 'first_earlier_same_I': first_same[D],
                 'first_template': first})


# A real mixed-clock donor at D=15, from the separate complete J census.
# Keep both valuations fixed by choosing a sufficiently fine ordinary binary
# cylinder.  Its leading factor is checked rather than inferred from one point.
prior = json.loads((OUTPUT_DIR / 'press_templates.json').read_text())
r = next(r for r in prior['mersenne_rows'] if r['D'] == 15)
n0, m0, w, v = r['n'], r['donor'], r['original_word'], r['donor_word']
p, Cw = affine(w)
q, Cv = affine(v)
t, s = len(w), len(v)
a = Fraction(3**p, 1 << t)/Fraction(3**q, 1 << s)
dn, dm = v2(n0+1), v2(m0+1)
leading_price = a**9 * (1 << (8*(dn-dm)))
need(height(m0) < height(n0), 'pointwise original J payment')
# In this witness p>=q. A dyadic cylinder therefore clears the full donor
# denominator without any extra ternary selection.
need(p >= q, 'mixed family requires additional ternary conductor')
K = max(t, dn+1, t-s+dm+1)
step_n = 1 << K
step_m = a*step_n
need(step_m.denominator == 1, 'full mixed cylinder integrality')
step_m = step_m.numerator
need(step_m % (1 << (dm+1)) == 0, 'donor valuation preserved')
need(leading_price < 1, 'mixed cylinder leading price is not paid')
cylinder = {'n0': n0, 'm0': m0, 't': t, 's': s, 'p': p, 'q': q,
            'input_d': dn, 'donor_d': dm, 'step_n': step_n, 'step_m': step_m,
            'slope': str(a), 'leading_J_ratio': str(leading_price),
            'point_J_ratio': str(Fraction(height(m0), height(n0))),
            'w': w, 'v': v, 'samples': []}
for j in (0, 1, 2, 127, (1 << 60)+1):
    n, m = n0+step_n*j, m0+step_m*j
    need((3**p*n+Cw)*(1 << s) == (3**q*m+Cv)*(1 << t), 'affine join')
    need((3**p*n+Cw) % (1 << t) == 0, 'original word is literal')
    need((3**q*m+Cv) % (1 << s) == 0, 'donor word is literal')
    need(v2(n+1) == dn and v2(m+1) == dm, 'full cylinder valuations')
    need(height(m) < height(n), 'full mixed cylinder original budget')
    cylinder['samples'].append({'j': j, 'n': n, 'm': m,
                                'J_ratio': str(Fraction(height(m), height(n)))})

need(p != q, 'this example must escape the pure dyadic centre condition')

# The k=5 repair is a uniform odd-part cell, not only a Mersenne identity.
odd_part_cells = []
u, v = '01000001', '01011100'
for D in (3, 4, 7, 15, 31, 63, 127, 4096):
    residue = (-125*pow(3, -D-2, 256)) % 256
    need(residue % 2 == 1, 'odd cofactor cell')
    for ell in (0, 1, 19):
        b = residue+256*ell
        n, m = (1 << D)*b-1, (1 << (D-2))*b-1
        y = (3**(D+2)*b+125)//256
        need(256*y == 3**(D+2)*b+125, 'full endpoint integrality')
        # Initial odd runs are literal by the odd cofactor; the suffixes are
        # forced by their integral endpoints.  Check the affine suffixes too.
        need((9*(3**D*b-1)+134)//256 == y, 'original suffix endpoint')
        need((81*(3**(D-2)*b-1)+206)//256 == y, 'donor suffix endpoint')
        need(height(m)*4 == height(n), 'uniform odd-part original budget')
        odd_part_cells.append({'D': D, 'cofactor': b, 'q_mod_256': residue})

# First test of an unbounded mixed-word generator on a new invariant class.
# This is a finite verified trace, not a proof the generator always halts.
D = 997
states, w = traces[D]
t = states.index(1)
w = w[:t]
p = w.count('1')
need(first_same[D] is None, 'fresh invariant class for the generator test')
need(2*3**p < 1 << (t+2-D), 'whole-cylinder slope price')
powers = {'D': D, 't': t, 'p': p, 'word': w, 'input_step_power_two': t+2,
          'donor_step': {'power_two': 2, 'power_three': p},
          'point_J_ratio_power_two': 1-D, 'sample_bit_lengths': []}
pw, Cw = affine(w)
need(pw == p, 'generator affine odd count')
for r in (0, 1, 7):
    n = (1 << D)-1+(1 << (t+2))*r
    m = 1+4*3**p*r
    need(3**p*n+Cw == (1 << t)*m, 'new-class literal endpoint')
    need(v2(n+1) == D and v2(m+1) == 1, 'new-class shifted valuations')
    need(height(m)*(1 << (D-1)) <= height(n), 'new-class original height')
    powers['sample_bit_lengths'].append({'r': r, 'n_bits': n.bit_length(),
                                         'm_bits': m.bit_length()})

report = {'first_reset': first_reset, 'invariant_rows': rows,
          'first_same_invariant': first_same, 'invariants': invariants,
          'new_minima': new_minima,
          'anchor_classes': anchor_classes, 'new_class_cylinder': powers,
          'mixed_cylinder_15': cylinder, 'odd_part_cells': odd_part_cells}
(OUTPUT_DIR / 'press_dynamic.json').write_text(json.dumps(report, indent=2)+'\n')
print(json.dumps({'first_reset_k': [r['k'] for r in first_reset],
                  'invariant_rows': rows,
                  'new_minimum_count': len(new_minima),
                  'last_new_minima': new_minima[-5:],
                  'anchor_classes': anchor_classes,
                  'new_class_cylinder': {key: value for key, value in powers.items()
                                          if key != 'word'},
                  'mixed_cylinder_15': {k: value for k, value in cylinder.items()
                                        if k not in ('w', 'v', 'samples')}}, indent=2))
