"""Bounded certificate-model diagnostics; no symbolic production.

Run from the repository root with ``uv run --no-sync python <this file>``.
Rebuilds the shared L369 constants, walks 332 retained starts to their first
DIP/BUDGET certificate, and compares two necessary resolution bounds.
It analyzes the two existing manifests algebraically, without walking the
581384 h=54 starts, and checks seven finite-continuation witnesses plus the
two-point DIP endpoint control. Thus there are 341 direct-start evaluations,
each bounded by 3000 odd steps. Expected runtime: a few seconds.
Additional band-population and imposed-root diagnostics use only exact
floor counts and a retained nine-member support; they add no orbit walks.

``--control ignore-endpoint`` deliberately uses the smallest BUDGET endpoint
in the grouping diagnostic; the documented failed-group counts must detect
this defect and the run must exit 1. No new cover or larger slice is produced.
"""

from __future__ import annotations

import gzip
import hashlib
import importlib.util
import json
import os
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
BASE = ROOT / 'collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence'
PINS = {
    'util/corner_kernel.py': '7dc9324029f71ab0f32f863878fa8bd7b96a94654104f7c067984457a8d9162b',
    'bounded_scanner/assets/case_2e50.tsv.gz': '3583b339cc91abb7037578c5707259a93245e17b7679067b7112d23534680675',
    'symbolic_certificates/assets/producer_2e50.json': '5e521fda4d6811375989004a781bb3239b8f53beb43b084fcc97b7382efd36e5',
    'symbolic_certificates/assets/producer_2e54.json': 'a1f416a90f086dad663cc3f92f0d3e9517a94abc56b4278f1f6c175af2e29100',
}
Q = 1 << 100
CAP = 3000
DIRECT_CAP = 100000
STARTED = time.monotonic()
WALKS = 0
MAX_DEPTH = 0


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def v2(n):
    require(n > 0, 'valuation of a nonpositive integer')
    return (n & -n).bit_length() - 1


