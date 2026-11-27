"""Exact finite evidence for L3609 common cuts and L3610 ideal birth storage.

The transport checks are exact finite checks, not an exponent cutoff.
The ideal birth model is a formal word, not a positive integer H1 orbit.
"""
from fractions import Fraction as F
import importlib.util
import json
from pathlib import Path
import random
import re

from tools import Checker, evidence_parser

ROOT = Path(__file__).resolve().parents[5]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def runs(z):
    bits = bin(z)[2:]
    n = len(bits)
    return list(reversed([(n-m.end(), n-m.start())
                          for m in re.finditer('1+', bits)]))


def weight(rank, kind):
    if kind == 'geometric':
        return F(1, 2**(rank-1))
    if kind == 'harmonic':
        return F(1, rank)
    if kind == 'flat_head':
        return F(1) if rank <= 6 else F(0)
    raise ValueError(kind)


def value(lengths, threshold, kind, shift=0):
    return sum((weight(r+1+shift, kind)*max(0, ell-threshold)
                for r, ell in enumerate(sorted(lengths, reverse=True))), F(0))


def transport(B, m, k, toll, o, endpoint, packing, threshold, kind):
    require((m << k) == 3**o*B+toll and 0 < toll < 1 << k,
            'positive complete reset domain')
    require(B % 2 == m % 2 == toll % 2 == 1, 'odd banks and toll')
    H = max(0, (3**endpoint*toll).bit_length()-k)
    shifted = []
    flips = []
    previous_K = previous_a = 0
    for a, l, K in packing:
        require(previous_a <= a <= endpoint and previous_K <= l < K,
                'ordered input packing')
        require(((3**a*m-1) >> l) & ((1 << (K-l))-1) == (1 << (K-l))-1,
                'input is an actual all-one interval')
        previous_K, previous_a = K, a
        left = min(K, max(l, H))
        source = 3**(a+o)*B-1
        flipped = left < K and ((source >> (k+left)) & 1) == 0
        if flipped:
            flips.append(a)
            left += 1
        require(left == K or ((source >> (k+left)) & ((1 << (K-left))-1))
                == (1 << (K-left))-1, 'common-cut interval survives')
        shifted.append(K-left)
    require(len(flips) == len(set(flips)), 'at most one selected flip per phase')
    require(0 not in flips and len(flips) <= endpoint,
            'phase zero never borrows above k')
    original = value([K-l for a, l, K in packing], threshold, kind, shift=1)
    survived = value(shifted, threshold, kind, shift=1)
    bound = weight(2, kind)*max(0, H-1)
    bound += sum((weight(r+1, kind) for r in range(1, endpoint+1)), F(0))
    require(original-survived <= bound, 'ranked total erasure bound')
    if H == 0:
        require(not flips and original == survived, 'free upper transport at H=0')
    bottom = max(0, k-toll.bit_length())
    complete = value([bottom]+shifted, threshold, kind)
    require(complete >= max(0, bottom-threshold)+original-bound,
            'sorted bottom insertion with the common-cut charge')
    return dict(intervals=len(packing), flips=len(flips), H=H)


def random_packings():
    rng = random.Random(73609)
    counts = dict(resets=0, weighted_checks=0, intervals=0, flips=0,
                  nonsummable_checks=0, free_upper_cases=0)
    for trial in range(2400):
        k = rng.randrange(1, 19)
        toll = 2*rng.randrange(1 << (k-1))+1
        m = rng.getrandbits(rng.randrange(6, 120)) | 1
        numerator = (m << k)-toll
        o = 0
        while numerator % 3 == 0 and o < 5:
            numerator //= 3
            o += 1
        B = numerator
        endpoint = rng.randrange(0, 19)
        threshold = rng.randrange(0, 5)
        packing = []
        left = 1
        a = 0
        while a <= endpoint:
            candidates = [(max(l, left), K) for l, K in runs(3**a*m-1)
                          if K > max(l, left)]
            if not candidates:
                a += 1
                continue
            l, K = candidates[rng.randrange(min(3, len(candidates)))]
            l = rng.randrange(l, K)
            K = rng.randrange(l+1, K+1)
            packing.append((a, l, K))
            left = K
            a += rng.randrange(0, 3)
        for kind in ('geometric', 'harmonic', 'flat_head'):
            result = transport(B, m, k, toll, o, endpoint, packing,
                               threshold, kind)
            counts['weighted_checks'] += 1
            counts['intervals'] += result['intervals']
            counts['flips'] += result['flips']
            counts['nonsummable_checks'] += kind == 'harmonic'
            counts['free_upper_cases'] += result['H'] == 0
        counts['resets'] += 1
    return counts


