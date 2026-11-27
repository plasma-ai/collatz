"""Check global peak descent, native cut states and their scope boundaries.

Run from the repository root:
    uv run --no-sync python wiki/research/models_computation/native_offset_descent/global_peak/evidence/main.py

Only exact integers and Fraction are used. Inputs are the words and affine
rows below, assets/binary_guard.txt and assets/additive_controls.json. No
discovery output is read. All
obligations remain active under python -O. The symbolic certificates cover
the stated half-lines; finite examples do not prove universal source coverage
or the analytic unboundedness assertion. Expected runtime: under a minute.
"""

import json
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
P = (1, 1, 1, 1, 4)
Q = (1, 1, 2, 2, 1, 2, 2)
W = (1, 2, 1, 3, 1)
G = (1, 2, 3, 1, 2, 1, 1)
R = (1, 2, 2)
T = (2, 1, 2, 2, 1, 2, 1)
I = (3, 1)
J = (2, 2, 1)
K = (2, 1, 1, 2, 2, 1, 2, 1)
HQ = (F(4187, 2048), F(12995, 2048))
HR = (F(4187, 3888), F(9511, 3888))
FQ = (F(2187, 2048), F(3443, 2048))
FR = (F(27, 32), F(23, 32))


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def v2(value):
    value = F(value)
    if not value:
        raise ValueError('valuation of zero')
    n, d = abs(value.numerator), value.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()


def numerator(word):
    power, total = 1, 0
    for a in word:
        total = 3 * total + power
        power <<= a
    return total


def phase_numerators(word):
    denominator = (1 << sum(word)) - 3**len(word)
    require(denominator > 0, 'positive cyclic denominator')
    first = numerator(word)
    value, labels = first, []
    for a in word:
        labels.append(value)
        raw = 3 * value + denominator
        require(v2(raw) == a, 'exact cyclic native valuation')
        value = raw >> a
    require(value == first, 'exact rational cycle closure')
    return denominator, labels


def trace(start, word):
    x, labels = F(start), [F(start)]
    for a in word:
        require(x > 0 and v2(x) == 0, 'positive odd path input')
        require(v2(3 * x + 1) == a, 'exact path valuation')
        x = (3 * x + 1) / 2**a
        labels.append(x)
    return labels


def cylinder(word):
    total = sum(word)
    modulus = 1 << (total + 1)
    residue = ((1 << total) - numerator(word)) * pow(3**len(word), -1, modulus)
    residue %= modulus
    require(0 < residue < modulus and residue % 2, 'odd cylinder representative')
    return residue, modulus


def lines(word, cut=(F(1), F(0))):
    s, t = map(F, cut)
    rows = []
    for a in word:
        rows.append((3 * s, 3 * t + 1))
        s, t = 3 * s / 2**a, (3 * t + 1) / 2**a
    return rows, (s, t)


def affine(word):
    return lines(word)[1]


def compose(left, right):
    return left[0] * right[0], left[0] * right[1] + left[1]


def inverse(row):
    return 1 / row[0], -row[1] / row[0]


def at(row, x):
    return row[0] * x + row[1]


def dominates(top, bottom, lower):
    return top[0] >= bottom[0] and at(top, lower) >= at(bottom, lower)


def envelope(rows, top, lower):
    require(top in rows, 'displayed block maximum is an actual production')
    for row in rows:
        require(dominates(top, row, lower), 'complete affine half-line envelope')


def whole(denominator, labels):
    return F(3 * max(labels) + denominator, denominator)


