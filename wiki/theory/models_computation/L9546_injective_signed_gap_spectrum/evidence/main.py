"""Exact signed-digit injectivity, native residue support and one
origin-sensitive split intersection with a phase-invariant translated control.
"""

from itertools import product
from pathlib import Path
import sys

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parents[2] /
    'L9541_exact_guarded_composition_certificates' / 'evidence' / 'util'))
from hf_native import classes, passes, require, signed_data, standard


def injectivity(quick):
    limit = 4 if quick else 6
    count = 0
    for k in range(1, limit+1):
        for letters in product('AB', repeat=k):
            word = ''.join(letters)
            q, aa = signed_data(word)
            raw = [(-sum(a*d for a, d in zip(aa, digits))) % q
                   for digits in product((-1, 0, 1), repeat=len(aa))]
            require(len(raw) == len(set(raw)) == 3**word.count('B'))
            require(set(raw) == {x for x in range(q) if passes(word, x)}, word)
            count += 1
    print(f'complete signed/native comparison through length {limit}: {count} words')


def translated_split():
    s4 = standard()[4]
    p, q, left = classes(s4)
    _, qq, right = classes(s4)
    inv = pow(p, -1, qq)
    target = {inv*r % qq for r, v in right}
    sources = {}
    for r, v in left:
        for t in range(1 if r == 0 else 0, (45321-r)//q+1):
            sources.setdefault((inv*v+t) % qq, []).append(r+q*t)
    require(len(sources) == 176)
    require(not target.intersection(sources))
    shift = 420514
    translated = {(r+shift) % qq for r in target}
    hits = [d for r in translated.intersection(sources) for d in sources[r]]
    require(hits and min(hits) == 19683)
    require(not passes(s4*2, 19683), 'translated control must not become a native witness')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for name, function in [
        ('injective signed digits agree with every native residue', lambda: injectivity(args.quick)),
        ('actual empty split and translated set with a hit', translated_split),
    ]:
        try:
            function()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
