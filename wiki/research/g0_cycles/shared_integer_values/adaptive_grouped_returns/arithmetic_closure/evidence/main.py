"""Exact finite evidence for L8695--L8704.

Checks offset identities, constants in the all-power ordered-family proof,
modular and internal-slope certificates for unbounded rational minima, a full
179-return counterexample, its physical repair, a higher-order calibration,
and native signed/changed-forcing and transient controls. Integer/Fraction
arithmetic only. Only retained mathematical inputs are read, with no
discovery state or cached success. Rhin's published bound
and irrational-rotation density are mathematical inputs, not proved by code.
The matching-specific rational supplier L8701 is refuted by a complete
2448-state source and exhaustive proper-physical-segment comparisons.
The refined consumers include exact matched congruences and bounded
ordinary return trees. The all-depth supplier L8705 is not proved here.

From the repository root:
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/main.py
Dependencies: standard library and tools.Checker. Full run takes a few
minutes on the development host; no reduced mode. Writes no output files.
"""

from fractions import Fraction as Q
from itertools import combinations, product
import json
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser
from util.ordinary_returns import check_ordinary_returns


CHECKER = Checker(quiet=True)
ASSETS = Path(__file__).resolve().parent / 'assets'
A = [3] * 17 + [0]
B = [3] * 18 + [0]
H = [3] * 51 + [6, 0, 0, 0, 0, 1, 7, 1, 5, 0]


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def source(pads):
    length = total = constant = 0
    for padding in pads:
        require(isinstance(padding, int) and padding >= 0, 'nonnegative padding')
        h, s = padding + 4, padding + 8
        constant = 3**h * constant + 2**total * (3**h + 2**(padding + 1))
        length += h
        total += s
    return length, total, constant


def literal_data(exponents, multiplier=3, forcing=1):
    length = total = constant = 0
    for exponent in exponents:
        require(isinstance(exponent, int) and exponent >= 1, 'positive literal exponent')
        constant = multiplier * constant + forcing * 2**total
        total += exponent
        length += 1
    return length, total, constant


def physical_word(pads):
    require(len(pads) % 2 == 1, 'odd exchange count')
    result = []
    for sheet in (0, 1):
        for index, padding in enumerate(pads):
            result.extend([1] * padding)
            result.extend([3, 1, 2, 1] if (index + sheet) % 2 == 0 else [1, 2, 1, 5])
    return result


def literal_values(start, exponents, multiplier=3, forcing=1):
    numerator, denominator = Q(start).as_integer_ratio()
    first = numerator
    values = []
    for exponent in exponents:
        require(numerator > 0 and numerator % 2 == 1, 'positive odd numerator')
        values.append(numerator)
        step = multiplier * numerator + forcing * denominator
        require(step % 2**exponent == 0, 'literal division at common denominator')
        numerator = step >> exponent
    require(numerator == first, 'literal closure')
    return values, denominator


def offset_identities():
    require(81 * 201541 + 43 == 256 * 63769, 'valuation counterexample row')
    require(201541 % 1849 == 0 and 201541 % 43**3 != 0 and
            63769 % 43 == 0 and 63769 % 1849 != 0, 'full valuation is not invariant')
    for count in (1, 3, 5):
        for pads in product(range(4), repeat=count):
            length, total, constant = source(pads)
            delta = 2**total - 3**length
            offset = constant + delta
            require(offset > 0 and offset % 258 == 0, 'integral positive offset quotient')
            folded = [e for pad in pads for e in [1] * (pad + 3) + [5]]
            lf, ef, cf = literal_data(folded)
            require((lf, ef) == (length, total), 'folded totals')
            require(40 * offset == 43 * (cf + delta), 'rational chart offset identity')
            full = physical_word(pads)
            h1, h2 = full[:length], full[length:]
            l1, e1, c1 = literal_data(h1)
            l2, e2, c2 = literal_data(h2)
            require((l1, e1, l2, e2) == (length, total - 1, length, total + 1),
                    'physical half totals')
            require(c1 == constant + 2**(total - 1) and
                    c2 == 2 * constant - 3**length, 'actual half affine identities')
            x = Q(constant, delta)
            initial = x
            for i, pad in enumerate(pads):
                u = (x + 1) / (3 * 2**(pad + 1))
                y = (3**(pad + 4) * (x + 1) + 2**(pad + 1)) / 2**(pad + 8)
                next_pad = pads[(i + 1) % count]
                v = (y + 1) / (3 * 2**(next_pad + 1))
                require(2**(next_pad + 8) * v == 3**(pad + 4) * u + 43,
                        'normalized actual successor')
                x = y
            require(x == initial, 'canonical return closure')
    print('Offset identities and the valuation correction checked.')


