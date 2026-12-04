"""Replay the three complete exclusions and every retained partial-cover leaf.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick use the same exact coverage. Expected runtime: a minute.
Run-length path composition is exact; all checks survive python -O.
No output file is written. The partial consumer interfaces do not settle
their 9468 explicitly open leaves or the other residual cylinders.
"""

from collections import Counter
from functools import lru_cache
import gzip
from itertools import groupby
import json
from pathlib import Path

from tools import Checker, evidence_parser

evidence_parser(__doc__).parse_args()
CHECKER = Checker(quiet=True)
HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
RESEARCH = ROOT / 'wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/assets'


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def v2(n):
    require(n != 0, 'valuation argument is nonzero')
    return (n & -n).bit_length()-1


def rle(word):
    return [[e, sum(1 for _ in run)] for e, run in groupby(word)]


@lru_cache(None)
def block(e, count):
    require(e > 0 and e % 3 == 1 and count > 0, 'permitted run exponent and positive length')
    P, Q = 3**count, 2**(e*count)
    W, rem = divmod(P-Q, 3-2**e)
    require(rem == 0, 'exact geometric numerator')
    return P, Q, W


def replay(source, bits, residue, path, word):
    level, offset = source
    A, C = 14 << bits, 14*residue-5
    if path:
        A, C = A*8**level, 14*(8**level*residue-offset)-5
    require(C > 0 and C % 2 == 1, 'positive odd initial physical numerator')
    length = 0
    for e, count in word:
        P, Q, W = block(e, count)
        require(e*count < v2(A), 'whole run is uniform on the cylinder')
        A, ar = divmod(P*A, Q)
        C, cr = divmod(P*C+5*W, Q)
        require(ar == cr == 0 and C > 0 and C % 2 == 1, 'exact odd run endpoint')
        length += count
    return A, C, length


def cover(row):
    base, root = row['bits'], row['residue']
    leaves = row['leaves']
    require(bool(leaves), 'nonempty cylinder cover')
    B = max(leaf['bits'] for leaf in leaves)

    def reverse(r, b):
        return int(format(r, f'0{b}b')[::-1], 2)

    intervals = []
    for leaf in leaves:
        b, r = leaf['bits'], leaf['residue']
        require(b >= base and 0 <= r < 2**b and (r-root) % 2**base == 0,
                'canonical leaf contained in its parent cylinder')
        start = reverse(r, b) << (B-b)
        intervals.append((start, start+2**(B-b)))
    cursor = reverse(root, base) << (B-base)
    for start, stop in sorted(intervals):
        require(start == cursor and stop > start, 'disjoint contiguous reversed-bit cover')
        cursor = stop
    require(cursor == (reverse(root, base)+1)*2**(B-base), 'exact complete parent mass')


closed = json.loads((HERE/'assets/closed_cylinders.json').read_text())
require([(r['source'][1], r['residue'], len(r['leaves'])) for r in closed] == [
    (8048, 48316505212346850350113926, 2),
    (11176, 65892202892652735983540870, 6),
    (10472, 80519321870048552395243684, 2),
], 'the three specified complete certificates')
for row in closed:
    cover(row)
    for leaf in row['leaves']:
        A, C, _ = replay(row['source'], leaf['bits'], leaf['residue'],
                         leaf['path'], rle(leaf['word']))
        e = leaf['forbidden_exponent']
        require(e % 3 != 1 and v2(3*C+5) == e < v2(A), 'forced forbidden row')


known = {tuple(r['state']) for r in json.loads((RESEARCH/'pair_level_five_subset.json').read_text())}


def reductions(level, offset):
    yield level, offset
    while level >= 2 and (offset-15) % 64 == 0:
        level, offset = level-2, (offset-15)//64
        yield level, offset


partial = []
for path in sorted((HERE/'assets').glob('partial_cover_*.json.gz')):
    with gzip.open(path, 'rt') as handle:
        partial.append(json.load(handle))
sources = []
for row in json.loads((RESEARCH/'residual_pair_frontier.json').read_text()):
    for cylinder in row['cylinders']:
        sources.append((cylinder['residue'], *row['root'], cylinder['bits']))
require(len(sources) == 98, 'held residual input has 98 cylinders')
require([(r['residue'], *r['source'], r['bits']) for r in partial] == sorted(sources)[:10],
        'the ten smallest specified residual inputs')
totals = Counter()
for row in partial:
    cover(row)
    counts = Counter(leaf['kind'] for leaf in row['leaves'])
    require(counts == row['counts'], 'complete per-input leaf counts')
    totals.update(counts)
    for leaf in row['leaves']:
        kind = leaf['kind']
        if kind == 'reject':
            A, C, _ = replay(row['source'], leaf['bits'], leaf['residue'], leaf['path'], leaf['word'])
            e = leaf['forbidden_exponent']
            require(e % 3 != 1 and v2(3*C+5) == e < v2(A), 'partial cover forced rejection')
            continue
        ends = [replay(row['source'], leaf['bits'], leaf['residue'], path, leaf[key])
                for path, key in enumerate(('P_word', 'Q_word'))]
        require(min(p[2] for p in ends) >= leaf['clock'], 'both retained paths reach the saved clock')
        if kind == 'open':
            continue
        require(ends[0][2] == ends[1][2] == leaf['clock'], 'consumer uses equal physical clocks')
        if kind == 'merge':
            require(ends[0][:2] == ends[1][:2], 'identical coalesced affine endpoints')
            continue
        require(kind in ('known', 'terminal'), 'recognized nonopen consumer type')
        level, offset = leaf['target']
        high = leaf['high']
        (la, lc, _), (ha, hc, _) = ends[1-high], ends[high]
        require(ha == 8**level*la and hc+5 == 8**level*(lc+5)-14*offset,
                'exact consumer signature on the full ordinary cylinder')
        red = list(reductions(level, offset))
        if kind == 'known':
            require(any(s in known for s in red), 'consumer belongs to the held terminal subset')
        else:
            require(any(l > 0 and (21*a == 5*(8**l-1) or a == 0 and l % 2 == 1)
                        for l, a in red), 'explicit terminal signature')
require(totals == {'reject': 65927, 'known': 118, 'open': 9468}, 'all leaves retained with their actual standing')
raise SystemExit(CHECKER.finish())
