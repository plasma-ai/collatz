"""Exact witnesses and finite controls accompanying the written proofs."""
import json
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path

from sympy import factorint, n_order

from literal import (check, phases, rank, primitive, canon, parity, carry,
                     exponent_word, shortcut_phases, code_for, height, fibre_key,
                     compositions, matching_words, S_m)
from constructors import (select_splice, select_paired, select_guard, select_code,
                          select_samples, select_circuits, select_blocks)

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def run_transfer():
    for w, r1, r0 in (((1, 2, 2), 9, 13), ((1, 1, 1, 4), 70, 93),
                       ((1, 2, 1, 2, 2), 25, 37)):
        row = check_pair(w, r1, r0)
        check(row['source_count_gcd'] == 1, 'coprime original totals')
    selective_expansion((1, 2, 2), 4, 4)
    selective_expansion((1, 2, 1, 2, 2), 12, 12)
    prime_powers()
    four_odd_example()
    five_control()
    for name, w, q, wanted in (
        ('selective7', (1, 1, 1, 1, 1, 6, 2), 6005, (1, 2, 2)),
        ('selective17', (1,)*13+(14, 1, 2, 2), 4165827133, (1, 2, 1, 2, 2)),
    ):
        result = select_guard(name, w, 3, 1, q)
        check(canon(wanted) in {tuple(x['word']) for x in result['lower']},
              'source-only guard selector finds the contraction')
    return 'full affine transfer, three coprime expansions, selective constructors and prime powers'


def sampling_failures():
    tests = (((1, 2, 2, 3), 2, 3, 1685, 175),
             ((1, 3), 3, 3, 481, 7),
             ((1, 2, 4), 2, 5, 253, 3),
             ((2, 3), 3, 5, 2449, 7))
    for w, r, m, qs, qt in tests:
        bits = parity(w)
        source = exponent_word(expanded(bits, r, r))
        sx, ty = phases(source, m), phases(w, m)
        check((sx[0].denominator, ty[0].denominator) == (qs, qt),
              'higher-moment denominator counterexample')
        lost = qt // gcd(qs, qt)
        forcing = (m**r-2**r)//(m-2)
        check(lost > 1 and any(forcing % p for p in factorint(lost)),
              'a lost prime is not a grouped-forcing factor')
        s = 0
        terms = []
        for j, e in enumerate(w):
            terms.append(m**(len(w)-1-j)*2**s)
            s += e
        check(carry(parity(source), m) == forcing*sum(t**r for t in terms),
              'all grouped forcing terms retained')
    for w, m, b, r, expected in (
        ((1, 1, 1, 2, 1, 1, 4), 3, -1, 2, 139),
        ((1, 1, 5), 5, 1, 3, 3),
        ((1, 1, 1, 3, 1, 3), 3, 59, 2, 5),
    ):
        z = parity(w)
        check(phases(w, m, b)[0].denominator == 1, 'actual ordinary control')
        if len(z) % r:
            extended = z*r
            target = tuple(extended[(r*i) % len(extended)] for i in range(len(z)))
        else:
            target = z[::r]
        ys = shortcut_phases(target, m, b)
        check(ys[0].denominator == expected, 'unguarded sampling loses ordinary admission')
    w, r = (1, 2, 2), 5
    source = exponent_word(expanded(parity(w), r, r))
    sx, ty = phases(source), phases(w)
    coeff = (3841102, -1, 12608468, -8405644)
    check(sum(c*x for c, x in zip(coeff, sx[:4])) == ty[0],
          'symmetric four-actual-phase formula')
    c, d = Fraction(3841105), Fraction(-4202820)
    first = c, d
    for i, (e, f) in enumerate(zip(source, w*r)):
        check(c*sx[i]+d == ty[i % len(w)], 'incident affine identity')
        c, d = c*Fraction(2**e, 2**f), (3*d+1-c)/2**f
    check((c, d) == first, 'coefficient seam')
    return 'four moment failures, three ordinary sampling failures and a closed guarded certificate'


