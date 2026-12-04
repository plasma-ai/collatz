"""Source-built simultaneous dyadic correction; exact internal first tests.

This is a construction attempt, not evidence of a universal unit supplier.
All candidates are built from S and V before any target is enumerated.
The later complete target list diagnoses coverage only on four fixed cells.
"""

import json
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path

OWNER = Path(__file__).resolve().parents[1]
from util.cyclic_compatibility import (
    compositions, envelope, primitive_period, profile, q_for_word, require, solve,
)


def val2(x):
    require(x != 0, 'valuation input is nonzero')
    return (x & -x).bit_length() - 1


def phase_states(S, V, cap, radius):
    """Adjacent dyadic quotient bands, with every upper boundary retained."""
    lo, hi = 2 - S, 2 * cap - S
    bits = max(abs(V) + abs(lo), abs(V) + abs(hi), 1).bit_length() + 1
    states = {}
    for b in range(1, bits + 1):
        modulus = 1 << b
        rem = V % modulus
        for j in range(-radius, radius + 1):
            kappa = rem + j * modulus
            if lo <= kappa <= hi and (S + kappa) % 2 == 0:
                R = (S + kappa) // 2
                states.setdefault(R, (b, j, kappa))
    return states


def candidate_rows(p, source_d, target_d, radius):
    t, a, D = p['t'], p['a'], p['D']
    alpha = p['alpha'][:t]
    S = [int(source_d * s) for s in p['S'][:t]]
    V = [int(source_d * u) * (-1)**i for i, u in enumerate(p['U'][:t])]
    require(all(source_d * s == int(source_d * s) for s in p['S']), 'ordinary actual S')
    require(all(source_d * u == int(source_d * u) for u in p['U']), 'ordinary actual U')
    caps = envelope(p, target_d)
    states = [phase_states(s, v, cap, radius) for s, v, cap in zip(S, V, caps)]
    accepted, longest = [], 0
    for start in sorted(states[0]):
        row, q = [start], []
        for i in range(t):
            z = val2(row[-1])
            q.append(z)
            num = 3 * row[-1] + target_d * (1 << z)
            if num % (1 << alpha[i]):
                break
            nxt = num >> alpha[i]
            if nxt not in states[(i + 1) % t]:
                break
            row.append(nxt)
        longest = max(longest, len(row) - 1)
        if len(row) != t + 1 or row[-1] != start or min(q) != 0:
            continue
        row = row[:-1]
        v = [alpha[i] + q[(i+1) % t] - q[i] for i in range(t)]
        require(min(v) >= 1 and sum(v) == a, 'ordinary legal target exponents')
        N = sum(c * (1 << z) for c, z in zip(p['c'], q))
        require(target_d * N == D * row[0], 'full D charge')
        ys = [r >> z for r, z in zip(row, q)]
        require(all(y > 0 and y % 2 for y in ys), 'positive odd cores')
        require(all((3 * ys[i] + target_d) == (ys[(i+1) % t] << v[i]) for i in range(t)),
                'every literal edge and closure')
        pp = primitive_period(v)
        require(pp <= t < 2*t and sum(v[:pp]) <= a < 2*a, 'strict original primitive ranks')
        correction = [F(row[i % t]) - source_d * p['P'][i] for i in range(t+1)]
        require(correction[-1] - correction[0] == source_d * p['U'][0], 'actual antiperiodic seam')
        charge = sum(p['c'][i] * (target_d * (1 << q[i]) - source_d * (1 << p['ell'][i]))
                     for i in range(t)) - (1 << a) * source_d * p['U'][0]
        require(charge == D * correction[0], 'source seam term, with its sign')
        accepted.append(dict(R=row, q=q, v=v, odd=ys, N=N, unit_residual=N % D,
                             primitive_odd=pp, primitive_shortcut=sum(v[:pp]),
                             phase_choices=[states[i][row[i]] for i in range(t)]))
    return dict(source_forcing=source_d, target_forcing=target_d, radius=radius,
                alpha=alpha, S=S, V=V, caps=caps,
                state_counts=list(map(len, states)), longest_path=longest,
                targets=accepted)


def complete_targets(p, d):
    alpha, t, a, D = p['alpha'][:p['t']], p['t'], p['a'], p['D']
    rows = []
    for v in compositions(t, a):
        q = q_for_word(alpha, v)
        N = sum(c * (1 << z) for c, z in zip(p['c'], q))
        if d * N % D == 0:
            row = solve(alpha, [d * (1 << z) for z in q])
            require(all(r.denominator == 1 for r in row), 'complete target integrality')
            rows.append(tuple(map(int, row)))
    return set(rows)


