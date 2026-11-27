"""Exact evidence for L2731--L2779 and the shifted-gcd research sketch.

From the repository root:
  uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/main.py

Uses Python integers and Fractions, plus the shared Checker. Full coverage is
specified in evidence/_index.md. Expected runtime: about three minutes. It checks
the numerical finite bases, fixed counterexamples, controls and declared finite
word/graph domains, the union counterexample and complete pair-cylinder covers.
It does not prove the open global gcd inequality, unrestricted return-graph
acyclicity or the published logarithm theorem used in the infinite tail. The pair proofs and
the residue-window covering proof supply their separate infinite reductions.
Every obligation is explicit and remains active under Python optimization.
"""

from contextlib import redirect_stdout
from fractions import Fraction
from importlib import import_module
from io import StringIO
from itertools import combinations
import json
from math import gcd
from pathlib import Path

from tools import evidence_parser
from util.support import checker, require
from util.rotation_defect import data, rots, strip
from util.terraced_difference import block_data, compressed_min, profile


def capture_module(name, function=None, *args):
    stream = StringIO()
    with redirect_stdout(stream):
        module = import_module('util.' + name)
        if function is not None:
            getattr(module, function)(*args)
    return stream.getvalue()


def exact_cycle(word):
    word = tuple(word)
    D, H, first, tau = data(word)
    require(D > 0, 'positive cyclic denominator')
    M = 2**H-1
    ts = [data(w)[2] for w in rots(word)]
    nums = [2*M*t-D for t in ts]
    common = gcd(D, nums[0])
    q = D//common
    ns = [n//common for n in nums]
    g = 0
    for i, e in enumerate(word):
        require(3*ns[i]+q == 2**e*ns[(i+1) % len(word)], 'ordinary row and closing row')
        require(ns[i] % 2 == 1 and gcd(ns[i], q) == 1, 'odd reduced numerator')
        g = gcd(g, ns[i]+q)
    d = D//tau
    require(g*d == 2*q*M, 'shifted-gcd identity on exact cycle')
    require(q == d//gcd(M, d), 'original versus shifted denominator')
    return D, M, tau, ts, ns, q, g


def certificate_minima(ts):
    cores = set(map(strip, ts))
    raw = min(cores)
    normalized = min(cores)
    for x, y in combinations(set(ts), 2):
        raw = min(raw, strip(x-y))
    for x, y in combinations(cores, 2):
        normalized = min(normalized, strip(x-y))
    return raw, normalized


def fixed_witnesses(assets):
    expected = ((141403349055077137, 70257620263160203),
                (30050451933363223, 141020520918489197))
    for which, key in enumerate(('raw_failure', 'normalized_failure')):
        word = assets[key]
        D, M, tau, ts, ns, q, g = exact_cycle(word)
        require((len(word), sum(word), M, D, tau, q, g) ==
                (41, 65, 3, 420491770248316829, 1, 420491770248316829, 6),
                'fixed counterexample cell and actual shifted gcd')
        require(min(ns) > q and len(set(ns)) == 41, 'primitive cycle of minimum above one')
        raw, core = certificate_minima(ts)
        require((raw, core) == expected[which], 'exhaustive raw and normalized minima')
        require(M*(raw if which == 0 else core) > D, 'declared standalone recipe fails')
        require(M*min(raw, core) < D, 'union survives each scoped counterexample')
        if which == 0:
            require(min(ns) == 75740447711443774627, 'raw witness minimum numerator')
    D, M, tau, ts, ns, q, g = exact_cycle(assets['combined_sample'])
    raw, core = certificate_minima(ts)
    require(M*min(raw, core) == 252949230182355825 and D == 420491770248316829,
            'retained difficult union sample score')


def compression_and_long_witnesses(assets):
    require(len(assets['compression_inputs']) == 156, 'complete retained compression input domain')
    for record in assets['compression_inputs']:
        aa, bb = record['a'], record['b']
        word = tuple(e for a, b in zip(aa, bb) for e in [1]*(a-1)+[1+b])
        D, M, tau, ts, _, _, _ = exact_cycle(word)
        result = compressed_min(aa, bb)
        require(result[0] == D and result[1] == M and result[-1], 'full compressed comparison')
        require(result[4] == min(certificate_minima(ts)), 'compressed minimum equals all phase pairs')
    count = 0
    for K, E in ((41,65), (612,970), (15601,24727)):
        for a0 in range(4, 11):
            vectors = profile(K, E, a0)
            require(vectors is not None, 'specified profile is defined')
            aa, bb = vectors
            D, M, _, _, best, _, _, _ = compressed_min(aa, bb, stop_below=True)
            require(M*best < D, 'structured profile has sufficient union certificate')
            count += 1
    require(count == 21, 'complete structured profile domain')
    require(len(assets['long_profiles']) == 6, 'six fixed complementarity witnesses')
    for record in assets['long_profiles']:
        aa, bb = record['a'], record['b']
        require(sum(aa) == 15601 and sum(aa)+sum(bb) == 24727, 'long witness exact cell')
        D, M, T, oddcores = block_data(aa, bb)
        sc = set(map(strip, oddcores))
        core = min(sc)
        for x, y in combinations(sc, 2):
            core = min(core, strip(x-y))
        require(M*core > D, 'every normalized candidate fails on long witness')
        require(10**6*M*core//D == record['core_floor'], 'exact normalized floor score')
        i, j, l, t = record['raw_pair']
        require(0 <= i < j < len(aa) and 0 <= l < aa[i] and 0 <= t < aa[j],
                'raw certificate phase indices are in domain')
        x = oddcores[i]*3**l*2**(aa[i]-1-l)
        y = oddcores[j]*3**t*2**(aa[j]-1-t)
        raw = strip(x-y)
        require(raw > 0 and M*raw < D, 'retained exact raw pair supplies successful certificate')
        require(10**6*M*raw//D == record['raw_floor'], 'exact raw floor score')
        require(gcd(D,T) == 1, 'long fixed witness cancellation gcd')
    print('compression: 156 exhaustive crosschecks, 21 profiles, 6 retained long witnesses')


def controls():
    expected = { (2,): (1,2), (1,1,3): (5,6),
                 (1,1,1,1,4): (13,14), (1,1,1,4): (47,14),
                 (1,2,2): (5,2), (1,3,1,1,1,3): (59,6) }
    for word, qg in expected.items():
        *_, q, g = exact_cycle(word)
        require((q,g) == qg, 'literal-unit and offset-clearing control')
    for cycle, exponents, multiplier, offset in (
            ((5,7),(1,2),3,-1), ((13,33,83),(1,1,5),5,1),
            ((23,37,29),(1,2,2),3,5)):
        for i, exponent in enumerate(exponents):
            require(multiplier*cycle[i]+offset == 2**exponent*cycle[(i+1)%len(cycle)],
                    'sign, multiplier or offset control closes')
    from util.rounding_test import graph, find_cycle
    for H in (1,2,3,4):
        require(find_cycle(graph(H, 20000), H) is None, 'no cycle wholly inside stated finite graph box')
    require(find_cycle(graph(2,100,cap=Fraction(2)),2) is not None, 'relaxed graph preserves q5 control')
    require(find_cycle(graph(4,100,m=5),4,m=5) is not None, 'strict multiplier-five graph preserves a cycle')
    for H, d, path, exponents in (
            (3,5,(64,96,144,216,324,486,729,137,26),(1,1,1,1,1,1,4,4)),
            (2,1,(4782969,112101,42038),(7,3))):
        M = 2**H-1
        for u,v,e in zip(path,path[1:],exponents):
            require(2**e*v == 3*u+d*((2**(e-1)-1)//M), 'core-propagation counterexample row')
        require(0 < d < M, 'core counterexample is in the common-ratio domain')
    require(3**14 == 4782969, 'fourteen exponent-one rows from 2^14')
    print('controls: unit, q5, q13, q47, offset five and 59, changed sign and multiplier')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    from util.closing_repair_checks import run as closing_repairs
    closing_repairs()
    from util.closure_checks import run
    run()
    capture_module('pair_level_replay', 'verify')
    capture_module('pair_subset_replay')
    from util.closing_shadow_checks import run as closing_shadows
    closing_shadows()
    from util.guarded_return_checks import run as guarded_returns
    guarded_returns()
    capture_module('closed_return_replay')
    capture_module('return_family_checks')
    capture_module('mixed_closure_checks')
    capture_module('cell_control_checks', 'run')
    print('pair covers: 24 and 59 states; return families and all 84371 positive words of length <=6')
    from util.return_witness_checks import run as return_witnesses
    from util.aligned_window_checks import run as aligned_windows
    from util.shadow_return_checks import run as shadow_returns
    return_witnesses()
    aligned_windows()
    shadow_returns()
    assets = json.loads((Path(__file__).parent/'assets/witnesses.json').read_text())
    numerical = json.loads(capture_module('certify_bounds', 'main'))
    require(numerical['max_next_partial_quotient'] == 55 and numerical['cutoff'] == 10**99,
            'certified finite-range continued-fraction interface')
    two = json.loads(capture_module('two_block_test', 'main'))
    require(two['checked'] == 40807, 'complete two-block finite base count')
    require([(x['a'],x['b'],x['A'],x['B']) for x in two['equality_cases']] ==
            [(3,3,2,2),(5,5,3,3)], 'two-block equality cases')
    from util.few_block_checks import run as few_blocks
    few = few_blocks()
    require([(few[m]['pairs'], few[m]['words']) for m in (1, 2, 3, 4)] ==
            [(0, 0), (4, 36), (19, 60734), (72, 4783023)], 'complete few-block pair domains')
    require(all(few[m]['k_tail'] == 2048 for m in (1, 2, 3, 4)),
            'exact integer-power tail certificate')
    require(all(few[m]['failures'] == 0 and few[m]['sharp_violations'] == 0 for m in (1, 2, 3, 4)),
            'no failure and no sharp violation with at most four blocks')
    require(few['sharp_equality'] == {'[3]': (2, 5), '[1, 1, 3]': (2, 5), '[4]': (3, 13),
                                      '[1, 1, 1, 1, 4]': (3, 13), '[5]': (4, 29), '[6]': (5, 61)},
            'sharp equality words have d=2^(H+1)-3')
    print('few blocks: m<=4, 95 pairs, 4843793 words, no failure; sharp equality words')
    blocks = json.loads(capture_module('block_bound_test', 'main'))
    require(blocks['total'] == 1623, 'cyclic block bound finite test domain')
    rotation = json.loads(capture_module('rotation_defect', 'main'))
    require(rotation['counts']['live_primitive_words'] == 1224 and
            rotation['counts']['single_swap'] == 34 and rotation['mechanical_cases'] == 9129,
            'rotation-defect finite domains')
    press = json.loads(capture_module('press_checks'))
    require(press['ordinary_successor_prefix_edges'] == 63168, 'complete prefix dictionary finite domain')
    require(press['pair_transport_checks'] == 820, 'complete mismatch-identity witness domain')
    print('exact class checks: rational logarithm certificate, 40807 two-block cases, rotation defects')
    fixed_witnesses(assets)
    compression_and_long_witnesses(assets)
    controls()
    prefix = json.loads(capture_module('prefix_rank_test'))
    require(prefix[0]['cycle'] is not None and prefix[1]['cycle'] is None,
            'u-prefix obstruction and scoped n-prefix first test')
    from util.rounding_reach import descent
    seeds = [169,729,4782969]+[(2**t-1)//3 for t in range(4,82,2)]
    results = [descent(seed) for seed in seeds]
    require(len(results) == 42 and all(r['standing'] == 'all_branches_descend_or_stop' for r in results),
            'all structured first-descent searches complete without node-cap inference')
    require(max(r['explored'] for r in results) == 669 and
            max(r['longest_before_descent'] for r in results) == 24,
            'exact finite first-descent dimensions')
    for K, expected in ((3,(1,1,0,0,0)), (5,(4,4,0,0,0)),
                        (10,(435,433,2,2,1)), (17,(443469,442942,527,719,5))):
        result = json.loads(capture_module('rounding_word_test','run',K))
        counts = result['counts']
        actual = tuple(counts.get(k,0) for k in ('words','size_excluded','needs_core_test','cores_tested'))
        actual += (result['largest_odd_core_ceiling'],)
        require(actual == expected and not result['hits'], 'fixed-period arbitrary-height exclusion domain')
        print(f'graph: period {K}, {counts["words"]} whole-word anchors, no closing path')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
