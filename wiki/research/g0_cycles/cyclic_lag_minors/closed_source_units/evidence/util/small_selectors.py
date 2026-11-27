"""First test of a precise all-minor selector, stopping at a counterexample.

Not an expanded large-word mask census: for K=2..7 and the two smallest
positive total exponents, test EVERY minor at EVERY phase of a candidate
counterexample to phase-matrix coverage.  m>1 and a primitive word required.
"""

from paths import OUTPUT, REPOSITORY, require
import json
from math import gcd
from pathlib import Path

from full_algebra import phase_matrix, all_minors, require
from sources import rotate_to_min

OUT = OUTPUT


def compositions(n, k):
    if k == 1:
        yield [n]
    else:
        for a in range(1, n-k+2):
            for w in compositions(n-a, k-1):
                yield [a]+w


def main():
    checked = 0
    best_failure = None
    for K in range(2, 8):
        amin = (3**K).bit_length()
        for A in (amin, amin+1):
            for word in compositions(A, K):
                if any(word == word[:d]*(K//d) for d in range(1, K) if K % d == 0):
                    continue
                if word != min(word[i:]+word[:i] for i in range(K)):
                    continue
                dat = phase_matrix(word)
                if min(dat['xs']) <= 1:
                    continue
                checked += 1
                test = all_minors(dat)
                if test['subunit']:
                    continue
                print('minimum-rooted all-minor failure', word, test['minimum'],
                      test['best']['norm'], flush=True)
                all_roots = []
                for i in range(K):
                    shifted = dat['word'][i:]+dat['word'][:i]
                    all_roots.append(all_minors(phase_matrix(shifted, root=False)))
                failure = {'tested_candidates_before_this': checked,
                           'minimum_rooted': test, 'all_roots': all_roots,
                           'all_roots_fail': all(o['subunit'] == 0 for o in all_roots)}
                (OUT/'small_selectors.json').write_text(json.dumps(failure, indent=2))
                if failure['all_roots_fail']:
                    print('ALL ROOTS fail:', dat['word'], flush=True)
                    return
                if best_failure is None:
                    best_failure = failure
        print('completed K', K, 'eligible', checked, flush=True)
    (OUT/'small_selectors.json').write_text(json.dumps(
        {'candidates': checked, 'first_rooted_failure': best_failure,
         'all_root_failure_found': False}, indent=2))
    print('No all-root counterexample in declared first test', checked, flush=True)


if __name__ == '__main__':
    main()
