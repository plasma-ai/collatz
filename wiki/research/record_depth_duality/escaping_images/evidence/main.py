"""Exact escaping-image, ancestry, canonical-cylinder and unary-cover checks.

The default runs every retained finite test, including full forests through
the listed dyadic cut 2**24. No finite test proves uniform pressure or FAST.
"""

from collections import Counter
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json

from tools import Checker, evidence_parser
from util.common import native, predecessors, require
from util.forest import forest
from util.symbolic import imbalance, unary_component
from util.unary_cover import run as unary_cover
from util import dyadic_profiles, dyadic_gluing, dyadic_balance, flat_covers, unary_grafts


def canonical(quick):
    limit = 8 if quick else 12
    for a, c in ((3, 1), (3, -1), (5, 1)):
        count = 0
        for n in range(1, limit + 1):
            for source in range(1, 1 << n):
                x, reflected, k, correction = source, (1 << n) - source, 0, 0
                for j in range(n):
                    if x % 2:
                        k += 1
                        correction = a*correction+c*(1 << j)
                    x = native(x, a, c)
                    reflected = native(reflected, a, -c)
                require(0 < x < a**k)
                require(x + reflected == a**k)
                require((1 << n)*x == a**k*source+correction)
                require(x == correction * pow(1 << n, -1, a**k) % a**k)
                count += 1
        require(count == sum((1 << n)-1 for n in range(1, limit+1)))
        print(f'canonical reflection a={a}, c={c}: {count} sources')

    for n in range(1, (10 if quick else 16) + 1):
        fibers = Counter()
        images = set()
        for source in range(1 << n):
            x, k = source, 0
            for _ in range(n):
                k += x % 2
                x = native(x)
            correction = (1 << n)*x - 3**k*source
            require(0 <= correction <= 2**(n-k)*(3**k-2**k))
            fibers[k, x] += 1
            images.add(x)
        require(all(size <= 2**(n-k) for (k, _), size in fibers.items()))
        require(2**n * len(fibers) >= 3**n)
        require(2**n * (n+1) * len(images) >= 3**n)
    require(3**39 < 2**62 and 3**688 < 2**1100)
    cycle = [5, 7, 10]
    require([native(x, 3, -1) for x in cycle] == cycle[1:] + cycle[:1])
    print('complete period fiber bounds and exact matching-rate comparisons')


def independent_images(quick):
    levels = 0
    for a, c in ((3, 1), (3, -1), (5, 1)):
        for q in range(4, (7 if quick else 9) + 1):
            bound = 1 << q
            status, height, _, queue, ranks = forest(a, c, bound)
            escaping = set()
            # Independent classification: follow each original source afresh.
            for source in range(1, bound):
                seen, x = set(), source
                while x < bound and x not in seen:
                    seen.add(x)
                    x = native(x, a, c)
                if x >= bound:
                    escaping.add(source)
            require(escaping == {x for x in range(1, bound) if status[x] == 3})
            current = escaping
            for m, rank in enumerate(ranks):
                require(current == {x for x in queue if height[x] >= m})
                require(len(current) == rank)
                following = {native(x, a, c) for x in current if native(x, a, c) < bound}
                exits = sum(x % 2 and native(x, a, c) >= bound for x in current)
                collisions = sum(x % 2 and a*x+c in current for x in current)
                require(len(following) == len(current)-exits-collisions)
                require(following <= current)
                current = following
                levels += 1
    print(f'independent escape paths and explicit images: {levels} levels')


PLUS_PROFILES = {
    8: (118, 24), 10: (584, 52), 12: (2496, 77), 14: (6582, 45),
    16: (26945, 88), 18: (106059, 81), 20: (423768, 88),
    21: (851210, 99), 22: (1698232, 118),
    23: (3402304, 99), 24: (6814523, 153),
}


