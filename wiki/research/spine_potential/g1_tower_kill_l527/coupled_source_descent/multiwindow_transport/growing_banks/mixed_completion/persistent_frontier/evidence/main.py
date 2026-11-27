"""Exact cutoff certificates, persistent inverse frontiers and affine budgets.

Default and --quick have identical coverage, expected within one minute and
2 GiB. Integer/Fraction arithmetic, tools.Checker, local code and heads.json
only. No private files, external data, stochastic laws or convergence oracle.
Finite graph failures cover only their stated heights; L3916 is conditional
completeness, and no H1 occurrence theorem is checked.
"""

import json
import sys
from fractions import Fraction as F
from pathlib import Path

from tools import evidence_parser
from util.budget import checks as budget_checks
from util.budget import examine
from util.common import CHECKER, Frontier, full_guard, graph, inverse, need, step, trace
from util.potentials import checks as potential_checks

ASSETS = Path(__file__).parent/'assets'
DEEP_WORD = '1111111111101001111110111001010101101001011011000011'
RETURN_WORD = '1111010110111011110100111011011111100111100010101000'


def closed_exclusion(root, height, threshold, count):
    vertices = graph(root, height)
    need(len(vertices) == count, 'complete exclusion graph cardinality')
    need(min(vertices) >= threshold, 'no smaller source in exclusion graph')
    for x in vertices:
        for y, _ in inverse(x):
            need(y > height or y in vertices, 'all below-height predecessor edges closed')
    return vertices


def cutoff_checks():
    # Closure, rather than an odd-count or clock cutoff, certifies absence.
    closed_exclusion(7586, 638467, 2247, 415)
    closed_exclusion(7586, 60688, 2247, 39)
    path = trace(2047, DEEP_WORD)
    need((len(DEEP_WORD), DEEP_WORD.count('1'), path[-1], max(path)) ==
         (52, 34, 7586, 638468), 'full deep-window excursion witness')
    price = full_guard(2247, 3, 2047, DEEP_WORD)
    need(price == F(2**49, 3**31) < 1 and 2047 < 2247, 'strict original price and source')
    orig = trace(2247, '111')
    first = next((i, orig.index(x)) for i, x in enumerate(path) if x in orig)
    need(first == (50, 1), 'first displayed merger is at 3371, before endpoint 7586')
    need(2247 == 2**3*281-1 and 7586 == 3**3*281-1, 'literal deep-run geometry')
    examine(2247, 3, 2047, DEEP_WORD)
    closed_exclusion(61, 4615, 61, 60)
    path = trace(47, RETURN_WORD)
    need(path[-1] == 61 and max(path) == 4616, 'independent long-return height witness')

    # These are four positive examples, not a completeness census over sources.
    for n, depth, endpoint, u, peak in (
            (2247, 3, 7586, 1819, 638468),
            (4495, 4, 22760, 4255, 3405068),
            (4783, 4, 24218, 4591, 4076810),
            (9111, 3, 30752, 7279, 851138)):
        need(trace(n, '1'*depth)[-1] == endpoint, 'positive deep-window example')
        x, seen, path = u, set(), []
        while x not in seen:
            need(len(path) < 10000, 'declared finite example orbit completes')
            seen.add(x)
            path.append(x)
            x = step(x)
        need(endpoint in path and n not in path, 'fresh head outside the start ancestor set')
        arc = path[:path.index(endpoint)+1]
        word = ''.join(str(x % 2) for x in arc[:-1])
        need(max(arc) == peak > 8*endpoint and u < n, 'head omitted by the eightfold ceiling')
        full_guard(n, depth, u, word)
    print('CUTOFF exact least heights 638468 and 4616; four deep-window omitted heads')