def ordered_family():
    la, ea, ca = source(A)
    lb, eb, cb = source(B)
    lh, eh, ch = source(H)
    require((la, ea, lb, eb, lh, eh) == (123, 195, 130, 206, 417, 661), 'block totals')
    fixed = Q(ca, 2**ea - 3**la)
    n, d = fixed.as_integer_ratio()
    require(n > 0 and d > 1, 'positive nonintegral A fixed point')
    upper = 3**lh * (Q(d * cb, 3**lb - 2**eb) + n)
    lower = d * ch - n * 2**eh - Q(d * 3**lh * cb, 3**lb - 2**eb)
    require(lower < 0 < upper + lower and upper < 2**857, 'uniform K constants')
    require(3**130 > 2**206 and 3**383 > 2**607 and 3**677 > 2**1073,
            'positivity forces j at most 2p+1')
    require(3**663 > 2**857 * 2081**14 and 3**123 > 2**14 and 607 < 867,
            'all-p induction base and growth comparison')
    expected = {(0, 0): 652, (0, 1): 862, (1, 0): 851, (1, 1): 1058, (1, 2): 1263}
    for p in range(2):
        for j in range(2*p + 2):
            length, total, constant = source(A*p + B*j + H)
            delta = 2**total - 3**length
            if (p, j) in expected:
                require(delta > 0 and constant % delta != 0, 'remaining positive case nonintegral')
                require(Q(constant, delta).denominator.bit_length() == expected[p, j],
                        'remaining case denominator size')
            else:
                require((p, j) == (1, 3) and delta < 0, 'remaining negative case')
    for p in range(9):
        for j in range(2*p + 3):
            lj, ej, cj = source(B*j + H)
            certificate = d*cj - n*(2**ej - 3**lj)
            require(certificate == upper * 3**(130*j) + lower * 2**(206*j),
                    'geometric formula agrees with direct composition')
            require(0 < certificate < 2**857 * 3**(130*j), 'strict K bounds')
            length, total, constant = source(A*p + B*j + H)
            delta = 2**total - 3**length
            x = Q(constant, delta)
            y = fixed + Q(3**(123*p), 2**(195*p)) * (x - fixed)
            require(delta*(d*x - n) == 2**(195*p)*certificate and
                    delta*(d*y - n) == 3**(123*p)*certificate, 'both cancellation orientations')
            if delta > 0:
                require(j <= 2*p + 1 and x.denominator > 1, 'positive sample scope')
                if p >= 2:
                    require(certificate < delta, 'strict sample comparison')
    for p, j in [(0, 0), (2, 2), (7, 6)]:
        length, total, constant = source(A*p + B*j + H)
        delta = 2**total - 3**length
        x = Q(constant, delta)
        lj, ej, cj = source(B*j + H)
        certificate = d*cj - n*(2**ej - 3**lj)
        q = x.denominator
        require(delta > 0 and q > 1 and q*constant % delta == 0, 'cleared ordinary source')
        require(q*certificate % delta == 0 and q*certificate >= delta,
                'full changed forcing survives strict comparison')
    print('All finite obligations for the uniform ordered-family exclusion checked.')


def ymap(pads, modulus):
    length, total, constant = source(pads)
    inverse = pow(pow(2, total, modulus), -1, modulus)
    return (pow(3, length, modulus)*inverse % modulus,
            (constant + 2**total - 3**length)*inverse % modulus)


def modular_power(affine, power, modulus):
    a, b = affine
    result = (1, 0)
    for _ in range(power):
        result = (a*result[0] % modulus, (a*result[1] + b) % modulus)
    return result


