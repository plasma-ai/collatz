"""Reconstruct retained complete sources and countercontrols from exact inputs."""
from fractions import Fraction as F
from math import gcd
import json

from core import (
    compositions, context_change, need, numerator, ordinary_source, period,
    rational_source, signed_num, v2,
)


def complete_examples(assets, rational_builder):
    records = json.loads((assets / 'complete_sources.json').read_text())
    results = []
    for item in records:
        H, gamma, flags = item['H'], item['gamma'], set(item['flags'])
        ng, nf, f = item['new_gamma'], set(item['new_flags']), item['forcing']
        n, B = len(gamma), 1 << H
        old = ordinary_source(H, gamma, flags, f)
        new = ordinary_source(H, ng, nf, f)
        need(old is not None and new is not None and old['minimal_forcing'] == f,
             "retained complete sources at the unchanged minimum forcing")
        need(sum(gamma) == sum(ng) and len(gamma) == len(ng), "whole source clock preserved")
        need((new['period'], new['maximum']) < (old['period'], old['maximum']),
             "strict original rank decrease")
        left = item['positions'][0]
        need(all(gamma[j] == ng[j] for j in range(n) if j not in item['positions']),
             "the complete complementary word is retained")
        context_change(gamma * 2, flags, ng * 2, nf, [(left, n), (left + n, 2 * n)])
        means = [F(old['W'][j] + old['W'][j + n], 2 * f * (B - 1)) for j in range(n)]
        seed = means[left + 1]
        need(left in flags and left + n in flags and means[left] < 0 < seed < F(1, 3),
             "actual common reset into a small mean seed")
        need(seed == (1 - 3 * means[left]) / (1 << gamma[left]), "exact common reset")
        d, v = seed.denominator, seed.numerator
        need((B - 1) % d != 0 and (f * (B - 1)) % d == 0,
             "changed-forcing source fails the actual-height denominator")
        for j in range(left + 1, n - 1):
            need(means[j + 1] == (3 * means[j] - 1) / (1 << gamma[j]),
                 "complete normal mixed prefix")
        raw = 3 * means[-1] - 1
        ell = v2(raw.numerator)
        need(raw < 0 and ell >= 2 * H + 2, "same-source doubled mean terminal")
        tail = gamma[left + 1:n - 1] + [ell]
        z = v
        for a in tail:
            need(v2(3 * z - d) == a, "each exact actual-denominator mean valuation")
            z = (3 * z - d) // (1 << a)
        need(z < 0 and d * numerator(tail) == 3**len(tail) * v - (1 << sum(tail)) * z,
             "complete signed tail identity")
        if item['name'] == 'active_sum_and_difference':
            need((H, n, sum(gamma), period(gamma), old['period'], new['period']) ==
                 (4, 326, 517, 326, 1304, 1304), "dense primitive clocks")
            need((old['qD'], old['qM']) == (7, 5), "both residual conductors remain active")
            need((gcd(old['D'], B + 1), gcd(old['M'], B - 1)) == (17, 5),
                 "both coarse gcd guards")
            varying = sum((j in flags) != (j + n in flags) for j in range(n))
            need(varying == 21 > B and old['minimum'] > 26 * f, "structural controls")
            need(F(f * old['P'], old['D']).denominator == 17, "ordinary sum does not fold")
            need(tail == [2, 3] + [1] * 11 + [29] and d.bit_length() == 1033,
                 "mixed actual mean tail and failed height divisor")
            need(469044 * f < old['maximum'] < 469045 * f
                 and 409297 * f < new['maximum'] < 409298 * f, "exact maximum brackets")
            need(signed_num(gamma * 2, nf) % 5 == 3, "flag-only compensation fails")
            counts = [0, 0, 0]
            total = sum(gamma[j] for j in item['positions'])
            for values in compositions(total - H, 4):
                values[-1] += H
                candidate = gamma.copy()
                for j, a in zip(item['positions'], values):
                    candidate[j] = a
                counts[0] += 1
                if numerator(candidate) % old['qD'] or signed_num(candidate * 2, nf) % old['qM']:
                    continue
                counts[1] += 1
                candidate_source = ordinary_source(H, candidate, nf, f)
                need(candidate_source is not None, "complete conductor test implies ordinary grid")
                if (candidate_source['period'], candidate_source['maximum']) < (old['period'], old['maximum']):
                    counts[2] += 1
            need(counts == [455, 24, 12], "complete dense replacement interval")
            # Independently written rational construction retained in the corpus.
            for word, fs, row in ((gamma, flags, old), (ng, nf, new)):
                pairs, literal = rational_builder(H, word * 2, fs, f=f)
                need(pairs == row['pairs'] and period(literal) == row['period'],
                     "rational and integer complete-source reconstructions agree")
        results.append(dict(name=item['name'], period=old['period'], mean_denominator_bits=d.bit_length()))
    return results