def persistent_checks(witnesses):
    for record in witnesses:
        n = record['n']
        tree = Frontier(n)
        x, maximum, found = n, n, None
        for t in range(81):
            maximum = max(maximum, x)
            tree.seed(x, t)
            tree.expand(8*maximum)
            smaller = [u for u in tree.visited if u < n]
            if smaller:
                u = min(smaller)
                contact, word = tree.visited[u]
                found = (t, contact, u, word)
                break
            x = step(x)
        need(found is not None, 'finite persistent control resolves within declared clocks')
        t, contact, u, word = found
        need((t, contact, u, word) == (record['t'], record['t'], record['u'], record['word']),
             'retained first discovery for this traversal')
        price = full_guard(n, contact, u, word)
        need(price == F(record['price']), 'retained exact original price')
        need(set(tree.visited) == set(graph(x, tree.height)),
             'persistent state set equals fresh complete endpoint graph')
        if n < 3000:
            tree.replay()
        for value in tree.visited:
            for child, _ in inverse(value):
                need(child in tree.visited or child in tree.pending,
                     'no cut child lost from the persistent frontier')

    tree = Frontier(2247)
    tree.seed(7586, 3)
    tree.expand(60688)
    need(min(tree.visited) == 2247, 'low envelope has no smaller source')
    old = set(tree.visited)
    tree.expand(638468)
    need(old <= set(tree.visited) and 2047 in tree.visited, 'saved excursion resumes')
    need(len(tree.visited) == 3262, 'entire reopened inverse graph')
    tree.replay()
    print('PERSISTENT seven fixed-source discoveries; complete graph comparisons; saved boundary replay')


def controls():
    for a, b in ((3, -1), (5, 1)):
        tree, x = Frontier(5, a, b), 5
        for t in range(18):
            tree.seed(x, t)
            tree.expand(512)
            x = step(x, a, b)
        tree.replay()
        need(min(tree.visited) == 5, 'native component minimum retained')
    for u in range(1, 871):
        x, seen = u, set()
        while x not in seen:
            need(x != 8383, 'all-clock 871 fixed-endpoint exclusion')
            need(len(seen) < 10000, 'every declared smaller orbit completes')
            seen.add(x)
            x = step(x)
    need(trace(871, '11101111110')[-1] == 8383, '871 original endpoint')
    word = '1101111101011011101111010011101101111110011110'
    need(full_guard(159, 12, 27, word) == F(2**34, 3**23), 'full 159/27 control')
    for a in (3, 5):
        need(F(1, 2)+F(a, 2)/a == 1, 'theta-one root exists in both scalar models')
    for a, b in ((3, 1), (3, -1), (5, 1)):
        for d in range(1, 13):
            m = next(q for q in range(1, 20) if q % 2 and (2**d*q-b) % (a-2) == 0)
            x = (2**d*m-b)//(a-2)
            need(trace(x, '1'*d, a, b)[-1]*(a-2)+b == a**d*m,
                 'native two-place odd-run identity')
    x, kappa, s = 1, F(1), 0
    for _ in range(20):
        if x % 2:
            s += 1
        else:
            kappa *= F(x+2, x+1)
        x = step(x)
    need(kappa == F(4, 3)**10 > 10 and F((x+1)*2**20, 3**s) == 2*kappa,
         'finite kappa identity and failure of unconditional closeness')
    for t in range(1, 8):
        for r in range(2**t):
            x, y, s = r, r+2**t, 0
            for _ in range(t):
                s += x % 2
                x, y = step(x), step(y)
            need(y-x == 3**s and (y-x) % 2 == 1, 'exact earlier-residue parity lift')
    need(F(9*(7-7), 4096) == 0, 'admissible seed-seven zero')
    print('CONTROLS full 159/27; all 870 smaller sources for 871/8383; native maps and zero')


def main():
    evidence_parser(__doc__).parse_args()
    witnesses = json.loads((ASSETS/'heads.json').read_text())
    need(len(witnesses) == 7, 'all retained persistent witnesses present')
    cutoff_checks()
    persistent_checks(witnesses)
    controls()
    budget_checks(witnesses)
    potential_checks()
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())
