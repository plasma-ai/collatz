"""Integer-certified characteristic cells, boundary words, occurrence covers and ordered descriptors, including every intervening length through 665."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] /
    'L9541_exact_guarded_composition_certificates' / 'evidence' / 'util'))

from tools import Checker, evidence_parser
from hf_native import require, standard, trace, replay, passes, classes, least_through
from collections import Counter
from hf_rotation import sub, cmp, points, maxgap, code, descriptor, concat


def run(checker, name, function):
    try:
        function()
    except Exception as error:
        checker.check(name, False, repr(error))
    else:
        checker.check(name, True)


CANDIDATES = [1,2,3,5,7,12,17,29,41,53,94,147,200,253,306,359,665,971,1636,16266]
EXPECTED = {
    12: {12:4,17:8,53:1}, 41:{41:11,53:30,94:1},
    53:{53:40,94:13,359:1}, 306:{306:52,359:254,971:1},
    359:{359:305,665:1,971:54}, 665:{665:305,971:360,16266:1},
    971:{971:664,1636:1,16266:307},
}


def cover(length):
    n = next(n for n in CANDIDATES if cmp(maxgap(n), length) <= 0)
    require(n == 1 or cmp(maxgap(n-1), length) > 0, 'minimal cover')
    return n


def cells(limit):
    count = 0
    for k in range(1, limit+1):
        pp = points(k+1)
        word = list(code((0,0), k, 'right'))
        h = code((0,0), k+1, 'right')[1:]
        found = False
        for i, (lo, hi) in enumerate(zip(pp, pp[1:]+((1,0),))):
            if i:
                j = -lo[1]
                require(word[j-1] == 'A')
                word[j-1] = 'B'
                if j < k:
                    require(word[j] == 'B')
                    word[j] = 'A'
            ell = sub(hi,lo)
            cover(ell)
            if cmp(lo,(-1,1)) < 0 and cmp((-1,1),hi) < 0:
                require(''.join(word) == h)
                require(cmp(ell,maxgap(k+1)) == 0)
                found = True
            count += 1
        require(found, 'characteristic phase in a longest cell')
        require(''.join(word) == code((0,0), k, 'left'))
    require(count == limit*(limit+3)//2)


def scales():
    for k, expected in EXPECTED.items():
        pp = points(k+1)
        counts = Counter()
        words = set()
        for lo, hi in zip(pp, pp[1:]+((1,0),)):
            word = code(lo,k,'right')
            require(word == code(hi,k,'left'), 'both boundary codings')
            words.add(word)
            counts[cover(sub(hi,lo))] += 1
        require(len(words) == k+1)
        require(dict(counts) == expected, (k, counts))


def descriptors():
    ss = standard()
    lower = code((0,0), len(ss[-1])+1, 'right')
    require(code((0,0),len(lower),'left') == 'B'+lower[1:])
    for s in ss[1:]:
        require(s == lower[1:len(s)+1])
        require(concat(descriptor('B'),descriptor(s)) == descriptor('B'+s))
    for n, a in enumerate([1,1,2,2,3,1,5,2,23],1):
        if n >= 2:
            value = (1,1,0)
            for j in range(a):
                value = concat(value,descriptor(ss[n-1]))
            value = concat(value,descriptor(ss[n-2]))
            require(value == descriptor(ss[n]))


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    limit = 53 if args.quick else 665
    run(checker, f'all phase cells and both limiting conventions through {limit}', lambda: cells(limit))
    run(checker, 'exact characteristic-scale occurrence prices and boundaries', scales)
    run(checker, 'ordered standard descriptors through 15601 and the separate initial B', descriptors)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