def boundary_identities():
    retained_four_odd()
    pointwise_guard_failure()
    eight_deletion_exclusion()
    for m in (3, 5):
        for length in range(2, 9):
            for mask in range(1 << length):
                z = tuple((mask >> i) & 1 for i in range(length))
                for cut in range(1, length):
                    p, q = z[:cut], z[cut:]
                    dp = 2**len(p)-m**sum(p)
                    dq = 2**len(q)-m**sum(q)
                    delta = carry(q+p, m)-carry(p+q, m)
                    check(delta == dq*carry(p, m)-dp*carry(q, m),
                          'exact adjacent commutator identity')
    w = (1, 1, 3, 1, 1, 2, 1, 3)
    z = parity(w)
    cuts = (1, 2, 4, 6, 12, 13, 14)
    blocks = [tuple(z[i % len(z)] for i in range(s, t))
              for s, t in zip(cuts, cuts[1:])]
    original = sum(blocks, ())
    target = sum((blocks[j] for j in (1, 0, 2, 4, 3, 5)), ())
    d1 = 3**sum(sum(p) for p in blocks[2:]) * (
        carry(blocks[1]+blocks[0])-carry(blocks[0]+blocks[1]))
    d2 = 2**sum(map(len, blocks[:3])) * 3**sum(blocks[5]) * (
        carry(blocks[4]+blocks[3])-carry(blocks[3]+blocks[4]))
    check((d1, d2) == (1458, 8160), 'two exact weighted defects')
    check(carry(target)-carry(original) == d1+d2, 'disjoint additivity')
    check((d1 % 7, d2 % 7, (d1+d2) % 7) == (2, 5, 0), 'coupled native admission')
    v = exponent_word(target)
    check(rank(v) == (8, Fraction(4201, 233)) and rank(v) < rank(w),
          'primitive cyclic maximum decreases')
    check(shortcut_phases(target)[0] > shortcut_phases(original)[0],
          'a selected origin may increase')
    check(all(k % 101 for k in range(1, 8)) and 2**7 > 101,
          'subset-count pigeonhole counterexample')
    return 'four-boundary witnesses, exact disjoint defects and complete small deletion exclusion'


def finite_selectors():
    controls = json.loads((ASSETS / 'controls.json').read_text())
    for row in controls:
        args = row['name'], tuple(row['source']), row['m'], row['b'], row['qgoal']
        print('  finite constructors: ' + row['name'], flush=True)
        results = select_splice(*args), select_paired(*args), select_guard(*args)
        counts = [results[0]['lower_count'], len(results[1]['lower']), len(results[2]['lower'])]
        check(counts == row['lower_counts'], 'complete declared constructor counts: '+row['name'])
    return 'all one/two-arc, disjoint-pair and guarded-run controls, with full admission and original rank'


