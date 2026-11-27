"""Exact actual-source joins and finite controls; no infinite supplier claim."""
from fractions import Fraction as F
from collections import Counter
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]


def require(ok, text):
    if not ok:
        raise RuntimeError(text)


def orbit(n, h, a=3, b=1):
    x, p = n, 0
    rows = [(x, p)]
    for _ in range(h):
        odd = x & 1
        p += odd
        x = (a*x+b)//2 if odd else x//2
        rows.append((x, p))
    return rows


def finite_orbit(n, a=3, b=1):
    seen, rows = set(), []
    x, p = n, 0
    while x not in seen:
        require(len(rows) < 10000, 'orbit did not terminate in the stated finite guard')
        seen.add(x)
        rows.append((x, p))
        odd = x & 1
        p += odd
        x = (a*x+b)//2 if odd else x//2
    return rows


def aff(word):
    p, c = 0, 0
    for t, bit in enumerate(word):
        if bit == '1':
            p += 1
            c = 3*c + 2**t
    return len(word), p, c


def realize(word, y):
    x = y
    for bit in word:
        require(x & 1 == int(bit), 'full word parity guard')
        x = (3*x+1)//2 if x & 1 else x//2
    return x


def one_run_candidates(x, height, a=3):
    """All words 1^j 0^i from positive y<=height reaching x, without enumerating y.

    For a=3, j<=floor(log2(height+1)); for a=5, the bound uses
    v2((a-2)y+1), and every returned word is replayed on its source.
    The broad i bound is derived from the corresponding all-odd height bound.
    """
    bound = height.numerator//height.denominator
    jmax = ((a-2)*bound+1).bit_length()-1
    result = []
    for j in range(jmax+1):
        # All-odd endpoint <= a^j * ((a-2)*bound+1) / ((a-2)*2^j).
        top = (a**j*((a-2)*bound+1)-2**j)//((a-2)*2**j)
        if top < x:
            continue
        imax = (top//x).bit_length()-1
        for i in range(imax+1):
            num = (a-2)*2**(j+i)*x + 2**j
            den = a**j
            if num % den:
                continue
            z = num//den - 1
            if z % (a-2):
                continue
            y = z//(a-2)
            if not 1 <= y <= bound:
                continue
            rows = orbit(y, j+i, a)
            bits = [v & 1 for v, _ in rows[:-1]]
            if bits != [1]*j+[0]*i or rows[-1][0] != x:
                continue
            result.append((y, j+i, j))
    return result


def run_checks():
    report = {}
    # Independent complete small-source generation checks the inverse formula.
    for a in (3, 5):
        brute = {}
        for y in range(1, 65):
            z, j = y, 0
            while True:
                z2, i = z, 0
                while True:
                    brute.setdefault(z2, set()).add((y, j+i, j))
                    if z2 & 1:
                        break
                    z2 //= 2
                    i += 1
                if z % 2 == 0:
                    break
                z = (a*z+1)//2
                j += 1
        for x in range(1, max(brute)+1):
            require(set(one_run_candidates(x, F(64), a)) == brute.get(x, set()),
                    f'complete one-run generator check at multiplier {a}, endpoint {x}')
    report['one_run_generator'] = 'complete agreement for all sources 1..64, multipliers 3 and 5'
    # A legal local shortening that loses the incoming conductor, followed
    # by an actual count-changing repair that changes the early head.
    require(realize('11001', 19) == realize('1001', 29) == realize('11', 7) == 17,
            'incoming-head example paths')
    require(aff('1001')[2]-4*aff('11')[2] == -9, 'local count-two shortening')
    require((aff('11001')[2]-4*aff('111')[2]) % 27 != 0, 'full count-three guard fails')
    require(F(2**3*17-aff('111')[2], 3**3) == F(13, 3), 'unchanged head is nonintegral')
    require(F(3**2, 2**2)/F(3**3, 2**5) == F(8, 3), 'early-head repair weighted gain')
    report['incoming_head'] = {'source': 19, 'endpoint': 17, 'local_source': 29,
                               'local_competitor': 7, 'unchanged_head_source': '13/3',
                               'count_changing_repair_source': 7, 'Theta': '8/3'}
    for k in range(1, 26, 2):
        n, y = 2**(k+1)-1, 2**k-1
        left, right = orbit(n, k+3)[-1], orbit(y, k+2)[-1]
        require(left == right == ((3**(k+1)-1)//4, k+1), 'Mersenne unequal-length identity')
    report['mersenne_identity'] = 'exact first tests at every odd k from 1 through 25'
    # The bound c<=x/y proves that only y<=floor(L_t) can improve.
    # Complete lower-source orbits certify *all inverse lengths*, not a search depth.
    rows = orbit(27, 59)
    lower = {y: finite_orbit(y) for y in range(1, 30)}
    first = None
    exact = []
    for t, (x, p) in enumerate(rows):
        A, Lt = F(3**p, 2**t), F(2**t*x, 3**p)
        require(Lt < 30, '27 prefix source-height bound')
        best, witness = A, (27, t, p)
        for y, ys in lower.items():
            for m, (z, q) in enumerate(ys):
                if z == x and F(3**q, 2**m) > best:
                    best, witness = F(3**q, 2**m), (y, m, q)
        if best > A and first is None:
            first = (t, x, *witness)
        exact.append((t, str(A), str(best), witness))
    require(first == (59, 23, 15, 1, 1), '27 first strict efficiency gain')
    require([rows[t][0] for t in (3, 4, 27)] == [31, 47, 251], '27 visits')
    require(all(F(3**rows[t][1], 2**t)>1 for t in (3, 4, 27)), 'visits have no empty-word gain')
    report['27'] = {'first_strict_gain': first, 'all_inverse_lengths_certified_through': 59,
                    'source_candidates': [1, 29], 'kappa_58': exact[58][2],
                    'L58': str(F(2**58*rows[58][0], 3**rows[58][1])),
                    'Theta59': str(F(3, 2)/F(3**rows[59][1], 2**59))}
    # Fresh-side sources on a nonrepeating main prefix: a source can enter
    # through at most one side branch. Complete source orbits are used here.
    target = {x: t for t, (x, _) in enumerate(rows)}
    require(len(target) == len(rows), 'nonrepeating 27 test prefix')
    fresh = {}
    for y in range(1, 65):
        ys = finite_orbit(y)
        first_hit = next(((h, z, q) for h, (z, q) in enumerate(ys) if z in target), None)
        if first_hit is None:
            continue
        h, z, q = first_hit
        t = target[z]
        if h == 0 or t == 0:
            continue  # an empty-word birth or an ancestor of the initial source
        require(ys[h-1][0] != rows[t-1][0], 'first hit comes through the side')
        theta = F(3**q, 2**h)/F(3**rows[t][1], 2**t)
        Lt = F(2**t*z, 3**rows[t][1])
        require(theta*y <= Lt, 'fresh-side physical-height bound')
        fresh.setdefault(t, []).append((y, str(theta)))
    flat = [y for vs in fresh.values() for y, _ in vs]
    require(len(flat) == len(set(flat)), 'fresh-side source disjointness')
    report['fresh_side_27'] = {'source_bound': 64, 'through_time': 59,
                               'first_entry_groups': fresh,
                               'nonempty_side_entries': len(fresh)}

    # First test of a new cross-branch comparison. Every candidate with clock
    # greater than one at 9232 starts below 9232. Complete their orbits;
    # repeated visits cannot improve the first clock on a positive +1 cycle.
    side = 9232
    side_best, side_witness = F(1), (side, 0, 0)
    for y in range(1, side+1):
        for h, (z, q) in enumerate(finite_orbit(y)):
            if z == side and F(3**q, 2**h) > side_best:
                side_best, side_witness = F(3**q, 2**h), (y, h, q)
    require(rows[44] == (3077, 32), 'side comparison source position')
    require(side_best == 1, 'exact kappa(9232)=1')
    main_best = F(3**32, 2**44)
    require(side_best < main_best/100, 'pointwise factor 1/100 fails')
    report['side_comparison'] = {'main_state': 3077, 'side_state': side,
                                 'kappa_main': str(main_best), 'kappa_side': str(side_best),
                                 'side_witness': side_witness,
                                 'ratio': str(side_best/main_best),
                                 'pointwise_factor_1_over_100': 'refuted',
                                 'arbitrary_positive_factor': 'not refuted by this finite test'}

    # Exact fair-word survival model, keeping its conditional ratio.
    def fair_count(H):
        counts = {0: 1}
        powers = [3**p for p in range(H+1)]
        for t in range(1, H+1):
            new = {}
            for p, count in counts.items():
                for q in (p, p+1):
                    if powers[q] > 2**t:
                        new[q] = new.get(q, 0)+count
            counts = new
        return sum(counts.values())
    fair_mu = F(115*fair_count(259), 2**28*fair_count(231))
    require(57>fair_mu and (57-fair_mu)**2>9*fair_mu, '115/57 conditional fair-model failure')
    report['fair_115_57'] = {'mu': str(fair_mu), 'constant_three': 'refuted'}

    # The required 39-symbol unequal-length witness, with full guard and actual parity.
    w = '110110110110110110110110101010110110101'
    v = '1111111111111111111101011000100100'
    n, y = 1065252552699, 33289142271
    N, O, Cw = aff(w)
    M, P, Cv = aff(v)
    x = realize(w, n)
    require(realize(v, y) == x == 1641776823974, '39-symbol full integer join')
    require(Cw-32*Cv == -27*3**25 and y == (n-27)//32, '39-symbol carry relation')
    A = F(3**O, 2**N)
    run_cands = one_run_candidates(x, F(x)/A)
    run_gains = [c for c in run_cands if F(3**c[2], 2**c[1])>A]
    report['39_symbols'] = {'source': n, 'competitor': y, 'endpoint': x,
                             'source_length': N, 'other_length': M, 'Theta': 32,
                             'one_run_candidates': run_cands, 'one_run_gains': run_gains}

    # First test of run-head supplier against all 39 reported high-join witnesses.
    late = []
    suffix_lengths, run_counts = Counter(), Counter()
    repaired_heads = 0
    for d in json.loads((HERE/'assets/unequal_join_witnesses.json').read_text()):
        m, t, y, h = (int(d[k]) for k in ('m', 'sigma', 'owner', 's'))
        x, p = orbit(m, t)[-1]
        z, q = orbit(y, h)[-1]
        require(x == z and p == int(d['O']) and q == int(d['P']), 'late witness replay')
        A = F(3**p, 2**t)
        require(F(3**q, 2**h)>A, 'reported weighted gain')
        bits = [z & 1 for z, _ in orbit(y, h)[:-1]]
        j = 0
        while j < h and bits[j] == 1:
            j += 1
        e = j
        while e < h and bits[e] == 0:
            e += 1
        suffix_lengths[h-e] += 1
        repaired_heads += bits == [1]*j + [0, 1]
        runs = int(bits[0] == 1) + sum(bits[k] == 1 and bits[k-1] == 0 for k in range(1, h))
        run_counts[runs] += 1
        cs = one_run_candidates(x, F(x)/A)
        gains = [c for c in cs if F(3**c[2], 2**c[1])>A]
        late.append({'n': m, 't': t, 'x': x, 'owner': y, 'owner_time': h,
                     'one_run_gains': gains})
    require(len(late) == 39, 'late-high test count')
    report['late_high'] = {'tested': len(late),
                           'repaired_one_even_heads': repaired_heads,
                           'covered_by_strict_one_run_gain': sum(bool(r['one_run_gains']) for r in late),
                           'owner_suffix_lengths_after_first_run': dict(sorted(suffix_lengths.items())),
                           'owner_odd_run_counts': dict(sorted(run_counts.items())),
                           'uncovered': [r for r in late if not r['one_run_gains']]}

    # Exact finite tightness control on 5x+1. This is *not* an infinite divergence claim.
    ys = {y: finite_orbit(y, 5) for y in range(1, 7)}
    lower_states = {z for vs in ys.values() for z, _ in vs}
    fiverows = orbit(7, 3000, 5)
    require(len({x for x, _ in fiverows}) == len(fiverows), 'finite 5-map prefix has no repeats')
    cap = F(9395, 1250)  # 7.516 exactly; L_H<cap<8, verified below.
    require(all(5**p > 2**t for t, (_, p) in enumerate(fiverows) if t), 'finite 5-map NE')
    require(all(x not in lower_states for x, _ in fiverows), 'no lower-source intersection')
    x, p = fiverows[-1]
    Lh = F(2**3000*x, 5**p)
    require(Lh < cap < 8, 'finite 5-map completion bound')
    # For any inverse candidate with c>A_t, y<L_t<8. All y<=6 are excluded
    # by their complete orbits; repeated visits from y=7 have smaller clock,
    # because every +1 positive cycle has multiplier strictly below one.
    highway = []
    for y in range(1, 8):
        z, j = y, 0
        highway.append(z)
        while z & 1:
            z = (5*z+1)//2
            j += 1
            highway.append(z)
        while z % 2 == 0:
            z //= 2
            highway.append(z)
    highway = sorted(set(highway))
    hits = [(t, x) for t, (x, _) in enumerate(fiverows) if x in highway]
    report['5map'] = {'horizon': 3000, 'all_inverse_lengths_tight': True,
                       'completion_at_horizon_less_than': str(cap),
                       'log2_endpoint_interval': [x.bit_length()-1, x.bit_length()],
                       'finite_one_run_highway': highway, 'highway_hits': hits}

    # Expanding periodic controls: validate their actual 2-adic truncations,
    # and the exact physical-height blowup at ternary block endpoints.
    controls = []
    for d in (2, 3, 4):
        a, b = 3**d-2**d, 3**d-2**(d+1)
        for j in (1, 2, 4, 8, 16):
            K, Q = (d+1)*j, d*j
            mod = 3**Q
            q = (-a*pow(b, -1, mod)) % mod
            physical = F(2**K*q, mod)
            if mod >= 2*a:
                require(physical >= F(2**K, 2*b), 'periodic physical-height lower bound')
            n = (-a*pow(b, -1, 2**K)) % (2**K)
            o = orbit(n, K)
            require(''.join(str(z&1) for z, _ in o[:-1]) == ('1'*d+'0')*j,
                    'actual binary truncation of periodic word')
            controls.append({'d': d, 'j': j, 'length': K, 'source': n,
                             'physical_height': str(physical)})
    report['periodic'] = controls
    return report