def pq_checks():
    f = F(211, 13)
    cut = (F(2), F(-3))
    tops = {
        P: (F(243, 16), F(211, 16)),
        Q: (F(27, 4), F(19, 4)),
        W: (F(81, 8), F(-79, 8)),
        G: (F(9), F(-11)),
    }
    for word in (P, Q, W, G):
        rows, _ = lines(word, cut if word in (W, G) else (F(1), F(0)))
        envelope(rows, tops[word], f)
    require(compose(affine(W), cut) == compose(cut, affine(P)), 'P/W identity')
    require(compose(affine(G), cut) == compose(cut, affine(Q)), 'Q/G identity')
    require(dominates(tops[P], tops[Q], f), 'global source P peak')
    require(dominates(tops[W], tops[G], f), 'global target W peak')
    require(dominates(tops[G], tops[Q], f), 'local Q-to-G charge increases')
    require((tops[P][0] - tops[W][0], tops[P][1] - tops[W][1])
            == (F(81, 16), F(369, 16)), 'strict P/Q height gap')
    xs, ys = trace(95, P), trace(187, W)
    require(xs == [95, 143, 215, 323, 485, 91], 'integer P path')
    require(ys == [187, 281, 211, 317, 119, 179], 'integer W path')
    require(max(3*x+1 for x in xs[:-1]) == 1456, 'P whole charge')
    require(max(3*y+1 for y in ys[:-1]) == 952, 'W whole charge')
    count = 0
    for inds in combinations(range(7), 3):
        flags = set(inds)
        source = sum((Q if j in flags else P for j in range(7)), ())
        target = sum((G if j in flags else W for j in range(7)), ())
        d, ns = phase_numerators(source)
        dt, nt = phase_numerators(target)
        require(d == dt, 'P/Q type preserved')
        cuts, index = [], 0
        for j in range(7):
            u = F(ns[index], d)
            require(u > f and F(nt[index], d) == 2*u-3, 'P/Q cyclic cut identity')
            cuts.append(u)
            index += 7 if j in flags else 5
        u = max(cuts)
        require(whole(d, ns) == (243*u+211)/16, 'P/Q exact source maximum')
        require(whole(d, nt) == (81*u-79)/8 < whole(d, ns), 'P/Q global descent')
        count += 1
    require(count == 35, 'all arrangements in the stated P/Q calibration')


def family_checks():
    f, g = F(211, 13), -F(3443, 139)
    for p, q, source_floor, target_floor in ((4, 3, 549, 652), (29, 23, 26367, 31251)):
        d, ns = phase_numerators(W*p + G*q)
        dt, nt = phase_numerators(P*p + Q*q)
        aa, bb = F(243, 256)**p, F(2187, 2048)**q
        require(d == dt and aa*bb < 1, 'balanced family has positive common denominator')
        u = f + (bb-1)*(f-g)/(1-aa*bb)
        v = f + aa*(bb-1)*(f-g)/(1-aa*bb)
        require(F(nt[0], d) == u and F(nt[5*p], d) == v > f, 'exact family cut formula')
        require(F(ns[0], d) == 2*u-3, 'reverse expanding-cut relation')
        require(whole(d, ns) == (81*u-79)/8, 'family W/G whole maximum')
        require(whole(d, nt) == (243*u+211)/16 > whole(d, ns), 'family height increase')
        require(min(ns)//d == source_floor and min(nt)//d == target_floor,
                'exact minimum floors of retained family members')
    d, ns = phase_numerators(W)
    dt, nt = phase_numerators(P)
    require(d == dt == 13 and min(ns) > 9*d and min(nt) > 9*d,
            'small all-labels-above-nine rational counterexample')
    require(whole(d, ns) == F(2008, 13) and whole(d, nt) == F(3376, 13),
            'small reverse-family whole maxima')


