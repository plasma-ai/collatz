"""Search actual mixed inverse ancestors of the new uniform graph sources.

The original is n=r+2^88 K on Q followed by six copies of 110. Every
retained inverse is integral for EVERY K>=0. Price bounds are exact; the
beam search is explicitly incomplete if it returns no paid source.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys
from carry_checks import ev, require

HERE = Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(exist_ok=True)
WORD = ev.Q+ev.I*6
N = ev.seed(WORD)
PERIOD = 1 << len(WORD)


def val2(n):
    return (n & -n).bit_length()-1


def price_bound(a, b):
    depth = min(val2(a), val2(b+1))
    ratio = max(F(a, PERIOD), F(b+1, N+1))
    return ratio**9*F(2)**(8*(4-depth)), depth


def main():
    rows = json.loads((HERE/'attack_atlas.json').read_text())['rows']
    results = []
    phases = (1,2,3) if len(sys.argv)>1 else (0,)
    for chart, phase in ((r, t) for r in rows for t in phases):
        k, p, q = chart['k'], chart['p'], F(chart['q'])
        x, _ = ev.word_run(N, len(ev.Q))
        initial_b = F(p, 1 << k)*(x+5)+q
        initial_a = F(p, 1 << k)*F(3**ev.Q.count('1'), 1 << len(ev.Q))*PERIOD
        require(initial_a.denominator == initial_b.denominator == 1, 'uniform original cylinder')
        a0, b0 = int(initial_a), int(initial_b)
        for _ in range(phase):
            if b0 % 2:
                a0, b0 = 3*a0//2, (3*b0+1)//2
            else:
                a0, b0 = a0//2, b0//2
        queue = [(a0, b0, '', 0)]
        visited = {(a0, b0)}
        best = (price_bound(a0, b0)[0], a0, b0, '')
        found = None
        for level in range(18):
            candidates = []
            for a, b, word, odds in queue:
                for evens in range(13):
                    aa, bb = a << evens, b << evens
                    if aa % 3 or bb % 3 != 2:
                        continue
                    aa, bb = 2*aa//3, (2*bb-1)//3
                    newword, newodds = '1'+'0'*evens+word, odds+1
                    # Test every successive member of the automatic all-odd
                    # chain, rather than refreshing a new endpoint source.
                    while True:
                        if bb <= 0:
                            break
                        bound, depth = price_bound(aa, bb)
                        if bound < best[0]:
                            best = bound, aa, bb, newword
                        if bound < 1:
                            found = dict(a=str(aa), b=str(bb), word=newword,
                                         original_depth_floor=depth, price_bound=str(bound),
                                         odd_count=newodds)
                            break
                        if aa % 3 or bb % 3 != 2 or newodds >= 44:
                            break
                        aa, bb = 2*aa//3, (2*bb-1)//3
                        newword, newodds = '1'+newword, newodds+1
                    if found:
                        break
                    if (aa, bb) not in visited and newodds < 44:
                        visited.add((aa, bb))
                        candidates.append((aa, bb, newword, newodds))
                if found:
                    break
            if found:
                break
            candidates.sort(key=lambda r: price_bound(r[0], r[1])[0])
            queue = candidates[:1200]
            if not queue:
                break
        if found:
            a, b, word = int(found['a']), int(found['b']), found['word']
            for lift in (0, 1, 2, 11):
                start = b+a*lift
                target, actual = ev.word_run(start, len(word))
                require(actual == word and target == b0+a0*lift, 'literal source word')
                require(ev.price(start) < ev.price(N+PERIOD*lift), 'literal original payment')
        results.append(dict(chart={k:chart[k] for k in ('k','p','q')}, phase=phase,
                            visited=len(visited), levels=level+1,
                            best_price_bound=str(best[0]), best_word=best[3],
                            found=found))
        print(json.dumps(dict(chart=results[-1]['chart'], phase=phase, visited=len(visited),
                              levels=level+1, found=found is not None,
                              best_price_bound=float(best[0]),
                              best_word=best[3]), indent=2), flush=True)
    suffix = '_phases' if len(sys.argv)>1 else ''
    (HERE/f'attack_ancestors{suffix}.json').write_text(json.dumps(dict(original_residue=str(N),
                    binary_modulus_exponent=len(WORD), rows=results), indent=2)+'\n')


if __name__ == '__main__':
    main()