def fixed_controls():
    out = []
    # Positive integer approximants to negative rational poles.
    for o in range(1, 6):
        k = 2*3**(o-1)
        B = ((1 << k)-1)//3**o
        m, toll, endpoint = 1, 1, 24
        packing = []
        left = 1
        for a in range(endpoint+1):
            available = [(max(left, l), K) for l, K in runs(3**a-1)
                         if K > max(left, l)]
            if available:
                l, K = max(available, key=lambda pair: pair[1]-pair[0])
                packing.append((a, l, K))
                left = K
        out.append(transport(B, m, k, toll, o, endpoint, packing, 0, 'harmonic'))
    # Repeated blocks can create many short runs; no one-pole assumption.
    for r in (1, 2, 8, 32, 128):
        m = 1+341*sum(1 << (16*j) for j in range(1, r+1))
        packing = [(1, l, K) for l, K in runs(3*m-1)]
        out.append(transport(2*m-1, m, 1, 1, 0, 1, packing, 8, 'harmonic'))
    # One borrow bit really is necessary even when the common lower cut
    # removes no upper bits. The target interval has length fifteen.
    m = ((1 << 3)*((1 << 15)-1)+1)//3
    result = transport(2*m-1, m, 1, 1, 0, 1, [(1, 3, 18)], 12, 'harmonic')
    require(result == {'intervals': 1, 'flips': 1, 'H': 1},
            'the above-cut borrow charge cannot be omitted')
    out.append(result)
    return out


def ideal_geometric(j):
    phase = F((j-1)*(j+32), 2)
    reward = 2*j+6-F(6, 2**j)
    return reward-phase/100


def ideal_birth_tests():
    # d_i=16+i; one even step separates consecutive runs.
    checks = 0
    for j in range(1, 401):
        lengths = list(range(17, 17+j))
        phase = sum(lengths[:-1])
        actual = value(lengths, 12, 'geometric')-F(phase, 100)
        require(actual == ideal_geometric(j), 'closed exact ideal reward')
        if j > 1:
            expected_difference = 2-F(2*j+30, 200)+F(6, 2**j)
            require(actual-ideal_geometric(j-1) == expected_difference,
                    'discrete derivative of ideal reward')
        checks += 1
    require(max(range(1, 401), key=ideal_geometric) == 185,
            'ideal rank-weighted maximum at 185')
    require(ideal_geometric(185) == F(4409, 25)-F(6, 2**185),
            'exact finite supremum value')
    # Inspect the formal word through its anchors and all interior positions.
    c = 0
    anchors = []
    for i in range(1, 401):
        d = 16+i
        anchors.append((c, d))
        c += d+1
    require(all(3*d-2*t > 3*e-2*u for (t, d), (u, e)
                in zip(anchors, anchors[1:])), 'anchor pd scores decrease')
    for i in range(len(anchors)-1):
        c, d = anchors[i]
        next_c, next_d = anchors[i+1]
        # Scores within a run decrease by five per step. The future maximum
        # is the next anchor, since the anchor scores decrease thereafter.
        depths = [d-r for r in range(d)
                  if 3*(d-r)-2*(c+r) >= 3*next_d-2*next_c]
        expected = (3*next_d-2+4)//5
        require(min(depths) == expected, 'minimum pd depth within each formal run')
        require(-2*(c+d) < 3*next_d-2*next_c, 'no even point is pd')
    return dict(closed_formula_cases=checks, maximum_j=185,
                maximum='4409/25 - 6/2^185',
                value_at_1000=f'{F(2006)-F(999*1032, 200)} - 6/2^1000',
                formal_pd_runs_checked=399)