def rq_symbolic_checks():
    require(affine(R) == FR and affine(Q) == FQ, 'source block maps')
    for word, left, source, right in (
        (T, HQ, FQ, HQ), (I, HQ, FQ, HR),
        (J, HR, FR, HR), (K, HR, FR, HQ),
    ):
        require(compose(affine(word), left) == compose(right, source),
                'exact two-state transition identity')
    require((len(I)-len(Q), sum(I)-sum(Q)) == (-5, -7), 'QR type potential')
    require((len(K)-len(R), sum(K)-sum(R)) == (5, 7), 'RQ type potential')
    qres, qmod = cylinder(Q)
    require((qres, qmod) == (1095, 4096), 'native Q cylinder')
    require(at(HQ, qres) == 2245 and HQ[0]*qmod == 8374, 'integral odd Q state')
    suffix = (2, 2, 1, 2, 2)
    rho = numerator(suffix)*pow(1 << sum(suffix), -1, 243) % 243
    rr, mm = cylinder(R)
    start = rr + mm*((rho-rr)*pow(mm, -1, 243) % 243)
    require((rho, rr, mm, start, mm*243) == (199, 43, 64, 3115, 15552),
            'incoming suffix and outgoing R cylinder CRT')
    require(at(HR, start) == 3357 and HR[0]*(mm*243) == 16748,
            'integral odd R state')
    r, threshold = F(23, 5), F(6838, 187)
    envelope(lines(R)[0], (F(9, 2), F(5, 2)), r)
    envelope(lines(Q)[0], (F(27, 4), F(19, 4)), r)
    source_top = (F(512, 81), -F(476, 81))
    qi = inverse(FQ)
    require(compose((F(27, 4), F(19, 4)), qi) == source_top,
            'source global Q peak')
    require(dominates(source_top, (F(9, 2), F(5, 2)), r), 'Q peak dominates R')
    bounds = (
        (T, compose(HQ, compose(qi, qi)), (F(1071872, 177147), F(709516, 177147))),
        (I, compose(HQ, qi), (F(4187, 729), F(7567, 729))),
        (J, HR, (F(4187, 1296), F(10807, 1296))),
        (K, HR, (F(4187, 768), F(14455, 768))),
    )
    global_top = bounds[0][2]
    crossings, count = [], 0
    for word, cut, top in bounds:
        rows, _ = lines(word, cut)
        envelope(rows, top, threshold)
        for row in rows:
            require(dominates(global_top, row, threshold), 'global target envelope')
            slope, intercept = source_top[0]-row[0], source_top[1]-row[1]
            require(slope > 0, 'strict source-target slope gap')
            crossings.append(-intercept/slope)
            count += 1
    require(count == 20 and max(crossings) == threshold, 'all twenty production thresholds')
    require((source_top[0]-global_top[0], source_top[1]-global_top[1])
            == (F(47872, 177147), -F(1750528, 177147)), 'global height gap')
    require(start > threshold and at(FQ, qres) == 1171 > threshold,
            'ordinary floors imply strict descent')


def rq_replacement(types):
    index = next(i for i in range(len(types)) if types[i] == 'Q' and types[i-1] == 'R')
    types = types[index:] + types[:index]
    source, target = (), ()
    for i, flag in enumerate(types):
        nxt = types[(i+1) % len(types)]
        source += Q if flag == 'Q' else R
        target += {('Q', 'Q'): T, ('Q', 'R'): I,
                   ('R', 'R'): J, ('R', 'Q'): K}[flag, nxt]
    d, ns = phase_numerators(source)
    dt, nt = phase_numerators(target)
    require(d == dt and len(source) == len(target) and sum(source) == sum(target),
            'cyclic two-state type preservation')
    require(F(nt[0], d) == at(HQ, F(ns[0], d)), 'two-state rational closure')
    index, cuts = 0, []
    for flag in types:
        cuts.append(F(ns[index], d))
        index += len(Q if flag == 'Q' else R)
    u = max(cuts)
    require(whole(d, ns) == (512*u-476)/81, 'R/Q exact source peak')
    return d, ns, nt, u


def rq_example_checks():
    threshold = F(6838, 187)
    count, decreases, increases = 0, 0, 0
    for p, q in ((1, 1), (2, 5), (3, 7)):
        for inds in combinations(range(p+q), q):
            flags = set(inds)
            types = ''.join('Q' if i in flags else 'R' for i in range(p+q))
            d, ns, nt, u = rq_replacement(types)
            count += 1
            if u > threshold:
                require(max(nt) < max(ns), 'rational R/Q descent above threshold')
                require(whole(d, nt) <= (1071872*u+709516)/177147,
                        'rational global envelope calibration')
                decreases += 1
            elif max(nt) > max(ns):
                increases += 1
    require((count, decreases, increases) == (143, 141, 2), 'specified R/Q arrangements')
    for p, q in ((2, 5), (3, 7), (9, 23)):
        d, ns, nt, u = rq_replacement('R'*p+'Q'*q)
        require(u > threshold and max(nt) < max(ns), 'grouped R/Q calibrations')
    d, ns, nt, u = rq_replacement('RQ')
    require(u == F(160477, 6487) < threshold, 'low rational cut')
    require(whole(d, ns) == F(976252, 6487) and whole(d, nt) == F(996988, 6487),
            'rational R/Q height-increase boundary')
    for k, j, expected in (
        (1, 1, (146818119, 132285511, 300159901, 270448949, 991022308, 900479704)),
        (1, 3, (67448882247, 43264824391, 137894760733, 88452060419,
                455279955172, 413684282200)),
        (3, 2, (26920193771758663, 23337925304222791,
                55036548497242937, 47712838500381269,
                207214248876362980, 198355294934918116)),
    ):
        source, target = Q*k+R*j, T*(k-1)+I+J*(j-1)+K
        start, _ = cylinder(source+Q)
        xs, ys = trace(start, source), trace(at(HQ, start), target)
        require(all(y.denominator == 1 and y > 0 and y.numerator % 2 for y in ys),
                'actual ordinary target run')
        require(ys[-1] == at(HQ, xs[-1]), 'actual ordinary endpoint identity')
        actual = (xs[0], xs[-1], ys[0], ys[-1],
                  max(3*x+1 for x in xs[:-1]), max(3*y+1 for y in ys[:-1]))
        require(actual == expected, 'retained finite native run and all charges')