def least_exponent(a, b):
    """Least integer e>=1 with a*2**e>b, where a>0."""
    require(a > 0, 'nonpositive threshold coefficient')
    return max(1, max(0, b // a).bit_length())


def prefix_state(word):
    c = r = w = 0
    for j, a in enumerate(word, 1):
        require(isinstance(a, int) and a >= 1, 'invalid letter')
        r = 3*r + (1 << c)
        c += a
        w = 3*w + (1 << c) - (1 << j)
    return c, r, w


def terminal_thresholds(x, n, c, r_next, w_previous, t):
    ed = least_exponent(x << c, 3**n*x + r_next)
    coefficient = (3*Q-2)*(1 << c)*t
    rhs = 3**(n+1)*Q*((x << 220)-t)
    rhs -= (3*Q*w_previous-(3*Q-2)*(1 << n))*t
    return ed, least_exponent(coefficient, rhs)


def terminal_test(x, prefix, e, t):
    c, r, w = prefix_state(prefix)
    n = len(prefix)+1
    r_next = 3*r+(1 << c)
    qw = 3*Q*w+(3*Q-2)*((1 << (c+e))-(1 << n))
    den = 3**(n+1)*Q
    dip = ((1 << (c+e))-3**n)*x > r_next
    budget = qw*t > den*((x << 220)-t)
    cutoff = -(-((qw+den)*t)//(den*(1 << 220)))-1
    return dip, budget, cutoff


def walk(x, t, *, depth=None):
    """Actual odd orbit; optionally continue beyond its first firing."""
    global WALKS, MAX_DEPTH
    WALKS += 1
    require(WALKS <= DIRECT_CAP, 'direct-start limit')
    require(depth is None or 1 <= depth <= CAP, 'depth limit')
    y, c, r, w = x, 0, 0, 0
    word = []
    first = None
    for n in range(1, (depth or CAP)+1):
        require(time.monotonic()-STARTED < 60, 'sixty-second probe limit')
        numerator = 3*y+1
        a = v2(numerator)
        yn = numerator >> a
        rn = 3*r+(1 << c)
        cn = c+a
        wn = 3*w+(1 << cn)-(1 << n)
        dip = yn < x
        budget = (wn*Q+((1 << (cn-n))-1)*(Q-1)*(1 << (n+1)))*t > 3**(n+1)*Q*((x << 220)-t)
        ed, eb = terminal_thresholds(x, n, c, rn, w, t)
        require(dip == (a >= ed) and budget == (a >= eb), 'threshold/direct-walk disagreement')
        word.append(a)
        if first is None and (dip or budget):
            first = {'x': x, 'n': n, 'kind': 'D' if dip else 'B',
                     'word': tuple(word), 'b_word': cn+1,
                     'b_tail': c+min(ed, eb), 'e_min': min(ed, eb)}
            require(min(ed, eb) <= a, 'tail omits its member')
        y, c, r, w = yn, cn, rn, wn
        MAX_DEPTH = max(MAX_DEPTH, n)
        if depth is None and first is not None:
            return first
    if depth is not None:
        return {'first': first, 'word': tuple(word), 'y': y, 'budget': budget, 'dip': dip}
    raise ArithmeticError('unresolved start at depth cap')


def graph_summary(rows, key):
    adjacent = [set() for _ in rows]
    for i, a in enumerate(rows):
        for j in range(i):
            b = rows[j]
            if (a['x']-b['x']) % (1 << max(a[key], b[key])) == 0:
                adjacent[i].add(j)
                adjacent[j].add(i)
    seen, components = set(), []
    for i in range(len(rows)):
        if i in seen:
            continue
        pending, component = [i], []
        seen.add(i)
        while pending:
            j = pending.pop()
            component.append(j)
            for k in adjacent[j]-seen:
                seen.add(k)
                pending.append(k)
        components.append(component)
    # A remaining vertex with maximal b has a clique as its closed
    # neighborhood: every neighbor agrees with it modulo 2**b, and has
    # threshold at most b. Removing these neighborhoods gives both a
    # clique partition and one equally large independent vertex set.
    # These are witnesses about the necessary-compatibility graph only,
    # not a produced family of orbit certificates.
    remaining = set(range(len(rows)))
    selected = []
    while remaining:
        i = max(remaining, key=lambda j: (rows[j][key], rows[j]['x']))
        clique = (adjacent[i] | {i}) & remaining
        require(all((clique-{j}) <= adjacent[j] for j in clique), 'neighborhood not a clique')
        selected.append(i)
        remaining -= clique
    require(all(not (set(selected)-{i}) & adjacent[i] for i in selected), 'selected vertices not independent')
    return {'components': len(components), 'isolated': sum(not a for a in adjacent),
            'width_singletons': sum(r[key] >= 50 for r in rows),
            'edges': sum(map(len, adjacent))//2,
            'independent_vertices': len(selected),
            'all_components_cliques': all(all(len(adjacent[i]) == len(c)-1 for i in c) for c in components)}


def group_diagnostic(h, t, ignore_endpoint):
    manifest = json.loads((BASE / f'symbolic_certificates/assets/producer_2e{h}.json').read_text())
    objects = manifest['dip']+manifest['budget']
    groups = defaultdict(list)
    for o in objects:
        a, modulus = int(o['a']), 1 << int(o['m'])
        lo, hi = int(o['lower_exclusive']), int(o['upper_inclusive'])
        count = (hi-a)//modulus-(lo-a)//modulus
        require(count == int(o['occupancy']) and count > 0, 'object occupancy')
        xmin = a+((lo-a)//modulus+1)*modulus
        xmax = a+((hi-a)//modulus)*modulus
        groups[tuple(o['word'][:-1])].append((o['word'][-1], count, xmin, xmax))
    bad = 0
    for prefix, members in groups.items():
        e = min(m[0] for m in members)
        xmin, xmax = min(m[2] for m in members), max(m[3] for m in members)
        dip = terminal_test(xmin, prefix, e, t)[0]
        budget = terminal_test(xmin if ignore_endpoint else xmax, prefix, e, t)[1]
        bad += not (dip or budget)
    return {'objects': len(objects), 'occupancy': sum(int(o['occupancy']) for o in objects),
            'object_singletons': sum(int(o['occupancy']) == 1 for o in objects),
            'prefix_groups': len(groups),
            'group_singletons': sum(sum(m[1] for m in g) == 1 for g in groups.values()),
            'failed_whole_group_tails': bad}


def band_geometry(ck, lo, hi, f):
    """Check the reported band counts by floor formulas, with no starts."""
    edges = ck.certified_edges(lo, hi, 200, 84)
    result = {}
    for h in (50, 54, 58, 60):
        counts = {r: ck.count_congruent(max(edges[r+1], f),
                                      min(edges[r], f+(1 << h)), 1 << (r+1))
                  for r in range(1, 200)}
        occupied = [r for r, n in counts.items() if n]
        first = occupied[0]
        result[h] = (sum(counts.values()), first, occupied[-1],
                     counts[first], counts[first+1])
    intervals = {}
    for r in (22, 23):
        l, u = max(edges[r+1], f), min(edges[r], f+(1 << 60))
        intervals[r] = ((l+1)//(1 << (r+1))+1, (u+1)//(1 << (r+1)))
    return result, intervals


def normalized_budget(word):
    c, _, w = prefix_state(word)
    n = len(word)
    require(1 <= n <= CAP, 'formal-prefix depth')
    return Fraction(Q*w+((1 << (c-n))-1)*(Q-1)*(1 << (n+1)), 3**(n+1)*Q)


def root_refinement_example(starts, t):
    """Check an existing support, not a newly produced split family."""
    data = json.loads((BASE / 'symbolic_certificates/assets/producer_2e50.json').read_text())
    found = [o for o in data['budget'] if int(o['a']) == 4398046511103 and o['m'] == 46]
    require(len(found) == 1, 'named retained BUDGET object')
    o = found[0]
    a, m = int(o['a']), o['m']
    l, u = int(o['lower_exclusive']), int(o['upper_inclusive'])
    word = tuple(o['word'])
    require(word == (1,)*41+(4,) and (l, u) ==
            (11235002142678805241926, 11235002816992928099925), 'named support inputs')
    c = r = 0
    for j, letter in enumerate(word, 1):
        r = 3*r+(1 << c)
        c += letter
        require(m >= c+1 and (3**j*a+r) % (1 << (c+1)) == (1 << c), 'forced word congruence')
    jmin, jmax = (l-a)//(1 << m)+1, (u-a)//(1 << m)
    require((jmin, jmax) == (159658984, 159658992), 'nine consecutive phase indices')
    require(int(o['occupancy']) == 9 and all(a+(j << m) in starts
            for j in range(jmin, jmax+1)), 'all support members are retained candidates')
    require(terminal_test(a+(jmax << m), word[:-1], word[-1], t)[1], 'whole-support BUDGET')
    return [(jmax-b)//8-(jmin-1-b)//8 for b in range(8)]


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--control', choices=['ignore-endpoint'])
    args = parser.parse_args()
    check = Checker()
    require(all(hashlib.sha256((BASE/p).read_bytes()).hexdigest() == sha for p, sha in PINS.items()), 'retained input identity changed')
    check.check('retained inputs match their exact identities', True)
    spec = importlib.util.spec_from_file_location('corner_kernel', BASE / 'util/corner_kernel.py')
    ck = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ck)
    lo, hi, _, _ = ck.t_sandwich()
    f, t = lo >> 400, lo >> 180
    require(f == hi >> 400 and t == hi >> 180, 'floor sandwich not separated')
    check.check('numerical and proper-prefix guards', f == 11235001691093021257301 and CAP <= ck.K-172)
    with gzip.open(BASE / 'bounded_scanner/assets/case_2e50.tsv.gz', 'rt') as stream:
        require(stream.readline().rstrip().split('\t') == ['L369_CERT_V1', '50', '3000', str(f), str(t)], 'witness header')
        records = [line.rstrip().split('\t') for line in stream]
    require(len(records) == 332, 'unexpected witness population')
    starts = [f+int(row[0]) for row in records]
    require(starts == sorted(set(starts)), 'duplicate or unordered witnesses')
    # This generator is used only on the fixed 332-candidate slice.
    candidates = []
    for x in ck.slice_candidates(lo, f, f+(1 << 50)):
        require(len(candidates) < 332, 'candidate partition exceeds its fixed bound')
        candidates.append(x)
    check.check('all 332 starts equal the exact PINCH complement', starts == sorted(candidates))
    rows = [walk(x, t) for x in starts]
    check.check('first firings match every retained witness', all((r['kind'], r['n']) == (a[1], int(a[2])) for r, a in zip(rows, records)) and max(r['n'] for r in rows) == 67)
    word = graph_summary(rows, 'b_word')
    tail = graph_summary(rows, 'b_tail')
    check.check('fixed-word compatibility bound', word == {'components': 148, 'isolated': 107, 'width_singletons': 79, 'edges': 1000, 'independent_vertices': 153, 'all_components_cliques': False})
    check.check('terminal-tail compatibility bound', tail == {'components': 78, 'isolated': 59, 'width_singletons': 46, 'edges': 3197, 'independent_vertices': 96, 'all_components_cliques': False})
    savings = dict(sorted(Counter(r['b_word']-r['b_tail'] for r in rows).items()))
    check.check('terminal-threshold bit savings', savings == {1: 169, 2: 78, 3: 41, 4: 22, 5: 10, 6: 9, 7: 2, 12: 1})
    summaries = {}
    expected = {
        50: (161, 332, 117, 84, 56, 16),
        54: (37027, 581384, 28817, 18802, 14626, 3266),
    }
    for h in (50, 54):
        summaries[h] = group_diagnostic(h, t, args.control == 'ignore-endpoint')
        check.check(f'h={h} static grouping and endpoint obstruction', tuple(summaries[h].values()) == expected[h])
    by_x = {r['x']: r for r in rows}
    low, high = 11235002389877749710847, 11235002776905842687999
    prefix = (1,)*41+(2,)
    check.check('named two-start words', by_x[low]['word'] == prefix+(2,) and by_x[high]['word'] == prefix+(3,))
    ld, lb, cutoff = terminal_test(low, prefix, 2, t)
    hd, hb, _ = terminal_test(high, prefix, 2, t)
    check.check('one proposed tail fails at its higher member', not ld and not hd and lb and not hb and low <= cutoff < high and cutoff == 11235002744793183888093)
    check.check('pair violates necessary tail compatibility', high-low == 11*(1 << 45) and (by_x[low]['b_tail'], by_x[high]['b_tail']) == (45, 46))
    a, modulus = 105553116266495, 1 << 47
    left, right = 11235001824896216512005, f+(1 << 50)
    first = a+((left-a)//modulus+1)*modulus
    points = list(range(first, right+1, modulus))
    require(len(points) == 7 and all(x in by_x for x in points), 'finite continuation support')
    future = [walk(x, t, depth=48) for x in points]
    formal_word = (1,)*44+(3,)+(1,)*3
    check.check('all seven actual continuations fire at depth 48', all(r['budget'] and r['word'][:44] == (1,)*44 and r['word'][44] >= 3 for r in future)
                and [r['first']['n'] for r in future] == [45, 45, 48, 45, 46, 45, 47])
    check.check('formal all-ones continuation is absent and inconclusive', all(r['word'] != formal_word for r in future) and not terminal_test(points[-1], (1,)*44, 3, t)[1] and not terminal_test(points[-1], formal_word[:-1], 1, t)[1])
    positive_control = [walk(x, t, depth=1) for x in (1, 9)]
    check.check('DIP needs its smallest member', all(r['word'] == (2,) for r in positive_control) and [r['y'] for r in positive_control] == [1, 7] and [r['dip'] for r in positive_control] == [False, True])
    phases = range(100, 104)
    period = 1 << 16
    occupancy = sum((103-a)//period-(99-a)//period for a in phases)
    mass = Fraction(4, period)
    check.check('small Haar mass permits every finite member', occupancy == 4 and 4*mass == Fraction(1, 4096) and 4-4*mass < 4)
    bands, intervals = band_geometry(ck, lo, hi, f)
    check.check('static band populations and dominant phase intervals', bands == {
        50: (332, 39, 46, 100, 154),
        54: (581384, 32, 46, 76127, 336837),
        58: (1042488102, 26, 46, 674156252, 245554566),
        60: (47934314122, 22, 46, 18099434336, 19889919856),
    } and intervals == {22: (1339435909216161, 1339454008650496),
                        23: (669698064688225, 669717954608080)})
    check.check('imposed roots split one certificate into eight',
                root_refinement_example(set(starts), t) == [2, 1, 1, 1, 1, 1, 1, 1])
    word_example = (1,)*41+(4,)
    n, c = len(word_example), sum(word_example)
    z = Fraction(((1 << (c-n))-1)*(1 << (n+1)), 3**(n+1))
    delta = normalized_budget(word_example+(1,)*3)-normalized_budget(word_example)
    check.check('finite-guard formal completion can improve the bound',
                delta == z*(1-Fraction(2, 3)**3)/Q and delta > 0)
    check.check('fixed direct-start and depth coverage', WALKS == 341 and MAX_DEPTH == 67)
    print(json.dumps({'fixed_word': word, 'terminal_tail': tail, 'static_groups': summaries,
                      'band_geometry': bands, 'dominant_phase_intervals': intervals,
                      'direct_start_evaluations': WALKS, 'max_depth': MAX_DEPTH,
                      'pid': os.getpid()}, sort_keys=True))
    return check.finish()


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ArithmeticError, OSError, ValueError) as exc:
        print(f'CHECK FAILED: {exc}', file=sys.stderr)
        sys.exit(1)
