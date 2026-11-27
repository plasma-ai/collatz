"""Exact first tests for cut-aligned odd-row pair selection.

No denominator orbit census. All prospective failures are reconstructed as
complete primitive changed-forcing sources before being reported.
"""
from paths import ASSETS, write_result
from pathlib import Path
from itertools import combinations, product
import json
import random
import sys
import time

from odd_pairs import one, period, need


def raw(k, gamma, rev):
    n = len(gamma)
    beta = gamma * k
    t = len(beta)
    A = E = 0
    for j, alpha in enumerate(beta):
        E = (1 - 2 * (j in rev)) * (3 * E - (1 << A))
        A += alpha
    M = (1 << A) + 3 ** t
    z = E
    Z = []
    for j, alpha in enumerate(beta):
        Z.append(z)
        z, remainder = divmod((1 - 2 * (j in rev)) * (3 * z - M), 1 << alpha)
        need(remainder == 0 and z % 2, 'exact odd rational difference phase')
    need(z == E, 'actual full difference closure')
    comparisons = []
    for u, v in combinations(range(k), 2):
        cuts = [(j+1) % t for j in range(t)
                if ((j+u*n) % t in rev) != ((j+v*n) % t in rev)]
        if not cuts:
            return None
        signs = set()
        for j in cuts:
            x, y = Z[(j+u*n) % t], Z[(j+v*n) % t]
            p = (x-y)*(x+y)
            if not p:
                return None
            signs.add(1 if p > 0 else -1)
        if len(signs) > 1:
            return False
        comparisons.append([u, v, signs.pop()])
    return dict(Z=Z, M=M, comparisons=comparisons)


def main():
    rng = random.Random(270426)
    counts = dict(tested=0, no_exchange_candidates=0, nonprimitive_candidates=0,
                  complete_counterexamples=0, exhaustive=0, random=0)
    failures = []
    started = time.monotonic()

    def test(H, k, gamma, rev, family):
        counts['tested'] += 1
        counts[family] += 1
        result = raw(k, gamma, rev)
        if result is None or result is False:
            return
        counts['no_exchange_candidates'] += 1
        source = one(H, k, gamma, rev)
        if source is None:
            counts['nonprimitive_candidates'] += 1
            return
        need(source['total_pair_exchanges'] == 0, 'independent group classification')
        counts['complete_counterexamples'] += 1
        failures.append(source)

    # Exhaust all admissible odd reversal subsets for these small words.
    for H, n in ((2, 2), (2, 3), (3, 3)):
        for gamma0 in product(range(1, H+3), repeat=n):
            gamma = list(gamma0)
            if period(gamma) != n or 2**sum(gamma) <= 3**n:
                continue
            high = [j for j, a in enumerate(gamma*3) if a > H]
            for mask in range(1, 1 << len(high)):
                if mask.bit_count() % 2 == 0:
                    continue
                rev = {j for q, j in enumerate(high) if mask >> q & 1}
                test(H, 3, gamma, rev, 'exhaustive')
    print(json.dumps(counts), flush=True)
    # Near-critical mixed run lengths plus deliberately frequent shared flags.
    for trial in range(15000):
        H = rng.choice((2, 3, 5, 8, 13))
        k = rng.choice((3, 3, 5, 7, 9))
        gamma = []
        for _ in range(rng.randrange(2, 9)):
            length = rng.randrange(1, 2*H+3)
            gamma += [1]*(length-1) + [rng.randrange(H+1, H+5)]
        if 2**sum(gamma) <= 3**len(gamma) or period(gamma) != len(gamma):
            continue
        high = [j for j, a in enumerate(gamma*k) if a > H]
        rev = {j for j in high if rng.randrange(4) != 0}
        if len(rev) % 2 == 0:
            rev.symmetric_difference_update({high[-1]})
        test(H, k, gamma, rev, 'random')
        if failures:
            break
    out = dict(counts=counts, elapsed=time.monotonic()-started, failures=failures)
    write_result('pair_selection.json', out)
    print(json.dumps({key: value for key, value in out.items() if key != 'failures'}), flush=True)
    for failure in failures[:3]:
        print(json.dumps({key: failure[key] for key in ('H','k','gamma','rev','f','rank')}), flush=True)

    return out


if __name__ == '__main__':
    main()