def deep_reverse_storage():
    path = ROOT/'wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/evidence/main.py'
    spec = importlib.util.spec_from_file_location('retained_deep_control', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    orbit, anchors, depths = mod.control()
    # Exact phase-specific guaranteed upper-suffix transport, recursively.
    packing = []
    rows = []
    for i in range(len(anchors)-2, -1, -1):
        e = anchors[i]+depths[i]
        c = anchors[i+1]
        G = c-e
        o = sum(x % 2 for x in orbit[e:c])
        d = depths[i+1]
        k = G+d
        B = orbit[e]+1
        m = (orbit[c]+1) >> d
        toll = (m << k)-3**o*B
        new = []
        bottom = k-toll.bit_length()
        if bottom > 0:
            new.append((o, toll.bit_length(), k))
        for a, l, K in packing:
            a += d
            cut = max(0, (3**a*toll).bit_length()-k)
            left = min(K, max(l, cut))
            source = 3**(a+o)*B-1
            if left < K and ((source >> (k+left)) & 1) == 0:
                left += 1
            if K-left > 12:
                require(((source >> (k+left)) & ((1 << (K-left))-1))
                        == (1 << (K-left))-1, 'recursive exact upper-suffix transport')
                new.append((a+o, k+left, k+K))
        packing = new
        endpoint = max((a for a, l, K in packing), default=0)
        lengths = [K-l for a, l, K in packing]
        rows.append(dict(i=i, retained=len(packing), lengths=lengths,
                         endpoint=endpoint,
                         geometric_value=str(value(lengths, 12, 'geometric')-F(endpoint, 100)),
                         harmonic_value=str(value(lengths, 12, 'harmonic')-F(endpoint, 100))))
    return rows


def load_toll_control():
    path = ROOT/'wiki/theory/g1_tower/L3608_toll_record_dictionary/evidence/main.py'
    spec = importlib.util.spec_from_file_location('retained_toll_control', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def hinge2(m, cap, k, toll, threshold):
    """Finite common-cut high term when only one upper rank is nonzero."""
    best, at = F(0), 0
    n = m
    toll_a = toll
    for a in range(cap+1):
        E = max([max(0, K-l-threshold) for l, K in runs(n-1)]+[0])
        H = max(0, toll_a.bit_length()-k)
        charge = F(max(0, H-1), 2)+F(int(H > 0 and a > 0), 2)
        value = F(E, 2)-F(a, 100)-charge
        if value > best:
            best, at = value, a
        n *= 3
        toll_a *= 3
    return best, at


def actual_pd_controls():
    mod = load_toll_control()
    path = ROOT/'wiki/theory/g1_tower/L3606_ranked_spatial_packing/evidence/main.py'
    spec = importlib.util.spec_from_file_location('retained_two_rank_optimizer', path)
    packmod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(packmod)
    orbit, anchors = mod.crt_orbit()
    depths = [mod.v2(orbit[c]+1) for c in anchors]
    crt_transports = []
    for i in range(2):
        e = anchors[i]+depths[i]
        c = anchors[i+1]
        d = depths[i+1]
        B = orbit[e]+1
        m = (orbit[c]+1) >> d
        o = sum(x % 2 for x in orbit[e:c])
        k = c-e+d
        toll = (m << k)-3**o*B
        endpoint = sum(depths[i+1:])
        packing = [(endpoint, l, K) for l, K in runs(3**endpoint*m-1)]
        for kind in ('geometric', 'harmonic', 'flat_head'):
            crt_transports.append(transport(B, m, k, toll, o, endpoint,
                                            packing, 8, kind))
    B0 = orbit[32]+1
    crt_source = packmod.p2(B0, 256, 8)
    crt_target = packmod.p2(orbit[320]+1, 128, 8)
    require(crt_source == (F(12236, 25), 256)
            and crt_target == (F(12268, 25), 128), 'exact CRT all-subinterval profiles')
    m1 = (orbit[192]+1) >> 128
    high, at = hinge2(m1, 256, 288, (1 << 160)-1, 8)
    crt_lower = F(120)+high
    require(crt_lower <= crt_source[0], 'CRT common-cut lower fits exact finite P2')

    deep_orbit, deep_anchors, deep_depths = mod.load_control()
    m1_deep = (deep_orbit[deep_anchors[1]]+1) >> deep_depths[1]
    deep_B0 = deep_orbit[deep_anchors[0]+deep_depths[0]]+1
    deep_source = packmod.p2(deep_B0, 9752, 12)
    require(deep_source == (F(14897, 25), 512), 'exact deep all-subinterval profile')
    deep_high, deep_at = hinge2(m1_deep, 9752, 513, 1, 12)
    deep_lower = F(500)+deep_high
    require(deep_lower <= deep_source[0], 'deep common-cut lower fits exact finite P2')

    mixed = 0
    for seed in (27, 97, 871, 6171, 837799, 63728127):
        orbit = mod.complete_orbit(seed)
        anchors = mod.pd_anchors(orbit)
        for c0, c in zip(anchors, anchors[1:]):
            e = c0+mod.v2(orbit[c0]+1)
            o = sum(x % 2 for x in orbit[e:c])
            d = mod.v2(orbit[c]+1)
            k = c-e+d
            B = orbit[e]+1
            m = (orbit[c]+1) >> d
            toll = (m << k)-3**o*B
            if o and 0 < toll < 1 << k:
                packing = [(8, l, K) for l, K in runs(3**8*m-1)]
                for kind in ('geometric', 'harmonic', 'flat_head'):
                    transport(B, m, k, toll, o, 8, packing, 1, kind)
                mixed += 1
    require(mixed > 0, 'complete actual pd stretches with shallow odd letters')
    return dict(crt_checks=len(crt_transports),
                CRT=dict(cap=256, lower=str(crt_lower), at=at,
                         exact_finite_P2=str(crt_source[0]),
                         exact_target_P2=str(crt_target[0])),
                deep=dict(cap=9752, lower=str(deep_lower), at=deep_at,
                          exact_finite_P2=str(deep_source[0])),
                mixed_pd_stretches=mixed)


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    result = dict(random=random_packings(), controls=fixed_controls(),
                  ideal=ideal_birth_tests(), reverse=deep_reverse_storage(),
                  actual_pd=actual_pd_controls())
    checker.check('common-cut transports with three rank sequences',
                  result['random']['weighted_checks'] == 7200
                  and result['random']['intervals'] == 69783)
    checker.check('nonsummable ranks and nonempty phase-borrow sample',
                  result['random']['nonsummable_checks'] == 2400
                  and result['random']['flips'] == 45)
    checker.check('free upper transport below the complete reset scale',
                  result['random']['free_upper_cases'] == 525)
    checker.check('pole, repeated-block and necessary borrow controls',
                  len(result['controls']) == 11)
    checker.check('exact ideal birth formula and finite maximizer',
                  result['ideal']['maximum_j'] == 185
                  and result['ideal']['closed_formula_cases'] == 400)
    checker.check('formal pd depths and absence of pd even positions',
                  result['ideal']['formal_pd_runs_checked'] == 399)
    first = result['reverse'][-1]
    checker.check('recursive transport does not produce extra original births',
                  first['retained'] == 2 and first['lengths'] == [512, 214]
                  and first['endpoint'] == 512
                  and first['geometric_value'] == first['harmonic_value'] == '14897/25')
    checker.check('fully deep CRT transports and finite common-cut price tests',
                  result['actual_pd']['crt_checks'] == 6)
    checker.check('mixed pd stretches retain every intervening odd letter',
                  result['actual_pd']['mixed_pd_stretches'] > 0)
    print('Exact finite common-cut profiles:', json.dumps(result['actual_pd']))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