def unbounded_scope():
    require(modular_power(ymap(A, 43), 7, 43) == (1, 0) and
            modular_power(ymap(B, 43), 6, 43) == (1, 0), 'mod-43 block periods')
    require(modular_power(ymap(A, 1849), 301, 1849) == (1, 0) and
            modular_power(ymap(B, 1849), 258, 1849) == (1, 0), 'mod-1849 identity blocks')
    a, b = ymap(H, 1849)
    require((1-a) % 43 == 0 and (1-a) % 1849 != 0 and
            b % 43 == 0 and b % 1849 != 0, 'H has exact order-one slope defect and offset')
    require(123*206 - 130*195 == -12, 'nonzero logarithm determinant')
    for pads in (A, B, H):
        anchor = Q(1)
        for pad in pads:
            for initial, exps in ((anchor, [3, 1, 2, 1]), (2*anchor, [1, 2, 1, 5])):
                slope = initial
                for exponent in [1]*pad + exps:
                    require(slope > Q(1, 4), 'internal physical slope above one quarter')
                    slope *= Q(3, 2**exponent)
            anchor *= Q(3**(pad + 4), 2**(pad + 8))
    print('Modular and slope certificates for unbounded rational minima checked.')


def closed_source(pads):
    length, total, constant = source(pads)
    delta = 2**total - 3**length
    require(delta > 0, 'positive rational source')
    start = Q(constant, delta)
    anchors = []
    x = start
    for pad in pads:
        anchors.append(x)
        x = (3**(pad + 4)*(x + 1) + 2**(pad + 1)) / 2**(pad + 8)
    require(x == start, 'canonical anchors close')
    exps = physical_word(pads)
    nums, q = literal_values(start, exps)
    require(len(nums) == 2*length and sum(exps) == 2*total, 'full physical totals')
    require(len(set(nums)) == len(nums), 'primitive physical period')
    position = 0
    for index, pad in enumerate(pads):
        require(sorted([Q(nums[position], q), Q(nums[position + length], q)]) ==
                [anchors[index], 2*anchors[index] + 1], 'actual opposite-phase matching')
        position += pad + 4
    require((constant + delta) % 258 == 0, 'source offset quotient')
    return length, total, constant, delta, anchors, exps, nums, q


def segment_witness(nums, q, exps, start, length, expected_g, interval):
    segment = (exps + exps)[start:start + length]
    steps, total, constant = literal_data(segment)
    require(steps == length and 0 < length < len(exps), 'proper segment domain')
    content = gcd(constant, 2**total - 3**length)
    difference = abs(nums[(start + length) % len(nums)] - nums[start])
    require(content == expected_g, 'exact physical segment content')
    require(interval[0]*q < difference < interval[1]*q and difference < q*content,
            'strict physical certificate')
    return total, constant, difference