def pressure_profiles(quick):
    cases = [(3, 1, q) for q in PLUS_PROFILES if not quick or q <= 12]
    cases += [(a, c, q) for a, c in ((3, -1), (5, 1))
              for q in ((8, 12) if quick else (8, 12, 16))]
    for a, c, q in cases:
        _, height, _, _, ranks = forest(a, c, 1 << q)
        if (a, c) == (3, 1):
            require((ranks[0], len(ranks)-1) == PLUS_PROFILES[q])
        eligible = [m for m in range(len(ranks)-1) if ranks[m] > 4*q]
        ratio = max((Fraction(ranks[min(m+16, len(ranks)-1)], ranks[m])
                     for m in eligible), default=Fraction(0))
        require(ratio <= Fraction(3, 4), (a, c, q, ratio))
        if (a, c, q) == (3, 1, 12):
            require((height[911], height[2734]) == (73, 0))
            require((ranks[15], ranks[16]) == (139, 132))
        if (a, c, q) == (3, 1, 10):
            require((ranks[16], ranks[20]) == (43, 33))
        if (a, c, q) == (3, 1, 24):
            require((ranks[57], ranks[73]) == (2835, 869))
        print(f'full forest a={a}, c={c}, q={q}: N0={ranks[0]}, '
              f'empty={len(ranks)-1}, largest eligible ratio={ratio}')


def component_counterexample():
    bound, root = 2**24, 13721237
    require(native(root) == 20581856 >= bound)
    # Enumerate this entire component by every possible native predecessor.
    # This needs only 4185 vertices, not an ambient scan of 2**24 values.
    vertices, seen = [root], {root}
    for v in vertices:
        for u in predecessors(v, bound):
            require(u not in seen, ('unexpected cycle or duplicate', u))
            seen.add(u)
            vertices.append(u)
    height = {}
    for v in reversed(vertices):
        height[v] = max((1+height[u] for u in predecessors(v, bound)), default=0)
    require(len(vertices) == 4185 and height[root] == 152)
    current = set(vertices)
    for m in range(154):
        require(current == {v for v in vertices if height[v] >= m})
        if m == 57:
            require(len(current) == 97)
        if m == 73:
            require(len(current) == 80)
        current = {native(v) for v in current if native(v) < bound}
    require(97 > 4*24 and 4*80 > 3*97)
    path, x = [], 2754
    while x < 4096:
        require(x not in path)
        path.append(x)
        x = native(x)
    require(len(path) == 77 and x == 4616)
    require(77 > 4*12 and 4*(77-16) > 3*77)
    orbit, x = [], 27
    while x not in orbit:
        orbit.append(x)
        x = native(x)
    require(max(orbit) == 4616 < 8192 and orbit.index(4616) == 45)
    print('complete 4185-vertex component and 77-vertex subset counterexamples')


def families(quick):
    for n in range(1, (32 if quick else 256) + 1):
        imbalance(n)
    expected = {1: 6, 2: 5, 5: 10, 12: 15, 41: 46, 53: 58, 306: 314, 665: 676}
    for n, q in expected.items():
        if quick and n > 53:
            continue
        row = unary_component(n)
        require(row['q'] == q)
        require(row['root'] % 3 != 0)
        # Check the complete native graph, independently of the affine formulas.
        path = row['ancestor_path']
        for i, v in enumerate(path):
            require(predecessors(v, row['Y']) == (path[i+1:i+2]))
        print(f'complete unary component: height={n}, q={q}, size={n+1}')
    for a, c in ((3, -1), (5, 1)):
        for n in ((12, 53) if quick else (12, 53, 665)):
            row = unary_component(n, a, c)
            for i, v in enumerate(row['ancestor_path']):
                require(predecessors(v, row['Y'], a, c) == row['ancestor_path'][i+1:i+2])
            print(f'control unary component a={a}, c={c}: height={n}, q={row["q"]}')