def height_rigidity():
    cells = total = 0
    for m in (3, 5):
        for k in range(2, 8):
            for a in range(k+1, 2*k+2):
                if gcd(k, a) != 1:
                    continue
                d = abs(2**a-m**k)
                if d <= 1:
                    continue
                j0 = pow(a, -1, k)
                i0 = (a*j0-1)//k
                necklaces = {canon(w) for w in compositions(a, k)}
                bound = (k-1)*(a-k)
                for q in {d, *factorint(d)}:
                    g = pow(2, i0, q)*pow(m, -j0, q) % q
                    check(pow(g, k, q) == pow(2, -1, q), 'height generator first identity')
                    check(pow(g, a, q) == pow(m, -1, q), 'height generator second identity')
                    order = int(n_order(g, q))
                    seen = {}
                    for w in necklaces:
                        h = height(w)
                        check(max(h)-min(h) <= bound, 'universal height span')
                        check((S_m(w, m)-m**(k-1)*sum(pow(g, x, q) for x in h)) % q == 0,
                              'height carry identity')
                        if order <= 2*bound:
                            continue
                        key = fibre_key(w, order)
                        check(key not in seen or seen[key] == w, 'high-order rigidity')
                        seen[key] = w
                        total += 1
                    if order > 2*bound:
                        cells += 1
    check((cells, total) == (59, 3441), 'declared high-order coverage')
    for w in ((1, 2, 3), (1, 1, 2, 2), (1, 3)*3):
        k, a = len(w), sum(w)
        d = abs(2**a-3**k)
        divisor = gcd(a, k)
        ap, kp = a//divisor, k//divisor
        j0 = pow(ap, -1, kp) if kp > 1 else 0
        i0 = (ap*j0-1)//kp
        g = pow(2, i0, d)*pow(3, -j0, d) % d
        zeta = pow(2, ap, d)*pow(3, -kp, d) % d
        s = total = 0
        for j, e in enumerate(w):
            total += pow(zeta, j0*s-i0*j, d)*pow(g, ap*j-kp*s, d)
            s += e
        check(pow(zeta, divisor, d) == 1 and (S_m(w, 3)-3**(k-1)*total) % d == 0,
              'noncoprime torsion retained')
    for k, a, expected in ((3, 5, 6), (5, 8, 18), (8, 13, 108)):
        residues = [a*j % k for j in range(k)]
        valid = 0
        for mask in range(1 << k):
            h = [r+k*((mask >> r) & 1) for r in residues]
            word = [(a+h[j]-h[(j+1) % k])//k for j in range(k)]
            valid += min(word) >= 1
        check(valid == expected, 'two-level heights still obey the positive path condition')
    return 'height identity with torsion, 59 high-order cells and two-level path restrictions'


def height_escape():
    for m, k, a, q, expected in (
        (3, 8, 13, 7, [1, 2, 12]), (3, 14, 23, 45641, [1, 1]),
        (3, 13, 17, 163, [1, 1]), (3, 7, 11, 139, [1]),
        (5, 3, 7, 3, [2]), (5, 2, 5, 7, [1]),
    ):
        j0 = pow(a, -1, k)
        i0 = (a*j0-1)//k
        g = pow(2, i0, q)*pow(m, -j0, q) % q
        order = int(n_order(g, q))
        words = {canon(exponent_word(z)) for z in matching_words(a, k, m, q)}
        groups = Counter(fibre_key(w, order) for w in words)
        check(sorted(groups.values()) == expected, 'declared complete admitted height fibres')
    source, target = (1, 1, 3, 1, 1, 2, 1, 3), (1, 2, 1, 2, 1, 2, 2, 2)
    a, b = Counter(x % 6 for x in height(source)), Counter(x % 6 for x in height(target))
    delta = [b[i]-a[i] for i in range(6)]
    check(delta == [0, 1, 1, 1, -1, -2], 'additive height escape vector')
    check(sum(c*pow(5, i, 7) for i, c in enumerate(delta)) % 7 == 0,
          'additive relation preserves full native carry')
    check(fibre_key(source, 6) != fibre_key(target, 6), 'escape changes height residue fibre')
    return 'complete six-cell height fibres and an admitted additive escape beyond permutations'


def adaptive_windows():
    for n in (1, 2, 3, 5, 6, 7):
        w = (1,)*(5*n-1)+(3*n+1,)
        v = (1, 2, 1, 2, 2)*n
        check(primitive(w) == w and S_m(w, 3) == 3**(5*n)-2**(5*n),
              'original primitive two-run family')
        check(phases(w)[0].denominator % 13 == 0, 'native denominator contains 13')
        check(rank(v) == (5, Fraction(557, 13)) and rank(v) < rank(w),
              'unrepeated source rank decreases')
        result = code_for(parity(w), parity(v))
        check(result is not None and result[0] == 5*n-1, 'exact least forward lookahead')
    controls = json.loads((ASSETS / 'controls.json').read_text())
    for row in controls:
        result = select_code(row['name'], tuple(row['source']), row['m'], row['b'],
                             row['qgoal'], row['code_cap'])
        successful = [r['width'] for r in result['rows'] if r['targets']]
        actual = successful[0] if successful else None
        check(actual == row['first_code_width'], 'complete finite code selection: '+row['name'])
    return 'unbounded-window family and exhaustive bounded source-only code controls'


def other_source_constructors():
    controls = {r['name']: r for r in json.loads((ASSETS / 'controls.json').read_text())}
    bounds = json.loads((ASSETS / 'experiment_bounds.json').read_text())
    for name, expected in bounds['controls'].items():
        row = controls[name]
        args = name, tuple(row['source']), row['m'], row['b'], row['qgoal']
        samples = select_samples(*args)
        check(len(samples['lower']) == expected['sampling_lower'], 'all cyclic strides: '+name)
        circuits = select_circuits(*args, bounds['prefix_support'], bounds['prefix_radius'])
        first = next((r['support'] for r in circuits['rows'] if r['lower']), None)
        check(first == expected['first_circuit_support'], 'bounded prefix circuits: '+name)
        blocks = select_blocks(*args, bounds['max_blocks'])
        check(blocks['lower_count'] == expected['block_lower'], 'three/four-block permutations: '+name)
    z = parity((1,)*12+(2, 3, 7))
    for stride, wanted in ((3, (1, 1, 1, 1, 4)), (9, (1, 2, 1, 2, 2))):
        target = tuple(z[(stride*j) % len(z)] for j in range(8))
        check(canon(exponent_word(target)) == canon(wanted), 'retained cyclic sample witness')
        check(shortcut_phases(target)[0].denominator == 13, 'large-prime cancellation')
    return 'complete cyclic strides, bounded prefix circuits and three/four-block permutations'

def affine(bits, m=3, b=1):
    a = Fraction(m ** sum(bits), 2 ** len(bits))
    c = Fraction(b * carry(bits, m), 2 ** len(bits))
    return (a, c)


def residue(x, d):
    return x.numerator * pow(x.denominator, -1, d) % d


def expanded(base, r1, r0):
    return tuple((bit for bit in base for _ in range(r1 if bit else r0)))


def check_pair(w, r1, r0):
    z = parity(w)
    k, a = (len(w), sum(w))
    d = 2 ** a - 3 ** k
    check(d > 1, 'positive target determinant')
    one_order = int(n_order(3 * pow(2, -1, d) % d, d))
    zero_order = int(n_order(2, d))
    check((r1 - 1) % one_order == 0 and (r0 - 1) % zero_order == 0, 'minimal run guards')
    zs = expanded(z, r1, r0)
    source = exponent_word(zs)
    ks, as_ = (len(source), sum(source))
    check(len(primitive(source)) == ks, 'original source primitive')
    check(ks == r1 * k and as_ == r1 * k + r0 * (a - k), 'unequal expansion counts')
    check(3 ** ks < 2 ** as_ < 4 ** ks, 'positive nontrivial source count domain')
    sa, sc = affine(zs)
    ta, tc = affine(z)
    check(residue(sa - ta, d) == residue(sc - tc, d) == 0, 'full affine monodromy congruence')
    ds = 2 ** as_ - 3 ** ks
    ns, nt = (carry(zs), carry(z))
    scale = pow(2, as_ - a, d)
    check(ds % d == 0 and (ns - scale * nt) % d == 0, 'all-prime determinant and forcing transfer')
    rows = []
    for b in (1, -1, 59):
        sx, ty = (phases(source, 3, b), phases(w, 3, b))
        check(sx[0].denominator % ty[0].denominator == 0, 'full conductor containment')
        check(rank(w, 3, b)[0] < rank(source, 3, b)[0], 'strict original primitive period descent')
        rows.append(dict(b=b, source_q=str(sx[0].denominator), target_q=ty[0].denominator, source_max=str(max(sx)), target_max=str(max(ty))))
    result = dict(base_word=w, r1=r1, r0=r0, one_order=one_order, zero_order=zero_order, target_counts=[k, a], source_counts=[ks, as_], source_count_gcd=gcd(ks, as_), source_word=source, target_D=d, source_D_digits=len(str(ds)), checks=rows)
    return result


def selective_expansion(w, added_one, added_zero):
    """Lengthen one single 1-run and one single 0-run, not every bit."""
    z = parity(w)
    d = 2 ** len(z) - 3 ** sum(z)
    check(d > 1, 'positive determinant')
    check(pow(3 * pow(2, -1, d) % d, added_one, d) == 1, 'selective one guard')
    check(pow(2, added_zero, d) == 1, 'selective zero guard')
    i1 = z.index(1)
    i0 = z.index(0)
    zs = tuple((c for i, bit in enumerate(z) for c in (bit,) * (1 + (added_one if i == i1 else added_zero if i == i0 else 0))))
    v = exponent_word(zs)
    ds = 2 ** len(zs) - 3 ** sum(zs)
    sa, sc = affine(zs)
    ta, tc = affine(z)
    check(residue(sa - ta, d) == residue(sc - tc, d) == 0, 'selective full congruence')
    check(ds > 0 and len(zs) < 2 * sum(zs), 'selective positive nontrivial counts')
    check(len(primitive(v)) == len(v), 'selective original primitive source')
    sx, ty = (phases(v), phases(w))
    check(sx[0].denominator % ty[0].denominator == 0, 'selective full conductor')
    check(rank(w) < rank(v), 'selective rank')
    result = dict(base_word=w, source_word=v, target_D=d, added_one=added_one, added_zero=added_zero, source_counts=[len(v), sum(v)], source_count_gcd=gcd(len(v), sum(v)), source_q=str(sx[0].denominator), target_q=ty[0].denominator)
    return result


def five_control():
    w = (1, 2, 4)
    z = parity(w)
    zs = tuple((c for bit in z for c in (bit,) * (6 if bit else 7)))
    source = exponent_word(zs)
    d = 2 ** len(z) - 5 ** sum(z)
    check(d == 3 and pow(5 * pow(2, -1, d), 5, d) == 1 and (pow(2, 6, d) == 1), 'naive guards hold')
    check(5 ** sum(zs) < 2 ** len(zs) < 6 ** sum(zs), 'positive five-map ordinary count band')
    sx, ty = (phases(source, 5), phases(w, 5))
    check(sx[0].denominator % ty[0].denominator != 0, 'linear-only transfer is false')
    result = dict(source=source, target=w, source_counts=[len(source), sum(source)], target_D=d, source_q=sx[0].denominator, target_q=ty[0].denominator, source_first=str(sx[0]), target_first=str(ty[0]))
    return result


def four_odd_example():
    source = (1, 1, 1, 1, 1, 6, 2)
    target = (1, 2, 2)
    xs, ys = (phases(source), phases(target))
    inds = (0, 4, 5, 6)
    coeff = (32, -45, 30, -24)
    check(sum((c * xs[i] for c, i in zip(coeff, inds))) / 5 == ys[0], 'four distinct actual odd phases')
    result = dict(source=source, target=target, source_phases=list(map(str, xs)), target_phases=list(map(str, ys)), indices=inds, coefficients=coeff, denominator=5)
    return result


def prime_powers():
    row = selective_expansion((1, 2, 2, 3), 180, 120)
    rows = []
    for b in (1, 5, 7, 25, 59, 175):
        sx = phases(tuple(row['source_word']), 3, b)
        ty = phases((1, 2, 2, 3), 3, b)
        check(sx[0].denominator % ty[0].denominator == 0, 'full 5^2 and partial forcing cancellation')
        rows.append(dict(b=b, source_q=str(sx[0].denominator), target_q=ty[0].denominator))
    return dict(expansion=row, prime_power_checks=rows)


def pointwise_guard_failure():
    w = (1, 3, 2, 1, 1, 2, 5, 1, 1, 4, 7)
    z = parity(w)
    xs = shortcut_phases(z, 3, 59)
    target = z[0:1] + z[3:12]
    d = 2 ** len(target) - 3 ** sum(target)
    defects = [xs[1] - xs[3], xs[12] - xs[0]]
    check(d == 295 and all((x.denominator == 1 and int(x) % d for x in defects)), 'separate point guards fail')
    weights = [3 ** sum(z[3:12]) * 2, 2 ** len(target)]
    coupled = sum((c * x for c, x in zip(weights, defects)))
    check((coupled / d).denominator == 1, 'coupled ordinary admission holds')
    ys = shortcut_phases(target, 3, 59)
    check(ys[0] == xs[0] + coupled / d, 'point defect root')
    return dict(source=w, kept_arcs=[[0, 1], [3, 12]], target_D=d, removed_phase_defects=list(map(str, defects)), weights=weights, coupled_defect=str(coupled), target_root=str(ys[0]))


def retained_four_odd():
    source = (1,) * 12 + (2, 3, 7)
    xs = phases(source)
    inds = (10, 11, 13, 14)
    coeff = (-507, 176, 72, 192)
    root = sum((c * xs[i] for c, i in zip(coeff, inds))) / 13
    check(root == Fraction(283, 13), 'retained four actual odd phase formula')
    middle = (81 * root + 73) / 32
    check(middle == Fraction(746, 13) and (3 * middle + 2) / 8 == root, 'both incident block equations')
    return dict(source=source, indices=inds, coefficients=coeff, denominator=13, phases=[str(xs[i]) for i in inds], target_word=[1, 1, 2, 2, 2], root=str(root), block_end=str(middle))


def eight_deletion_exclusion():
    tested = 0
    conductor233_cells = []
    for k in range(1, 8):
        for a in range(k, 14):
            d = 2 ** a - 3 ** k
            if d > 0 and d % 233 == 0:
                conductor233_cells.append([k, a, d])
    check(not conductor233_cells, 'no smaller-period conductor233 cell in the deletion box')
    for a in range(1, 14):
        for mask in range(1, 1 << a):
            bits = tuple((mask >> i & 1 for i in range(a)))
            k = sum(bits)
            if not 1 < k < 8:
                continue
            d = 2 ** a - 3 ** k
            if d <= 0:
                continue
            tested += 1
            n = carry(bits)
            q = d // gcd(d, n)
            if 233 % q:
                continue
            check(len(primitive(exponent_word(bits))) == 1, 'only trivial native returns in lower count box')
    return dict(source_word=[1, 1, 3, 1, 1, 2, 1, 3], target_K_upper=7, target_A_upper=13, tested_positive_binary_words=tested, conductor233_cells=conductor233_cells, nontrivial_native_targets=0)