def anchor_counterexample(data):
    pads = list(map(int, data['anchor_counterexample']))
    require(len(pads) == 179 and sum(pads) == 508, 'frozen anchor fixture domain')
    doubled = pads + pads
    require(all(doubled[i:i+t] != doubled[i+t:i+2*t]
                for i in range(179) for t in range(1, 90)), 'cyclically square-free padding')
    length, total, constant, delta, anchors, exps, nums, q = closed_source(pads)
    require((length, total) == (1224, 1940) and delta % 1849 == 1763,
            'anchor fixture totals and exact denominator valuation')
    require(((constant + delta)//258) % 43 == 2, 'anchor fixture missing-43 branch')
    require(q.bit_length() == 1927 and 7324*q < min(nums) < 7325*q,
            'anchor fixture denominator and physical minimum')
    best = None
    tested = 0
    for start in range(179):
        l = e = c = 0
        for count in range(1, 179):
            pad = pads[(start + count - 1) % 179]
            c = 3**(pad + 4)*c + 2**e*(3**(pad + 4) + 2**(pad + 1))
            l += pad + 4
            e += pad + 8
            content = gcd(c, 2**e - 3**l)
            ratio = abs(anchors[(start + count) % 179] - anchors[start])/content
            require(ratio > Q(1095, 1000), 'every anchor segment fails strictness')
            if best is None or ratio < best[0]:
                best = (ratio, start, count, content)
            tested += 1
    require(tested == 31862 and best is not None and
            Q(1095, 1000) < best[0] < Q(1096, 1000) and best[1:] == (148, 148, 313),
            'complete anchor-segment minimum')
    total, c, difference = segment_witness(nums, q, exps, 5, 2016, 449995, (322409, 322410))
    require(total == 3192 and 449995 == 5*7*13*23*43, 'repair segment totals and factorization')
    cleared, cleared_q = literal_values(Q(nums[0]), exps, forcing=q)
    require(cleared_q == 1 and cleared == nums, 'same whole cycle with cleared forcing')
    cleared_g = gcd(q*c, 2**total - 3**2016)
    require(difference % cleared_g == 0 and difference >= cleared_g,
            'cleared forcing changes the content and survives')
    print('All 31,862 anchor segments and the internal physical repair checked.')


def higher_order(data):
    pads = list(map(int, data['higher_order_calibration']))
    require(len(pads) == 1147 and sum(pads) == 3254, 'frozen higher-order fixture domain')
    length, total, constant, delta, _, exps, nums, q = closed_source(pads)
    require(delta % 1849 == 0 and delta % 43**3 != 0, 'higher-order denominator valuation')
    quotient = (constant + delta)//258
    require(quotient % 43 == 0 and quotient % 1849 != 0, 'higher-order numerator valuation')
    require(2*length == 15684 and q.bit_length() == 12418 and 803*q < min(nums) < 804*q,
            'higher-order period denominator and minimum')
    segment_witness(nums, q, exps, 0, 28, 44886365, (817, 818))
    print('The exact order-two calibration and its physical certificate checked.')


def matched_physical_counterexample(data):
    pads = data['matched_physical_counterexample']
    require(len(pads) == 179 and sum(pads) == 508, 'matched counterexample totals')
    length, total, constant, delta, _, exps, nums, q = closed_source(pads)
    require((length, total, len(exps)) == (1224, 1940, 2448),
            'matched counterexample full physical clock')
    quotient = (constant + delta)//258
    require(delta % 43 == 0 and delta % 1849 != 0 and quotient % 43 != 0,
            'matched counterexample exact missing-43 branch')
    require(q.bit_length() == 1925 and 1154*q < min(nums) < 1155*q and
            102354929810*q < max(nums) < 102354929811*q,
            'matched counterexample denominator and physical range')
    # Compose prefixes of two complete physical laps. Subtracting their
    # actual affine equations recovers any proper cyclic segment exactly.
    prefixes, sums, powers = [0], [0], [1]
    for exponent in exps*2:
        prefixes.append(3*prefixes[-1] + 2**sums[-1])
        sums.append(sums[-1] + exponent)
        powers.append(3*powers[-1])
    size = len(exps)
    require(Q(prefixes[size], 2**sums[size]-powers[size]) == Q(constant, delta),
            'literal full closure agrees with canonical source')
    best = None
    tested = 0
    contents = [[1] * size for _ in range(size)]
    parity_count = core_count = 0
    core_best = None
    for start in range(size):
        for steps in range(1, size):
            scaled = prefixes[start+steps] - powers[steps]*prefixes[start]
            segment_constant = scaled >> sums[start]
            segment_total = sums[start+steps] - sums[start]
            content = gcd(segment_constant, 2**segment_total-powers[steps])
            stop = (start+steps) % size
            contents[start][stop] = content
            distance = abs(nums[stop]-nums[start])
            require(5*distance > 6*q*content,
                    'every matched proper physical ratio exceeds six fifths')
            if best is None or distance*best[1] < best[0]*content:
                best = (distance, content, start, steps, segment_total)
            parity_count += distance < 2*q*content
            require(distance % content == 0, 'original content divides cleared displacement')
            core = distance // content
            v2 = (core & -core).bit_length() - 1
            core >>= v2
            v3 = 0
            while core % 3 == 0:
                core //= 3
                v3 += 1
            core_count += core < q
            if core_best is None or core < core_best[0]:
                core_best = (core, start, stop, content, v2, v3)
            tested += 1
    require(tested == 5990256 and best is not None,
            'all 2448 times 2447 proper physical segments covered')
    distance, content, start, steps, segment_total = best
    require((start, steps, segment_total, content) == (300, 1265, 2005, 191),
            'minimum-ratio physical segment identity')
    require(1216*q*content < 1000*distance < 1217*q*content,
            'minimum-ratio exact rational interval')
    require(parity_count == 17 and core_count == 58684,
            'parity and two-three core refinements on all proper segments')
    require(core_best is not None and core_best[1:] == (788, 2066, 1, 61, 1) and
            0 < core_best[0] < q, 'exact core witness on the same source')
    print('All 5,990,256 segments of the matched physical counterexample checked.')
    return exps, nums, q, contents


def matched_congruence(exps, nums, q, contents):
    """All opposite-pair rectangles and the constructive modulus-780 repair."""
    size, half = len(exps), len(exps)//2
    zero = nonzero = tested = 0
    best = None
    for i in range(half):
        for j in range(i + 1, half):
            cuts = (i, j, i + half, j + half)
            edges = tuple(zip(cuts, cuts[1:] + cuts[:1]))
            gs = tuple(contents[u][v] for u, v in edges)
            tested += 1
            if len(set(gs)) == 1:
                zero += 1
                continue
            numerator = 0
            for (u, v), g in zip(edges, gs):
                require((nums[v]-nums[u]) % g == 0, 'rectangle exact common numerator')
                numerator += (nums[v]-nums[u])//g
            if numerator == 0:
                zero += 1
            else:
                nonzero += 1
                if best is None or abs(numerator) < best[0]:
                    best = (abs(numerator), cuts, gs)
    require((tested, zero, nonzero) == (748476, 498075, 250401),
            'complete opposite-pair rectangle coverage')
    require(best is not None and best[1:] == ((232, 323, 1456, 1547), (1, 5, 1, 13)) and
            18554*q < 1000*best[0] < 18555*q, 'raw nonzero rectangle minimum exceeds four')
    x, y, xbar, ybar = [Q(nums[i], q) for i in best[1]]
    require(xbar == (x-1)/2 and ybar == 4*y-1, 'actual opposite-pair affine matching')
    require(exps[231] % 2 == 1 and exps[322] % 2 == 1, 'actual incoming odd exponents')
    value = 146*y - 43*x - 17
    h = (y-x) + (xbar-y)/5 + (ybar-xbar) + (x-ybar)/13
    require(h == 2*value/65 and 603 < value < 604 and 0 < value < 780,
            'constructive strict matched congruence certificate')
    require((146*nums[323]-43*nums[232]-17*q) % 780 == 0,
            'the full-forcing cleared certificate is a multiple of 780')
    for u, v in zip(best[1], best[1][1:] + best[1][:1]):
        length = (v-u) % size
        _, total, constant = literal_data((exps+exps)[u:u+length])
        cleared_content = gcd(q*constant, 2**total - 3**length)
        require((nums[v]-nums[u]) % (2*cleared_content) == 0,
                'changed contents retain ordinary parity after clearing')
    length, total, constant = literal_data(exps[232:323])
    require((length, total, constant) == (91, 146, 5006361512413014077614595180853423443843937083),
            'fixed actual path for the matched linear form')
    root = Q(17*2**total - 146*constant, 146*3**length - 43*2**total)
    require(root.denominator == 1288013132484913780371144688471160409047689,
            'fixed-path zero is not an ordinary integer')
    for parameter in (4, 10, 16):
        local_x, local_y = 146*parameter + 3, 43*parameter + 1
        require(146*local_y - 43*local_x - 17 == 0 and local_x % 4 == 3 and
                local_x % 3 == local_y % 3 == 2 and local_y % 2 == 1 and
                ((local_x-1)//2-local_y) % 5 == 0 and
                (local_x-4*local_y+1) % 13 == 0, 'congruences alone allow local zeros')
    minimum = min(range(size), key=nums.__getitem__)
    prefix_exps = (exps + exps)[minimum:minimum + 29]
    sums = [0]
    for exponent in prefix_exps:
        sums.append(sums[-1] + exponent)
    slope_bound = sum(3**j * 2**(sums[-1]-sums[j]) for j in range(30))
    require(minimum == 1503 and sums[-1] == 45 and slope_bound == 7127305862851955 and
            q > slope_bound and q*4**30 > 4*(nums[minimum]+q)*3**30,
            'hard rational fixture already meets the L2187 large-denominator detector')
    print('All matched rectangles, the modulus-780 repair, clearing, and detector scope checked.')


def coupled_certificate(data):
    pads = data['matched_physical_counterexample']
    *_, exps, nums, q = closed_source(pads)
    cuts = (252, 282, 308, 1532)
    contents, terms, cleared_terms = [], [], []
    covered = 0
    for index, start in enumerate(cuts):
        stop = cuts[(index+1) % len(cuts)]
        length = (stop-start) % len(exps)
        segment = [exps[(start+j) % len(exps)] for j in range(length)]
        steps, total, constant = literal_data(segment)
        content = gcd(constant, 2**total-3**steps)
        difference = nums[stop]-nums[start]
        contents.append(content)
        terms.append(Q(difference, q*content))
        cleared_content = gcd(q*constant, 2**total-3**steps)
        require(difference % cleared_content == 0, 'cleared coupled term is integral')
        cleared_terms.append(Q(difference, cleared_content))
        covered += length
    value = sum(terms, Q(0))
    require(covered == len(exps) and contents == [1, 5, 1, 7],
            'four actual segments partition the same complete source')
    require(all(abs(term) > 1 for term in terms), 'each coupled term survives alone')
    require(-Q(376, 1000) < value < -Q(375, 1000),
            'nonzero strict coupled certificate on the physical counterexample')
    require(value == Q(28*(nums[282]-nums[308])+30*(nums[1532]-nums[252]), 35*q),
            'coupled four-value identity')
    require(value == (-3618822740984751290600649*Q(nums[252], q) +
                      17639401883377583605212985395) / 4332790137498830962146934784,
            'fixed transported mask agrees with its affine height expression')
    require(sum(cleared_terms, Q(0)).denominator == 1,
            'full-forcing integer clearing survives the coupled consumer')
    print('The four-segment repair and its full-forcing clearing checked.')


def native_cycle(start, multiplier, forcing):
    nums, exps = [], []
    current = start
    for _ in range(10000):
        if current in nums:
            require(current == start, 'native cycle returns to start')
            return nums, exps
        require(current > 0 and current % 2 == 1, 'native positive odd value')
        nums.append(current)
        value = multiplier*current + forcing
        require(value > 0, 'positive native successor')
        exponent = (value & -value).bit_length() - 1
        require(exponent >= 1, 'native positive exponent')
        exps.append(exponent)
        current = value >> exponent
    raise ValueError('native orbit exceeded its explicit check bound')


def check_all_physical(nums, q, exps, multiplier=3, forcing=1, ordinary=False):
    best = None
    tested = 0
    for start in range(len(exps)):
        power2 = power_m = 1
        constant = 0
        for length in range(1, len(exps)):
            exponent = exps[(start + length - 1) % len(exps)]
            constant = multiplier*constant + forcing*power2
            power2 <<= exponent
            power_m *= multiplier
            content = gcd(constant, power2 - power_m)
            require(content > 0 and content % 2 == 1, 'odd positive segment content')
            difference = abs(nums[(start + length) % len(nums)] - nums[start])
            if ordinary:
                require(q == 1 and difference % (2*content) == 0, 'native even normalized segment')
            ratio = Q(difference, q*content)
            if best is None or ratio < best[0]:
                best = (ratio, start, length, content)
            tested += 1
    return tested, best


def controls():
    segments = partitions = 0
    for multiplier, forcing, start in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17),
                                       (3, 5, 19), (3, 5, 23), (3, 5, 187),
                                       (3, 59, 133), (3, 59, 217)]:
        nums, exps = native_cycle(start, multiplier, forcing)
        reproduced, q = literal_values(Q(start), exps, multiplier, forcing)
        require(nums == reproduced and q == 1, 'native literal orbit')
        _, best = check_all_physical(nums, q, exps, multiplier, forcing, ordinary=True)
        require(best is not None and best[0] >= 2, 'native control survives parity strictness')
        terms = {}
        for i in range(len(exps)):
            for j in range(len(exps)):
                if i == j:
                    continue
                length, total, constant = literal_data((exps+exps)[i:i+(j-i) % len(exps)],
                                                       multiplier, forcing)
                content = gcd(constant, 2**total - multiplier**length)
                require((nums[j]-nums[i]) % (2*content) == 0, 'native partition term is even')
                terms[i, j] = (nums[j]-nums[i])//content
                segments += 1
        for count in (2, 3, 4):
            for cuts in combinations(range(len(exps)), count):
                value = sum(terms[i, j] for i, j in zip(cuts, cuts[1:] + cuts[:1]))
                require(value % 4 == 0, 'native normalized cyclic partition lies in four Z')
                partitions += 1
        length, total, constant = literal_data(exps, multiplier, forcing)
        delta = 2**total - multiplier**length
        require(constant == start*delta, 'native fixed block has K zero')
    require((segments, partitions) == (400, 3404), 'all native segment and partition controls')
    _, exps = native_cycle(187, 3, 5)
    require(exps == [1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 2, 3, 2, 1, 1, 1, 5],
            'offset-five normalized word')
    nums, q = literal_values(Q(187, 5), exps)
    tested, best = check_all_physical(nums, q, exps)
    require(q == 5 and min(nums) == 187 and len(set(nums)) == 17 and
            tested == 272 and best == (Q(6, 5), 0, 5, 211),
            'nonmatching physical supplier counterexample')
    values, exps = [27], []
    for _ in range(16):
        value = 3*values[-1] + 1
        exponent = (value & -value).bit_length() - 1
        values.append(value >> exponent)
        exps.append(exponent)
    require(values[-1] == 593, 'ordinary transient endpoint')
    tested = 0
    for start in range(16):
        for stop in range(start + 1, 17):
            length, total, constant = literal_data(exps[start:stop])
            content = gcd(constant, 2**total - 3**length)
            require((values[stop] - values[start]) % content == 0, 'transient segment divisibility')
            tested += 1
    require(tested == 136, 'all transient segments checked')
    print('Nine native cycles, the unmatched rational counterexample, and the transient checked.')


def decoder(constant, length, total):
    if length == 0:
        return () if constant == 0 and total == 0 else None
    if constant < 1 or total < length:
        return None
    used = 0
    result = []
    for remaining in range(length - 1, 0, -1):
        constant -= 3**remaining
        if constant <= 0:
            return None
        exponent = (constant & -constant).bit_length() - 1
        if exponent < 1 or used + exponent > total - remaining:
            return None
        result.append(exponent)
        used += exponent
        constant >>= exponent
    if constant != 1 or total - used < 1:
        return None
    result.append(total - used)
    return tuple(result)


def forced_target(start, pads, end):
    length, total, constant = source(pads)
    ratio = end[0]/start[0]
    numerator, denominator = ratio.as_integer_ratio()
    v2 = v3 = 0
    for prime in (2, 3):
        valuation = 0
        while numerator % prime == 0:
            numerator //= prime
            valuation += 1
        while denominator % prime == 0:
            denominator //= prime
            valuation -= 1
        if prime == 2:
            v2 = valuation
        else:
            v3 = valuation
    require(numerator == denominator == 1, 'forced target slope has only two and three')
    target_length, target_sum = length + v3, total - v2
    slope = ratio * Q(3**length, 2**total)
    intercept = end[0]*Q(constant, 2**total) + end[1] - slope*start[1]
    target_constant = intercept * Q(2)**target_sum
    decoded = None
    if target_constant.denominator == 1 and target_length >= 0 and target_sum >= 0:
        decoded = decoder(target_constant.numerator, target_length, target_sum)
    return target_length, target_sum, target_constant, decoded


def local_repairs():
    left = (Q(485), Q(484))
    right = (Q(3182085, 4194304), Q(-1012219, 4194304))
    target = [8, 2, 2, 1, 2, 1, 1, 2, 1, 1, 2, 2, 2, 1, 2, 4, 5]
    length, total, constant = literal_data(target)
    offset = constant + 2**total - 3**length
    require((length, total) == (17, 39), '485 local edge counts')
    require(right[0]*Q(3**9, 2**17) == Q(485*3**17, 2**39) and
            right[0]*Q(258*755, 2**17) == Q(offset, 2**39),
            '485 edge symbolic slope and offset coefficients')
    for pad in (0, 1, 2, 17):
        _, _, _, decoded = forced_target(left, [pad, 1], right)
        require(decoded == tuple([1]*pad + target), '485 literal edge sample')
    complement = [5, 0] + [3]*51 + [6, 0, 0, 0, 0, 1]
    length, total, constant, decoded = forced_target(right, complement, left)
    require((length, total) == (393, 615) and constant.denominator > 1 and decoded is None,
            '485 actual complement has nonintegral forced numerator')
    o = (Q(944, 81), Q(-139, 81))
    j = (Q(118, 81), Q(13, 81))
    k = (Q(1888, 729), Q(-197, 729))
    def variable(pad):
        return Q(7552, 3**(pad + 5)), Q(-59, 3**(pad + 5))
    for pad, following in [(6, [0, 0, 0, 0, 1]), (7, [1]), (5, [0] + [3]*51)]:
        for end in (o, j, k):
            *_, decoded = forced_target(variable(pad), following, end)
            require(decoded is None, 'actual E boundary recovery fails')
    for pad, following in [(4, [2, 0, 0, 3]), (6, [0, 0, 2, 0, 0, 3])]:
        *_, decoded = forced_target(variable(pad), following, j)
        require(decoded is not None, 'retained E recovery positive control')
    print('The symbolic 485 edge, its failed complement, and actual E-boundary limits checked.')


def repetition_calibrations(data):
    pads = data['repetition_poor_calibration']
    length, total, constant, delta, _, exps, nums, q = closed_source(pads)
    require(len(pads) == 179 and sum(pads) == 508 and (length, total) == (1224, 1940),
            'repetition-poor source totals')
    require(delta % 43 == 0 and delta % 1849 != 0 and ((constant+delta)//258) % 43 != 0,
            'repetition-poor source remains in the exact missing-43 branch')
    require(2294*q < min(nums) < 2295*q and 415057426*q < max(nums) < 415057427*q,
            'repetition-poor full physical range')
    size = len(pads)
    word = pads * 4
    largest = 0
    for start in range(size, 2*size):
        for repeat_length in range(size - 1):
            middle = word[start + repeat_length]
            if middle > word[start-1] + word[start + 2*repeat_length + 1]:
                continue
            if word[start:start+repeat_length] != word[start+repeat_length+1:start+2*repeat_length+1]:
                continue
            half_sum = middle + sum(word[start:start+repeat_length]) + 8*(repeat_length+1)
            require(repeat_length == 0, 'no repetition with two or more returns in a half')
            largest = max(largest, half_sum)
    require(largest == 13, 'all proper cyclic gapped repetitions covered')
    modified = [2, 3, 4, 3] + H[4:]
    _, _, c, d, _, es, ns, denominator = closed_source(modified)
    require(d % 43 == 0 and d % 1849 != 0 and ((c+d)//258) % 43 != 0 and
            215*denominator < min(ns) < 216*denominator, 'projected-offset complete calibration')
    ell, exponent_sum, segment_constant = literal_data(es[:28])
    content = gcd(segment_constant, 2**exponent_sum - 3**ell)
    require((ell, exponent_sum, content) == (28, 44, 4235) and
            content == 2**11 + 3**7 and 0 < abs(ns[28]-ns[0]) < content*denominator,
            'unequal-map projected cancellation supplies an actual strict content witness')
    print('Repetition-poor and projected-offset complete source calibrations checked.')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads((ASSETS / 'fixtures.json').read_text())
    offset_identities()
    ordered_family()
    unbounded_scope()
    anchor_counterexample(data)
    higher_order(data)
    matched = matched_physical_counterexample(data)
    matched_congruence(*matched)
    coupled_certificate(data)
    controls()
    local_repairs()
    repetition_calibrations(data)
    check_ordinary_returns(require)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