def inverse_reserve(quick):
    limit = 511 if quick else 4095
    positions = 0
    for v in range(1, limit+1):
        if v % 3 == 0:
            continue
        path, x = [v], v
        while len(path) < 65:
            r = 1 if x % 3 == 2 else 2
            k = next(k for k in (r, r+2) if (2**k*x-1) % 9)
            require((2**k*x-1) % 3 == 0)
            block = [2**j*x for j in range(1, k)] + [(2**k*x-1)//3]
            for u in block:
                require(native(u) == path[-1])
                path.append(u)
            x = path[-1]
            require(x > 0 and x % 2 == 1 and x % 3 != 0)
        for m, u in enumerate(path[:65]):
            require(u**4 * 3**m < 81*v**4*16**m)
            positions += 1
    checked = 0
    for q in ((8, 10) if quick else (8, 10, 12, 16)):
        _, height, _, queue, _ = forest(3, 1, 1 << q)
        for v in queue:
            if v % 3 == 0:
                continue
            m = 0
            while 81*v**4*16**m < 2**(4*q)*3**m:
                require(height[v] >= m)
                checked += 1
                m += 1
    print(f'geometric reserve: {positions} inverse positions, {checked} eligible heights')


def covers(quick):
    for q in range(4, (9 if quick else 12) + 1):
        unary_cover(q, audit=True)
    expected = {16: (16, 7), 41: (49, 21), 53: (52, 29), 76: (72, 49),
                166: (164, 111), 306: (304, 205), 665: (660, 464)}
    for q, result in expected.items():
        if quick and q > 53:
            continue
        row = unary_cover(q)
        require((row['empty_at'], row['max_cylinders']) == result)
        print(f'unary root cover q={q}: first empty={result[0]}, largest cover={result[1]}')


def supporting_interfaces(quick):
    prefixes, runs = 0, 0
    for start in range(1, (511 if quick else 4095)+1):
        x, odd, even, pow5, pow8 = start, 0, 0, 1, 8
        run_source, run_length = None, 0
        seen = set()
        while x != 1:
            require(x not in seen, ('finite orbit unexpectedly repeated', start, x))
            seen.add(x)
            if x % 2:
                if run_source is None:
                    run_source = x+1
                run_length += 1
                require(run_source % (2**run_length) == 0)
                odd += 1
            else:
                if run_source is not None:
                    runs += 1
                    run_source, run_length = None, 0
                even += 1
                pow5 *= 5
                pow8 *= 8
            x = native(x)
            require(3*pow5*odd <= start.bit_length()*(pow8-5*pow5))
            prefixes += 1
    if not quick:
        require((prefixes, runs) == (205759, 50659))

    words = ['A', 'B']
    for quotient in (1, 2, 2, 3, 1, 5, 2):
        words.append(words[-1]*quotient+words[-2])
    require([len(words[n]) for n in range(4, 9)] == [12, 41, 53, 306, 665])

    def gap(word, d):
        for letter in word:
            if letter == 'A':
                require(d % 3 == 0)
                d = 2*d//3
            else:
                d = (4*d+1)//3
        return d

    for n, expected in [(4, [45322, 44712, 44110]),
                        (4, [90842733, 89620022, 88413770, 87223754, 86049754]),
                        (5, [90842733, 91890045]), (6, [90842733, 90653238])]:
        require(all(gap(words[n], x) == y for x, y in zip(expected, expected[1:])))
    for n in range(4, 9):
        word = words[n]*2
        delta = 3 if word[0] == 'A' else 2
        for j, letter in enumerate(word):
            if letter == 'A':
                require(delta == 3)
                residue, following = 0, 2
            else:
                require(delta == 2)
                following = 3 if j+1 < len(word) and word[j+1] == 'A' else 2
                residue = 0 if following == 3 else 2
            require(gap(letter, residue+delta)-gap(letter, residue) == following)
            delta = following

    source = 1980976057694848447
    x, t, records, seen = source, 0, [(0, source)], set()
    while x != 1:
        require(x not in seen)
        seen.add(x)
        x, t = native(x), t+1
        if x > records[-1][1]:
            records.append((t, x))
    require(records[-1] == (399, 32012333661096566765082938647132369010))
    y = records[-1][1]
    boundary = next((time, value) for i, (time, value) in enumerate(records[:-1])
                    if value**2 <= y < records[i+1][1]**2)
    require(boundary == (2, 4457196129813409007))
    require(isqrt(y) == 5657944296393926744)
    print(f'run budget: {prefixes} prefixes, {runs} odd runs; '
          'guarded transport and exact 397-step square-root cut')


def dyadic_comparisons(quick):
    gluing_rows=[]
    balance_rows=[]

    def observe(q,a,c,lower,upper):
        if ((a,c)==(3,1) and q in (12,16,24)) or ((a,c)!=(3,1) and q==10):
            gluing_rows.append(dyadic_gluing.run(q,a,c,lower,upper))
        if (a,c)==(3,1) and q in (12,16,20):
            balance_rows.append(dyadic_balance.run(q,lower,upper))

    rows=dyadic_profiles.run(3,1,12 if quick else 24,observe=observe)
    expected={12:(5,10,0,0),16:(18,31,2,2),20:(0,40,0,2),
              22:(3,43,0,2),23:(0,43,0,2),24:(81,124,22,24)}
    for row in rows:
        q=row['q']
        require(row['defects'][32]['sum']<=q)
        if q in expected:
            d16,d32=row['defects'][16],row['defects'][32]
            require((d16['delta'],d16['sum'],d32['delta'],d32['sum'])==expected[q])
    for a,c in ((3,-1),(5,1)):
        controls=dyadic_profiles.run(a,c,12,observe=observe)
        require(all(row['defects'][b]['delta']==0 for row in controls for b in (16,24,32,64)))
    for row in balance_rows:
        if row['q']==20:
            entry=next(v for v in row['checks'] if v['b']==16)
            require((entry['delta'],entry['maximum_component_positive_sum'],
                     entry['separate_component_maximum_sum'])==(0,305,521))
            require((entry['positive_sum_time'],entry['signed_sum_at_positive_peak'],
                     entry['absorbed_at_positive_peak'])==(14,-1082,2903))
    witness=flat_covers.dyadic_witness(12,16,28)
    require((witness['large_count'],witness['small_count'],witness['intersection'])==(33,28,26))
    require(witness['new_lower_vertices']==[911,1367,1822])
    require(set(witness['small_vertices'])-set(witness['large_vertices'])=={91,182})
    require(3**544<2**875)
    print(f'dyadic comparisons: {len(rows)} plus-three cuts, '
          f'{len(gluing_rows)} gluing checks, {len(balance_rows)} signed component checks')


def dyadic_certificates(quick):
    for j in range(1,(6 if quick else 12)+1):
        row=flat_covers.cylinder_family(j)
        require(row['distinct_words']==2**j)
    flat_covers.gap_domain_checks()
    payload=json.loads((Path(__file__).parent/'assets'/'retained_grafts.json').read_text())
    witnesses=payload['witnesses']
    require([row['n'] for row in witnesses]==[1,2,3,8,12,41,53,306,665])
    invalid=dict(witnesses[0])
    invalid['target_root']+=2
    try:
        unary_grafts.check(invalid)
    except ValueError:
        pass
    else:
        require(False,'invalid target-root residue was accepted')
    expected={12:(12,34),41:(42,114),53:(53,147),306:(307,801),665:(665,1728)}
    for row in witnesses:
        if quick and row['n']>53:
            continue
        unary_grafts.check(row)
        if row['n'] in expected:
            require((row['d'],row['q'])==expected[row['n']])
    print('flat-cover guarded family, native/gap distinction, and fixed graft witnesses')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checks = [
        ('canonical signed endpoints and image fiber bounds', lambda: canonical(args.quick)),
        ('independent native escape and ancestry algorithms', lambda: independent_images(args.quick)),
        ('finite maximal-image pressure profiles', lambda: pressure_profiles(args.quick)),
        ('full component and subset pressure counterexamples', component_counterexample),
        ('symbolic sibling and complete unary families', lambda: families(args.quick)),
        ('geometric native ancestry reserve', lambda: inverse_reserve(args.quick)),
        ('complete original-root unary interval covers', lambda: covers(args.quick)),
        ('run, small-displacement and power-cut interfaces', lambda: supporting_interfaces(args.quick)),
        ('dyadic gluing, deficits and signed component balance', lambda: dyadic_comparisons(args.quick)),
        ('flat word-cover and retained graft certificates', lambda: dyadic_certificates(args.quick)),
    ]
    for name, test in checks:
        try:
            test()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