def repair_boundary_checks():
    source = (1, 1, 1, 3, 2, 1, 1, 1)
    target = (2, 1, 1, 1, 1, 1, 1, 2)
    xs, ys = trace(335, source), trace(169, target)
    require(xs == [335, 503, 755, 1133, 425, 319, 479, 719, 1079], 'carry escape source')
    require(ys == [169, 127, 191, 287, 431, 647, 971, 1457, 1093], 'carry escape target')
    require(max(3*x+1 for x in xs[:-1]) == 3400
            and max(3*y+1 for y in ys[:-1]) == 4372, 'carry prefix height escape')
    w, offset = 1, F(3)
    for j, (a, b) in enumerate(zip(source, target)):
        offset = (3*offset + F(2)**w - 1)/2**a
        w += b-a
        require(ys[j+1] == (xs[j+1]+offset)/F(2)**w, 'exact synchronized carry update')
    require((w, offset) == (0, 14), 'carry escape endpoint state')
    # A one-state descent exists rationally but need not preserve the reduced denominator.
    c = (1, 2, 1, 2, 1, 2, 2)
    h = (F(68, 63), -F(23, 63))
    require(compose(affine(R), h) == compose(h, FR), 'one-state R identity')
    require(compose(affine(c), h) == compose(h, FQ), 'one-state Q identity')
    d, ns = phase_numerators(R*3+Q*7)
    dt, nt = phase_numerators(R*3+c*7)
    require(d == dt and F(nt[0], d) == at(h, F(ns[0], d)), 'resonant one-state identity')
    require(d % 7 == 0 and d % 49 != 0 and ns[0] % 49 == 0,
            'resonance has v7(D)=1 and v7(N)>=2')
    require(d//gcd(d, ns[0]) == d//7 and d//gcd(d, nt[0]) == d,
            'one-state resonant denominator loss')
    require(min(ns) > 215*d, 'resonance persists above low-label cutoffs')
    # Removing the factor seven leads to a preperiodic negative anchor.
    path = [-5711, -8497, -3169, -1171, -1687, -2461, -1811,
            -2647, -3901, -2891, -4267, -6331, -9427, -14071,
            -21037, -15743, -23545, -2203, -3235, -4783, -7105]
    require(len(set(path)) == 21, 'negative anchor path has distinct phases')
    for j, x in enumerate(path):
        raw = 3*x+139
        y = raw//2**v2(raw)
        require(y == (path[j+1] if j+1 < len(path) else path[7]), 'exact negative anchor merge')
    for u in (95, 1095):
        require((v2(3*u+1), v2(5*u+1), v2(3*u-1)) == (1, 2, 2),
                'native cylinder separates both control maps')