def harmonic_control():
    H, t, a, blocks = 5, 675, 1070, 19
    B = 1 << H
    word, flags = [], set()
    for j in range(blocks):
        length = (j + 1) * t // blocks - j * t // blocks
        total = (j + 1) * a // blocks - j * a // blocks
        word += [1] * (length - 1) + [total - length + 1]
        flags.add(len(word) - 1)
    pairs, sums, differences = rational_source(H, word, flags)
    need(period(word) == t and len(word) == t and sum(word) == a, "primitive harmonic control")
    phases = [x for pr in pairs for x in pr]
    need(min(phases) > 51 and max(phases) > 5847404578
         and max(phases) / min(phases) > 113621910 > B**3, "relaxed size bounds fail")
    D, M = (1 << a) - 3**t, (1 << a) + 3**t
    need(gcd(D, B + 1) == 11 and gcd(M, B - 1) == 31, "coarse harmonic guards")
    u = [x / (B + 1) for x in sums]
    w = [x / (B - 1) for x in differences]
    mass = sum(1 / x for x in u)
    eligible = []
    for j, alpha in enumerate(word):
        need(u[j] * mass > 6 * (B - 1) * abs(w[j]) / (B + 1), "harmonic mass identity bound")
        if j in flags and w[j] < 0 and 3 * w[(j + 1) % t] >= 1:
            need(u[j] * mass > F(2 * (B - 1) * ((1 << alpha) - 3), 3 * (B + 1)),
                 "eligible event charge")
            eligible.append(u[j] * mass / B)
    need(len(eligible) == 10 and max(eligible) > 1865338, "no relaxed harmonic upper bound")
    need(u[0].denominator.bit_length() == 1067 and w[0].denominator.bit_length() == 1071,
         "actual full-conductor hypotheses fail")
    return dict(phases=2 * t, eligible=len(eligible))


def local_contexts():
    H, gamma, flags = 3, [1, 5, 2, 5], {1, 5, 7}
    old = ordinary_source(H, gamma, flags)
    need(old['f'] == 41874862475 and (old['qD'], old['qM']) == (1, 13),
         "context changes actual remaining conductor")
    need(ordinary_source(H, [1, 4, 3, 5], {3}, old['f']) is None,
         "fixed replacement fails in a complete context")
    new = ordinary_source(H, [1, 2, 5, 5], {3}, old['f'])
    need(new is not None and (old['maximum'], new['maximum']) == (48824738599, 41271467975),
         "context-dependent repair at same forcing")
    unequal = ordinary_source(3, [4, 2, 8], {0, 3, 5})
    need(unequal['f'] == 399164607095 and unequal['qD'] == 11, "unequal-letter control")
    for candidate in compositions(14, 3):
        if candidate[0] >= 3 and candidate[1] >= 3 and candidate[2] >= 6:
            need(ordinary_source(3, candidate, {2}, unequal['f']) is None, "all-three selector fails")
    repaired = ordinary_source(3, [1, 6, 7], {2}, unequal['f'])
    need(repaired is not None and repaired['maximum'] < unequal['maximum'],
         "exact maximum comparison repairs the sufficient-bound failure")
    return dict(context_repairs=2)
