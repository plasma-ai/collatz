"""Joint lattice, endpoint selection, crossing and reset witness checks.

The large strip has one target replay, not a complete target enumeration.
The signed arc counter is complete on that strip; its counts are rational
unit-size diagnostics and are never treated as ordinary unit antecedents.
"""

import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

from . import agreement_arcs, endpoint_arcs, endpoint_join, joint_lattice, middle_extraction
from .interpolation import defects
from .model import legal_heights, numerator, profile, replay, valuation2
from .reset_checks import WORDS, centers, run
from .selection_support import bind


def paired_path(e, f, seed, need):
    """Replay both ordinary physical paths and recompute their signed heights."""
    paths = []
    for start, word in ((8 * seed + 1, e), (seed, f)):
        path = [start]
        for exponent in word:
            x = path[-1]
            need(x > 0 and x % 2 == 1, 'positive ordinary paired phase')
            need(valuation2(3 * x + 1) == exponent, 'literal paired exponent')
            path.append((3 * x + 1) // 2**exponent)
        paths.append(path)
    h, states = 3, []
    for i, (x, y) in enumerate(zip(*paths, strict=True)):
        u = 2**max(-h, 0) * x - 2**max(h, 0) * y
        states.append([h, u])
        if i < len(e):
            h += f[i] - e[i]
    return paths, states


def crossing_checks(sources, need):
    for name, source in sources.items():
        p = profile(source['word'])
        for i in range(p['t']):
            if p['U'][i] * p['U'][i + 1] >= 0:
                continue
            u, H = abs(p['U'][i]), p['H'][i]
            if u.denominator == 1:
                k = valuation2(3 * int(u) + 1)
                need(H >= 3 and 3 * u + 1 < 2**H, name + ': integer-U crossing')
                need(p['alpha'][i] == k < H, name + ': crossing exponent')
                need(p['h'][i] * p['h'][i + 1] > 0 and p['H'][i + 1] >= 2,
                     name + ': crossing cannot change height sign')
            word = source['word']
            rotated = profile(word[i:] + word[:i])
            f = source['forcing']
            S, U = f * rotated['S'][0], f * rotated['U'][0]
            need(S.denominator == U.denominator == 1, 'actual crossing S and U')
            P, Q = (S + U) / 2, (S - U) / 2
            need(P.denominator == Q.denominator == 1, 'actual crossing endpoints')
            for anchor in (int(P), int(Q)):
                for k in range(-16, 17):
                    R = anchor + k * abs(int(U))
                    if 0 < R < S:
                        path = replay(rotated, R, f)
                        need(not path or path[-1] != R, name + ': bounded U injection misses')
    for multiplier, forcing, x, y, expected in (
        (3, 1, 25, 3, (19, 5, 2, 1, 2, -1)),
        (3, -1, 7, 1, (5, 1, 2, 1, 2, 1)),
        (5, 1, 9, 1, (23, 3, 1, 1, 3, -1)),
    ):
        e, f = valuation2(multiplier * x + forcing), valuation2(multiplier * y + forcing)
        xn, yn = (multiplier * x + forcing) // 2**e, (multiplier * y + forcing) // 2**f
        h = 3 + f - e
        u = 2**max(-h, 0) * xn - 2**max(h, 0) * yn
        need((xn, yn, e, f, h, u) == expected, 'literal sign and multiplier crossing control')


def return_checks(data, need):
    for row in data['excursions'] + data['returns']:
        seed = row.get('seed', row.get('ordinary_seed'))
        paths, states = paired_path(row['e'], row['f'], seed, need)
        need(states == row['states'], 'every joint excursion state')
        need(max(abs(h) for h, _ in states) == 3, 'height-three excursion')
        if 'bound' in row:
            need(abs(states[-1][1]) >= row['bound'], 'large ordinary U excursion')
            continue
        need(states[0] == [3, 1] and states[-1] == [-3, -1], 'ordinary crossing return')
        need(paths[0][-1] == row['ordinary_end'] and paths[1][-1] == 8 * row['ordinary_end'] + 1,
             'ordinary return endpoint exchange')
        need(seed != row['ordinary_end'], 'return does not close the S seam')
        e, f = list(row['e']), list(row['f'])
        orientation = 1
        for letter in 'A' * row['appended_A'] + 'B' * row['appended_B']:
            first, second = WORDS[letter]
            e.extend(second if orientation else first)
            f.extend(first if orientation else second)
            orientation = 1 - orientation
        need(e + f == row['word'], 'retained rational closure word construction')
        p = profile(row['word'])
        word = tuple(row['word'])
        need(all(word != word[j:] + word[:j] for j in range(1, len(word))), 'primitive rational closure')
        need((p['t'], p['a']) == (row['t'], row['a']), 'rational closure totals')
        need(min(p['x']) > 9 and max(p['H']) == 3, 'positive rational closure and height')
        need(all(u.denominator == 1 for u in p['U']), 'entire ordinary U in rational closure')
        need(p['S'][0].denominator > 1 and p['U'][0] == 1, 'S seam obstruction retained')
        need(str(max(map(abs, p['U']))) == row['maxU'], 'rational closure maximum U')
        for turns in (1, 2, 4):
            joint_lattice.lift(p, 1, turns)
        bounded = joint_lattice.joint_interval(p, 1, p['t'], p['t'])
        need(bounded['candidate_count'] == 0, 'bounded joint lift of rational closure absent')
        defects(p, tuple(min(1, h) for h in p['H'][:p['t']]))

    need(data['returns'][0]['return_length'] == 13, 'first return is outside the length-10/12 alphabet')
    need(data['returns'][0]['ordinary_seed'] == 9358895, 'C13 exact ordinary seed')
    for row in data['reset_characters']:
        p = row['prime']
        need(all(p % n for n in range(2, 1 + isqrt(p))), 'reset modulus prime')
        lam = 3**12 * pow(2**17, -1, p) % p
        mu = 3**10 * pow(2**16, -1, p) % p
        need((lam, mu) == (row['lambda_res'], row['mu_res']), 'reset multipliers')
        need((pow(lam, (p - 1) // 2, p), pow(mu, (p - 1) // 2, p)) ==
             (row['lambda_character'], row['mu_character']), 'reset quadratic characters')
        values = [F(item['Y']) for item in row['exceptional_ordinary_BA']]
        for i, letter in enumerate('BA'):
            need(run(values[i], letter, need, True) == values[i + 1], 'exceptional ordinary BA path')
        for y in values:
            W, Z = centers(y)
            need(W > 0 and Z > 0 and W.denominator == Z.denominator == 1,
                 'positive ordinary exceptional centers')
            need(W % p == Z % p == 0, 'exceptional class is inhabited at every switch')


def middle_hole(sources, need):
    p = profile(sources['forcing5063']['word'])
    f, R, m, n, left, right = 5063, 13969, 2, 5, (0, 0, 0), (1, 2)
    rp, mp, lp, up = endpoint_join.prefix_cylinder(p, left, f)
    rs, ms, ls, us = endpoint_join.suffix_cylinder(p, n, right, f)
    r, mod = endpoint_join.crt(rp, mp, rs, ms)
    r, mod = endpoint_join.crt(r, mod, 0, 61)
    need((r, mod) == (793, 4392) and R % mod == r, 'hole satisfies the full endpoint CRT')
    need((max(lp, ls), min(up, us)) == (F(96197, 32), F(1626931, 64)), 'hole endpoint interval')
    need(max(lp, ls) < R < min(up, us), 'hole is strictly inside all endpoint bounds')
    need(p['D'] * R == f * 5267, 'hole full numerator equality')
    need(R not in (f * (p['S'][0] + p['U'][0]) / 2, f * (p['S'][0] - p['U'][0]) / 2),
         'hole is neither source endpoint')
    known = sum(p['c'][i] * 2**q for i, q in enumerate(left))
    known += sum(p['c'][n + i] * 2**q for i, q in enumerate(right))
    need(known == 3971 and 5267 - known == 1296, 'required missing numerator')
    choices = {q[m + 1:n]: sum(p['c'][i] * 2**q[i] for i in range(m + 1, n))
               for q in legal_heights(p['alpha'], p['H'][:p['t']])
               if q[:m + 1] == left and q[n:] == right}
    need(choices == {(0, 0): 720, (0, 1): 1008, (1, 1): 1440}, 'all legal middle numerators')
    need(min(choices.values()) < 1296 < max(choices.values()) and 1296 not in choices.values(),
         'exact interval hole')
    middle, error = middle_extraction.extract(p, m, n, left[-1], right[0], 1296)
    need(middle is None and error['reason'] == 'last residual is not one power of two'
         and error['residual'] == 3, 'exact extractor rejects the hole')


def check_selection(sources, need):
    bind(need)
    need(3**300 * (1 + 540 * 300**14) < 4**300, 'single-splice majorant at 300')
    data = json.loads((Path(__file__).resolve().parents[1] / 'assets/joint_selection.json').read_text())
    crossing_checks(sources, need)
    return_checks(data, need)
    middle_hole(sources, need)
    target_checks, local_samples, algebra_words = 0, 0, 3
    for name, source in sources.items():
        p, f = profile(source['word']), source['forcing']
        Q0 = (p['S'][0] - p['U'][0]) / 2
        for s in range(p['t'] + 1):
            q = p['rr'][:s] + p['ell'][s:p['t']]
            psi = 3**(p['t'] - s) * 2**sum(p['alpha'][:s]) * p['U'][s]
            need(numerator(p['c'], q) == p['D'] * Q0 - psi, 'single-splice identity at every cut')
        unit = joint_lattice.lift(p, 1, 1)
        if unit['admitted']:
            for turns in (2, 4, 8):
                joint_lattice.lift(p, 1, turns)
            need(joint_lattice.joint_interval(p, 1, p['t'], p['t'])['candidate_count'] == 0,
                 name + ': bounded unit reference is not ordinary')
        joint_lattice.lift(p, f, 1)
        sample = joint_lattice.joint_interval(p, f, 1, 1, check_samples=True)
        local_samples += sample['sample_checks']
        bounded = joint_lattice.joint_interval(p, f, p['t'], p['t'])
        P0 = int(f * (p['S'][0] + p['U'][0]) / 2)
        expected = [1557988057205, 2300996427893, 3044004798581] if name == 'L1077' else [P0]
        need(bounded['candidates'] == expected and bounded['listed_all'], name + ': complete bounded lattice')
        arcs = agreement_arcs.arc_data(p)
        count = agreement_arcs.count(p, arcs)['count']
        need(count == data['arc_counts'][name], name + ': complete signed arc grammar count')
        old_count = endpoint_arcs.count(p)['count']
        need(old_count == data['endpoint_arc_counts'][name] and count <= old_count,
             name + ': endpoint-only count and signed refinement')
        if name != 'W2337':
            words = list(legal_heights(p['alpha'], p['H'][:p['t']]))
            need(len(words) == data['legal_counts'][name], name + ': complete legal word count')
            need(sum(endpoint_arcs.obstruction(p, q, 1) is None for q in words) == old_count,
                 name + ': endpoint-only count versus exhaustive legal words')
            need(sum(agreement_arcs.obstruction(p, q, arcs) is None for q in words) == count,
                 name + ': arc DP versus exhaustive legal words')
            targets = {f * numerator(p['c'], q) // p['D']: q for q in words
                       if f * numerator(p['c'], q) % p['D'] == 0}
        else:
            legal_count = 0
            for q0 in range(p['H'][0] + 1):
                dp = {q0: 1}
                for i in range(1, p['t']):
                    dp = {q: sum(value for prev, value in dp.items()
                                 if p['alpha'][i - 1] + q - prev >= 1)
                          for q in range(p['H'][i] + 1)}
                legal_count += sum(value for last, value in dp.items()
                                   if p['alpha'][-1] + q0 - last >= 1)
            need(legal_count == data['legal_counts'][name], 'large strip complete legal count')
            row = data['large_target']
            targets = {row['R']: tuple(row['q'])}
        endpoint = endpoint_join.solve(p, f, complete=name != 'W2337')
        need(endpoint['counts'] == data['endpoint_counts'][name], name + ': endpoint join counts')
        need({row['R']: tuple(row['q']) for row in endpoint['targets']} == targets,
             name + ': endpoint join agrees with independent legal enumeration or retained large witness')
        exact, report = middle_extraction.solve(p, f, stop_first=name == 'W2337')
        need(exact == set(targets), name + ': exact middle extraction agrees')
        need(all(report[key] == value for key, value in data['middle_counts'][name].items()),
             name + ': exact range and extraction counts')
        for q in targets.values():
            agreement_arcs.verify_target(p, q, f)
            target_checks += 1
        qs = [tuple(min(k, H) for H in p['H'][:p['t']]) for k in range(max(p['H']) + 1)]
        if name != 'W2337':
            qs += list(targets.values())[:8]
        for q in qs:
            W, _, _ = defects(p, q, f)
            if f * numerator(p['c'], q) % p['D'] == 0:
                need(all(w.denominator == 1 for w in W), 'integer interpolation defect on accepted target')
        algebra_words += len(qs)
    need(target_checks == 6426 and local_samples == 2245 and algebra_words == 99,
         'precise finite target, lattice and interpolation coverage')
    for values, multiplier, forcing in (([5, 7], 3, -1), ([1, 3], 5, 1)):
        p = joint_lattice.cycle_profile(values, multiplier, forcing)
        need(all(u == 0 for u in p['U']), 'doubled controls have zero U and lose primitivity')
        joint_lattice.lift(p, forcing, 4, multiplier)