def binary_guard_checks():
    word = tuple(map(int, (Path(__file__).parent/'assets'/'binary_guard.txt').read_text().strip()))
    require((len(word), sum(word), set(word)) == (306, 485, {1, 2}), 'binary witness input')
    d, ns = phase_numerators(word)
    require(gcd(d, ns[0]) == 1 and min(ns)//d == 10591, 'binary reduced denominator and minimum')
    failures = []
    for j, value in enumerate(ns):
        for size in range(1, len(word)+1):
            prefix = tuple(word[(j+i) % len(word)] for i in range(size))
            residue, modulus = cylinder(prefix)
            floor = residue+modulus if residue == 1 else residue
            if value < floor*d:
                failures.append(size)
                break
        else:
            raise ValueError('binary witness unexpectedly passes all floors')
    require(min(failures) == 8 and max(failures) == 19,
            'all seven-edge floors pass but finite longer floors fail')
    powers = [3**j for j in range(len(word))]
    exponent_total = sum(word)

    def decodes(value):
        used = 0
        for j in range(len(word)-1, 0, -1):
            if value <= powers[j]:
                return False
            z = value-powers[j]
            a = (z & -z).bit_length()-1
            used += a
            if a < 1 or used >= exponent_total:
                return False
            value = z >> a
        return value == 1

    own, candidates = set(ns), 0
    for value in ns:
        for lam in range(1, 16, 2):
            for offset in range(-127, 128):
                z = lam*value+offset*d
                if z <= 0:
                    continue
                y = z >> ((z & -z).bit_length()-1)
                if y in own:
                    continue
                candidates += 1
                if decodes(y):
                    require(False, 'unexpected bounded binary word partner')
    require(candidates == 623322, 'complete stated finite binary-partner search has no hit')


def additive_control_checks():
    rows = json.loads((Path(__file__).parent/'assets'/'additive_controls.json').read_text())
    bounds = {61: (235, 33257, 41, 66), 251: (1445, 319051, 50, 80),
              283: (821, 23291, 45, 73)}

    def step(x, constant):
        raw = 3*x+constant
        exponent = (raw & -raw).bit_length()-1
        return raw >> exponent, exponent

    for row in rows:
        k, word = row['k'], tuple(row['word'])
        low, high, n, total = bounds[k]
        d, ns = phase_numerators(word)
        require((len(word), sum(word)) == (n, total), 'additive control type')
        labels = [F(k*value, d) for value in ns]
        require(all(x.denominator == 1 for x in labels), 'additive control integral labels')
        labels = [int(x) for x in labels]
        require((min(labels), max(labels)) == (low, high), 'additive control extrema')
        require(gcd(low, k) == 1 and low > k and d//gcd(ns[0], d) == k,
                'primitive normalized control denominator')
        require(all(step(x, k) == (labels[(j+1) % n], word[j])
                    for j, x in enumerate(labels)), 'exact additive-control cycle')
        # Exhaust the finite graph in positive odd labels at most high.
        seen, qualifying = set(), []
        for start in range(1, high+1, 2):
            if start in seen:
                continue
            path, positions, x = [], {}, start
            while x <= high and x not in seen and x not in positions:
                positions[x] = len(path)
                path.append(x)
                x, _ = step(x, k)
            if x in positions:
                cycle = path[positions[x]:]
                exponents = [step(z, k)[1] for z in cycle]
                if (min(cycle) > k and gcd(min(cycle), k) == 1
                        and 3**len(cycle) < 2**sum(exponents) < 4**len(cycle)):
                    qualifying.append(set(cycle))
            seen.update(path)
        require(qualifying == [set(labels)], 'least qualifying cycle in the stated finite graph')
        own = set(labels)
        for x in labels:
            for lam in range(1, 16, 2):
                for offset in range(-127, 128):
                    z = lam*x+offset*k
                    if z <= 0:
                        continue
                    start = z >> ((z & -z).bit_length()-1)
                    if start in own:
                        continue
                    y, used = start, 0
                    for _ in word:
                        y, a = step(y, k)
                        used += a
                        if used >= total and y != start:
                            break
                    if (y, used) == (start, total):
                        require(False, 'unexpected bounded additive-control partner')
        require(True, 'complete stated additive-control partner search has no hit')
    require({row['k'] for row in rows} == set(bounds), 'all three additive controls retained')


def order_checks():
    hits = []
    for n in range(3, 61):
        for exponent in range((3**n).bit_length(), 2*n):
            d = (1 << exponent)-3**n
            if d <= 1:
                continue
            for b in range(1, 4*exponent+1, 2):
                if pow(2, b, d) == 1:
                    require(v2(n) > v2(exponent), 'necessary odd-order valuation filter')
                    hits.append((n, exponent, b))
                    break
    require(hits == [(4, 7, 23)], 'bounded odd-order calibration only')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    pq_checks()
    family_checks()
    rq_symbolic_checks()
    rq_example_checks()
    repair_boundary_checks()
    binary_guard_checks()
    additive_control_checks()
    order_checks()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
