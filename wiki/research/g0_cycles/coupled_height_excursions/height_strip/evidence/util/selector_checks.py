"""Exact boundary arithmetic and forcing-error witnesses; no unit supplier is inferred."""

import itertools
import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path


def run_checks(common, strip_inputs):
    need, rho = common['need'], common['rho']
    cycle, profile = common['cycle'], common['profile']
    trajectory, compositions = common['trajectory'], common['compositions']
    primitive, rotate, v2 = common['primitive'], common['rotate'], common['v2']
    coordinates = common['coordinates']
    root = Path(__file__).resolve().parents[1]
    inputs = json.loads((root / 'assets/selector_witnesses.json').read_text())
    controls = json.loads((root.parents[1] / 'evidence/assets/control_words.json').read_text())

    def exact_path(x, word):
        values = [x]
        for e in word:
            num = 3 * x + 1
            need(num % (1 << e) == 0 and (num >> e) % 2 == 1, 'exact ordinary prescribed step')
            x = num >> e
            values.append(x)
        return values

    def window(t, a, h, x, y):
        X, e = trajectory(x, t)
        Y, f = trajectory(y, t)
        need(sum(e) == a + h and sum(f) == a - h, 'boundary exact half totals')
        p, P = 3 ** t, 1 << a
        D, M = P - p, P + p
        S, n = x + (1 << h) * y, x - (1 << h) * y
        G = (1 << h) * rho(f) - rho(e)
        Ut = (1 << h) * X[-1] - Y[-1]
        delta, eta = y - X[-1], F(Y[-1], 1 << h) - y
        need(S == (1 << h) * X[-1] + Y[-1], 'ordinary boundary S closes')
        need(D * S == rho(e) + (1 << h) * rho(f), 'boundary S numerator')
        need(-S < n < S and (M * n - G) % (1 << (a + h + 2)) == 0, 'boundary residue window')
        need(P * Ut == p * n - G, 'boundary difference unrolling')
        need(M * n - G == -(1 << (a + h + 1)) * delta, 'exact closing defect')
        need(n * Ut == (1 << (2 * h)) * (delta * delta - eta * eta), 'boundary distance identity')
        return X, Y, e, f, delta

    # Complete finite window enumeration; no large-start truncation is used here.
    counts = [0, 0, 0, 0]
    for t in range(2, 7):
        for a in range((3 ** t).bit_length(), 2 * t):
            p, P = 3 ** t, 1 << a
            D, M = P - p, P + p
            C = 3 ** (t - 1) + (1 << (a - t)) * (2 * 3 ** (t - 1) - (1 << t))
            for h in range(a - t + 1):
                Q = 1 << (a + h + 2)
                for e in compositions(a + h, t):
                    ce = rho(e)
                    for f in compositions(a - h, t):
                        cf = rho(f)
                        counts[0] += 1
                        if (ce + (1 << h) * cf) % D:
                            continue
                        S, G = (ce + (1 << h) * cf) // D, (1 << h) * cf - ce
                        counts[1] += 1
                        need(D * S < p * (1 << (a - t)) * ((1 << h) + 1), 'strict boundary size bound')
                        need(D * S <= C * ((1 << h) + 1), 'sharp boundary size bound')
                        n0 = G * pow(M, -1, Q) % Q
                        kmin, kmax = (-S - n0) // Q + 1, (S - 1 - n0) // Q
                        for k in range(kmin, kmax + 1):
                            n = n0 + k * Q
                            need((S + n) % 2 == 0 and (S - n) % (1 << (h + 1)) == 0,
                                 'window inverse divisions')
                            x, y = (S + n) // 2, (S - n) // (1 << (h + 1))
                            need(x > 0 and y > 0 and x % 2 == y % 2 == 1, 'positive odd inverse pair')
                            X, Y = exact_path(x, e), exact_path(y, f)
                            window(t, a, h, x, y)
                            counts[2] += 1
                            counts[3] += n * ((1 << h) * X[-1] - Y[-1]) < 0
    need(counts == [272698, 681, 12, 0], 'complete small-window census')

    # Disjoint paths and a finite arc with both ranks attained.
    for item in inputs['boundary_paths']:
        t, a, h, x, y = (item[k] for k in ('t', 'a', 'h', 'x', 'y'))
        X, Y, e, f, delta = window(t, a, h, x, y)
        if t == 5:
            need(X == [19, 29, 11, 17, 13, 5] and Y == [27, 41, 31, 47, 71, 107],
                 'exact disjoint paths')
            need(not set(X).intersection(Y) and min(X + Y) > 1, 'disjointness above one')
            continue
        if x == 2369:
            need(delta == -486, 'backward arc defect')
            xx, yy, hh = x, y, h
            exts, eyts = e + f, f + e
            for j in range(-1, -6, -1):
                ex, ey = exts[j % (2 * t)], eyts[j % (2 * t)]
                nx, ny = (1 << ex) * xx - 1, (1 << ey) * yy - 1
                need(nx % 3 == ny % 3 == 0, 'compatible ordinary inverse pair')
                xx, yy, hh = nx // 3, ny // 3, hh - ey + ex
                need(xx > 0 and yy > 0 and xx % 2 == yy % 2 == 1, 'positive odd inverse pair')
            need((hh, xx, yy) == (4, 2493, 27), 'five inverse shifts reach retained root')
            ex, ey = exts[-6 % (2 * t)], eyts[-6 % (2 * t)]
            need(((1 << ex) * xx - 1) % 3 != 0 or ((1 << ey) * yy - 1) % 3 != 0,
                 'sixth inverse shift fails')
        else:
            need(delta == -128, 'forward arc defect')
            xx, yy = X[-1], Y[-1]
            E = Fprefix = 0
            for j in range(t):
                E += e[j]
                Fprefix += f[j]
                nx, ex = trajectory(xx, 1)
                ny, ey = trajectory(yy, 1)
                expected = Fprefix + 1 <= v2(abs(delta)) and E + 1 <= v2(abs(delta)) + h
                actual = ex[0] == f[j] and ey[0] == e[j]
                need(actual == expected, 'exact dyadic continuation bound')
                if not actual:
                    need(j == 5, 'forward continuation stops at six')
                    break
                xx, yy = nx[-1], ny[-1]
                need(F(xx - Y[j + 1]) == F(-3 ** (j + 1) * delta, 1 << Fprefix),
                     'first seam discrepancy')
                need(F(yy - X[j + 1]) == F((1 << h) * 3 ** (j + 1) * delta, 1 << E),
                     'second seam discrepancy')
            else:
                need(False, 'finite forward seam must stop in this fixture')

    def source_data(w, d):
        t, a, hh, alpha, H = profile(w)
        xs = cycle(w, d)
        need(primitive(w) and len(set(xs)) == len(w), 'primitive source control')
        h = hh[:t + 1]
        R = [(1 << max(-h[i], 0)) * xs[i % (2 * t)] for i in range(t + 1)]
        T = [(1 << max(h[i], 0)) * xs[(i + t) % (2 * t)] for i in range(t + 1)]
        U = [r - z for r, z in zip(R, T)]
        need(all(U) and U[-1] == -U[0], 'nonzero antiperiodic difference')
        return t, a, alpha, H, h, R, T, U, xs

    def maximum(w, d=1):
        t, a, alpha, H, h, R, T, U, xs = source_data(w, d)
        D = (1 << a) - 3 ** t
        q = [max(-h[i], 0) if R[i] > T[i] else max(h[i], 0) for i in range(t + 1)]
        z = [max(R[i], T[i]) / (1 << q[i]) for i in range(t + 1)]
        v = [alpha[i] + q[i + 1] - q[i] for i in range(t)]
        J = [i for i in range(t) if U[i] * U[i + 1] < 0]
        need(q[-1] == q[0] and z[-1] == z[0], 'maximum candidate closes')
        need(min(v) >= 1 and sum(v) == a and len(J) % 2 == 1, 'positive maximum word and odd crossings')
        C = [(1 << alpha[i]) * abs(U[i + 1]) if i in J else F(0) for i in range(t)]
        for i in range(t):
            need((1 << v[i]) * z[i + 1] == 3 * z[i] + d + C[i], 'literal maximum forcing error')
            need(i not in J or q[i] == 0, 'upward crossing starts at zero normalization')
        Omega = sum(3 ** (t - 1 - i) * (1 << sum(v[:i])) * C[i] for i in range(t))
        target = cycle(v, d)
        need(D * z[0] == d * rho(v) + Omega and Omega > 0, 'global maximum error identity')
        need(all(y < zz for y, zz in zip(target, z)), 'strict phasewise rational decrease')
        if all(x.denominator == 1 for x in xs):
            need(Omega.denominator == 1, 'ordinary global error')
            need((d * rho(v) % D == 0) == (int(Omega) % D == 0), 'ordinary maximum criterion')
            if len(J) == 1:
                need((d * rho(v) % D == 0) == (int(abs(U[J[0] + 1])) % D == 0),
                     'single-crossing exact criterion')
        return v, J, U, xs, target, Omega

    expected = {
        'W1016': (6487, 6487, 78732),
        'W2337': (43295774645, 43295774645, 52242776064),
        'W915': (2617, 13085, 31104),
        'L1081': (499, 13, None),
        'L1077': (37338417127, 84997, None),
    }
    for name, w in controls['words'].items():
        v, J, U, xs, target, Omega = maximum(w)
        den, target_den, error = expected[name]
        need(xs[0].denominator == den and target[0].denominator == target_den, 'control denominator distinction')
        if error is not None:
            need(Omega == error and len(J) == 1 and abs(U[J[0] + 1]) == 1, 'unit outgoing difference control')
        _, _, _, _, S, diffs = coordinates(w)
        if name in ('W1016', 'W2337', 'W915'):
            need(all(u.denominator == 1 for u in diffs) and all(s.denominator > 1 for s in S),
                 'ordinary U does not supply ordinary S')
        if name == 'L1081':
            need(all(s.denominator == 1 for s in S) and any(u.denominator != 1 for u in diffs),
                 'ordinary S does not supply ordinary U')
        if name == 'W915':
            need(min(xs) == F(4199, 2617) and gcd(int(Omega), (1 << 15) - 3 ** 9) == 1,
                 'above-one rational U obstruction')

    # Complete padded comparison box, including the two failed maximum transfers.
    family, transfers = 0, 0
    for u in range(1, 5):
        for z in range(2, 6):
            for B in ([], [1], [2], [1] * 6, [1] * 10, [1] * 20, [1, 2, 1], [3, 1, 2]):
                P, Q = [u, 4, 1, z] + B + [7], [u + 1, 3, 1, z] + B + [1]
                t, a = len(P), (sum(P) + sum(Q)) // 2
                if not 3 ** t < 1 << a < 1 << (2 * t):
                    continue
                known = [u, 3, 3, z - 1] + B + [4]
                need(rho(P) + 8 * rho(Q) == 9 * rho(known), 'padded L1077 identity')
                _, _, _, xs, target, _ = maximum(P + Q)
                need(xs[0].denominator % cycle(known)[0].denominator == 0, 'known padded denominator transfer')
                family += 1
                transfers += xs[0].denominator % target[0].denominator == 0
                if (u, z, B) == (4, 2, [1] * 6):
                    need((xs[0].denominator, target[0].denominator, cycle(known)[0].denominator)
                         == (873333090299, 1920005, 384001), 'padded maximum transfer failure')
                    need(min(xs) < 1, 'padded transfer failure is below the ordinary unit domain')
    need((family, transfers) == (23, 21), 'complete padded comparison count')

    def boundary_words(w, d):
        t, a, _, alpha, H = profile(w)
        D = (1 << a) - 3 ** t
        out = []
        for q in itertools.product(*(sorted({0, H[i]}) for i in range(t))):
            v = [alpha[i] + q[(i + 1) % t] - q[i] for i in range(t)]
            if min(v) >= 1:
                need(sum(v) == a, 'closed boundary target total')
                out.append((q, v, d * rho(v) % D == 0))
        return out

    w = strip_inputs['forcing47_word']
    source_data(w, 47)
    for cut in range(len(w)):
        ww = rotate(w, cut)
        need(all(x.denominator == 1 for x in cycle(ww, 47)), 'ordinary forcing47 source')
        result = boundary_words(ww, 47)
        need(len(result) == 8 and not any(z[2] for z in result), 'complete boundary failure at every cut')
        if cut == 0:
            observed = {(tuple(v), rho(v) % 209) for _, v, _ in result}
            retained = {(tuple(z['word']), z['residue']) for z in inputs['forcing47_boundary_words']}
            need(observed == retained, 'exact eight boundary residues')
    t, _, al, H, S, _ = coordinates(rotate(w, 4), 47)
    q, v = [0, 0, 1, 0, 1, 0, 0, 0], [2, 2, 1, 2, 2, 2, 1, 2]
    y = cycle(v, 47)
    need([al[i] + q[(i + 1) % t] - q[i] for i in range(t)] == v, 'interior target exponents')
    need(all(0 <= q[i] <= H[i] for i in range(t)) and any(0 < q[i] < H[i] for i in range(t)),
         'strictly interior height used')
    need(y == [143, 119, 101, 175] * 2 and all(0 < (1 << q[i]) * y[i] < S[i] for i in range(t)),
         'ordinary interior target and strict strip')
    w = controls['words']['W915']
    result = boundary_words(w, 2617)
    ordinary = [(q, v) for q, v, good in result if good]
    need(len(result) == 16 and ordinary == [((0, 0, 0, 0, 0, 0, 0, 1, 0),
                                           [3, 1, 1, 2, 1, 2, 2, 2, 1])], 'boundary repair of crossing failure')
    need(cycle(ordinary[0][1], 2617)[0] == 19733, 'boundary repair literal start')

    item = inputs['proper_switch']
    w, d = item['word'], item['forcing']
    v, J, U, xs, _, Omega = maximum(w, d)
    need(all(x.denominator == 1 for x in xs) and min(xs) == 263069, 'ordinary proper-switch source')
    need(v == item['maximum_word'] and Omega == item['maximum_error'], 'maximum fails proper-switch control')
    need(J == item['crossings'] and [abs(U[j + 1]) for j in J] == item['outgoing'], 'proper-switch crossings')
    t, a, al, H, h, R, T, U, _ = source_data(w, d)
    D, legal, integral, repaired = (1 << a) - 3 ** t, 0, 0, False
    for size in range(1, len(J) + 1, 2):
        for subset in itertools.combinations(J, size):
            for initial in (0, 1):
                labels = [initial]
                for i in range(t):
                    labels.append(labels[-1] ^ (i in subset))
                q = [max(-h[i], 0) if labels[i] == 0 else max(h[i], 0) for i in range(t + 1)]
                v = [al[i] + q[i + 1] - q[i] for i in range(t)]
                if min(v) < 1:
                    continue
                z = [(R[i] if labels[i] == 0 else T[i]) / (1 << q[i]) for i in range(t + 1)]
                C = [(1 << v[i]) * z[i + 1] - 3 * z[i] - d for i in range(t)]
                error = sum(3 ** (t - 1 - i) * (1 << sum(v[:i])) * C[i] for i in range(t))
                need(q[-1] == q[0] and z[-1] == z[0], 'chosen switch boundary closes')
                need(all(C[i] == 0 for i in range(t) if i not in subset), 'no unchosen switch errors')
                need(D * z[0] == d * rho(v) + error, 'chosen switch exact error')
                target = cycle(v, d)
                good = all(x.denominator == 1 for x in target)
                need(good == (error % D == 0), 'chosen switch integrality')
                legal += 1
                integral += good
                if list(v) == item['repair_word'] and subset == (0,):
                    need(error == item['repair_error'] and target[0] == item['repair_start'], 'proper upward repair')
                    repaired = True
    need((legal, integral, repaired) == (6, 3, True), 'complete retained crossing-choice test')
    for w in controls['forcing_59']:
        _, _, _, xs, target, _ = maximum(w, 59)
        need(all(x.denominator == 1 for x in xs) and target[0].denominator > 1, 'forcing59 maximum failure')
        need(not any(z[2] for z in boundary_words(w, 59)), 'forcing59 boundary failure')

    # Strict replay of near-source examples; no waived or disjunctive assertion.
    for item in inputs['near_source_controls']:
        t, a, d, w = (item[k] for k in ('t', 'a', 'forcing', 'word'))
        xs = cycle(w, d)
        need(primitive(w) and len(set(xs)) == 2 * t, 'primitive near-source control')
        need(all(x.denominator == 1 for x in xs) and min(xs) == item['minimum'], 'ordinary changed-forcing source')
        _, _, _, H, S, U = coordinates(w)
        need(len(set(H)) > 1 and all(s.denominator == 1 for s in S), 'ordinary unit sum control')
        need({u.denominator for u in U} == {d}, 'nonordinary unit difference control')
        D, M = (1 << a) - 3 ** t, (1 << a) + 3 ** t
        need(gcd(d, D) == 1 and M % d == 0, 'separated conductor obstruction')
        need(all(rho(v) % D for v in compositions(a, t)), 'empty unit half cell')

    local_count = 0
    for H in range(1, 10):
        for y in range(1, 502, 2):
            for u in range(1, ((1 << H) - 1) // 3, 2):
                x = (1 << H) * y + u
                X, e = trajectory(x, 1)
                Y, f = trajectory(y, 1)
                hp = H + f[0] - e[0]
                out = X[-1] - (1 << hp) * Y[-1]
                need(0 < 3 * u + 1 < 1 << H and e[0] == v2(3 * u + 1) < H, 'unit integer crossing bound')
                need(out < 0 and -out == ((1 << H) - 3 * u - 1) // (1 << e[0]), 'unit outgoing difference')
                need((-out) % 2 == 1 and e[0] - H < 0, 'odd outgoing difference and illegal downward fold')
                need((1 << (H + f[0])) * Y[-1] == 3 * x + 1 + (1 << e[0]) * (-out), 'upward literal defect')
                local_count += 1
    need(local_count == 41666, 'complete local crossing check count')
    expected_totals = [(2, 3), (7, 11), (1, 1), (2, 3), (7, 11), (3, 7), (3, 7)]
    for (b, d, start), totals in zip([(3, -1, 5), (3, -1, 17), (3, 1, -1), (3, 1, -5),
                                     (3, 1, -17), (5, 1, 13), (5, 1, 17)], expected_totals):
        values, es, x = [], [], start
        while x not in values:
            need(len(values) < 100, 'bounded signed control replay')
            values.append(x)
            n = b * x + d
            e = v2(abs(n))
            need(e >= 1, 'signed control exact odd step')
            es.append(e)
            x = n // (1 << e)
        need(x == start and (len(values), sum(es)) == totals, 'signed primitive control totals')
        need(gcd(*totals) == 1 and not (totals[0] % 2 == totals[1] % 2 == 0), 'even-even control antecedent fails')
    print('Boundary arithmetic and selector checks: exact witnesses and declared finite windows passed')