def class_projected_rows(p, source_d, target_d, radius):
    """Repair: project the alternating source row to every full modular kernel.

    For each possible class, truncate its source quotient dyadically and
    allow adjacent quotient bands. Unlike the first attempt this does not
    spend most candidate edges on the wrong forcing-divisibility class.
    It still selects states before any target has been supplied.
    """
    t, a, D = p['t'], p['a'], p['D']
    alpha, caps = p['alpha'][:t], envelope(p, target_d)
    S = [int(source_d * s) for s in p['S'][:t]]
    V = [int(source_d * u) * (-1)**i for i, u in enumerate(p['U'][:t])]
    B = [(s + v)//2 for s, v in zip(S, V)]
    g = gcd(D, target_d)
    hits, total_states, longest = {}, 0, 0
    for sigma in range(g):
        eta = [(target_d//g)*sigma]
        for e in alpha:
            eta.append((3 * eta[-1] * pow(1 << e, -1, target_d)) % target_d)
        require(eta[-1] == eta[0], 'full modular kernel closes')
        eta = eta[:-1]
        states = []
        for i in range(t):
            W = (B[i] - eta[i]) // target_d
            hi = (caps[i] - eta[i]) // target_d
            count_bits = max(abs(W) + abs(hi), 1).bit_length() + 1
            choices = {}
            for b in range(count_bits + 1):
                rem = W % (1 << b)
                for j in range(-radius, radius + 1):
                    R = eta[i] + target_d * (rem + j * (1 << b))
                    if 1 <= R <= caps[i]:
                        choices.setdefault(R, (b, j, W, eta[i]))
            states.append(choices)
        total_states += sum(map(len, states))
        for start in sorted(states[0]):
            row, q = [start], []
            for i in range(t):
                z = val2(row[-1]); q.append(z)
                num = 3 * row[-1] + target_d * (1 << z)
                if num % (1 << alpha[i]):
                    break
                nxt = num >> alpha[i]
                if nxt not in states[(i+1) % t]:
                    break
                row.append(nxt)
            longest = max(longest, len(row)-1)
            if len(row) != t+1 or row[-1] != start or min(q) != 0:
                continue
            row = row[:-1]
            v = [alpha[i] + q[(i+1) % t] - q[i] for i in range(t)]
            N = sum(c*(1 << z) for c,z in zip(p['c'],q))
            require(min(v) >= 1 and sum(v) == a and target_d*N == D*row[0], 'literal full-D endpoint')
            require(solve(alpha, [target_d*(1 << z) for z in q]) == row, 'all cyclic equations solved')
            pp = primitive_period(v)
            require(pp <= t and sum(v[:pp]) <= a, 'primitive rank bounds')
            E = [F(row[i % t])-source_d*p['P'][i] for i in range(t+1)]
            require(E[-1]-E[0] == source_d*p['U'][0], 'actual source seam')
            require(D*E[0] == sum(p['c'][i]*(target_d*(1 << q[i])-source_d*(1 << p['ell'][i]))
                                  for i in range(t))-(1 << a)*source_d*p['U'][0], 'full seam charge')
            hits[tuple(row)] = dict(R=row, q=q, v=v, N=N, unit_residual=N%D,
                                    odd=[r >> z for r,z in zip(row,q)], sigma=sigma,
                                    choices=[states[i][row[i]] for i in range(t)],
                                    primitive_odd=pp, primitive_shortcut=sum(v[:pp]))
    return dict(radius=radius, source_forcing=source_d, target_forcing=target_d,
                kernel_classes=g, states=total_states, longest_path=longest,
                targets=list(hits.values()), constructed_count=len(hits))


def case_test(case):
    d, w = case['forcing'], case['word']
    p = profile(w, d)
    require(p['t'] % 2 == 1 and primitive_period(w) == len(w), 'primitive odd-half domain')
    require(len(set(p['H'])) > 1, 'changing height')
    require(all(x.denominator == 1 and x > 0 for x in p['x']), 'one ordinary source')
    experiments = []
    # Test the construction first, before obtaining the complete target set.
    for target_d in [1, d]:
        for radius in [0, 1, 2, 4, 8, 16, 32, 64]:
            r = candidate_rows(p, d, target_d, radius)
            experiments.append(r)
    complete = {td: complete_targets(p, td) for td in [1, d]}
    require(len(complete[1])==0 and len(complete[d])=={59:0,2741:0,5063:14,2617:504}[d],
            'complete target counts in the four fixed cells')
    for r in experiments:
        actual = {tuple(z['R']) for z in r['targets']}
        require(actual <= complete[r['target_forcing']], 'construction is sound against independent word list')
        require(not actual, 'raw dyadic family has no target through the stated radius')
        r['complete_count'] = len(complete[r['target_forcing']])
        r['constructed_count'] = len(actual)
        r['first_target'] = r['targets'][0] if r['targets'] else None
        del r['targets']
    repair = []
    for td in [1,d]:
        for radius in [0,1,2,4,8,16]:
            r = class_projected_rows(p,d,td,radius)
            actual = {tuple(z['R']) for z in r['targets']}
            require(actual <= complete[td], 'class repair checked against complete word list')
            r['first_target'] = r['targets'][0] if r['targets'] else None
            r['complete_count'] = len(complete[td])
            del r['targets']
            repair.append(r)
    return dict(d=d, t=p['t'], a=p['a'], word=w, experiments=experiments, repair=repair)


def check_dyadic_selection():
    f = json.loads((OWNER / 'assets/fixtures.json').read_text())
    j = json.loads((OWNER / 'assets/joint_sources.json').read_text())
    cases = f['empty_cells'] + [f['interior'], dict(forcing=2617, word=j['switch_word'])]
    out = []
    for case in cases:
        r = case_test(case)
        out.append(r)
        print(json.dumps(dict(d=r['d'], t=r['t'], a=r['a'],
                              tests=[(e['target_forcing'], e['radius'], e['constructed_count'],
                                      e['complete_count'], e['longest_path']) for e in r['experiments']],
                              repair=[(e['target_forcing'], e['radius'], e['constructed_count'],
                                       e['complete_count'], e['longest_path']) for e in r['repair']])), flush=True)
    dest = OWNER / 'output/dyadic_selection.json'
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps(out, indent=2) + '\n')
