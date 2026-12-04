"""Complete word-determined strict head test at the declared finite anchors.

No head length, price-denominator or offset cap is imposed: j<=source odds
and strict original price bound its length. Native heads beyond that cut
remain outside the test.
"""
import json
from fractions import Fraction as F
from pathlib import Path
from .cut_counts import counter, Cap
from .words import info, source, follow

def test(word, tag, cap=1800000):
    bits = ''.join(('110' if x == 'A' else '101' for x in word))
    N, J, C = info(bits)
    if tag == 'own':
        target_slope = F(3 ** J, 2 ** N)
        target_offset = F(C, 2 ** N)
    else:
        target_slope = F(5 * 3 ** J, 2 ** (N + 1))
        target_offset = F(5 * C + 15 * 2 ** N, 2 ** (N + 1))
    records = []
    nodes = 0
    for j in range(1, J + 1):
        smax = j - 1
        while F(3 ** j, 2 ** (smax + 1)) > target_slope:
            smax += 1
        if smax < j:
            continue
        r = target_offset.numerator * pow(target_offset.denominator, -1, 3 ** j) % 3 ** j
        try:
            rows, work, words, count = counter(r, j, smax, 0, cap)
        except Cap:
            return dict(word=word, tag=tag, status='cap', finished_odds=j - 1, nodes=nodes)
        nodes += work
        for rr, num in rows:
            s = smax + rr
            h = next(words(r, j, s))
            _, _, ch = info(h)
            slope = target_slope * F(2 ** s, 3 ** j)
            offset = target_offset * F(2 ** s, 3 ** j) - F(ch, 3 ** j)
            if not slope < 1:
                raise ValueError('Exact obligation: slope < 1')
            actual = []
            for lift in (0, 1, 7):
                n = source(bits + '110') + lift * 2 ** (N + 3)
                b = slope * n + offset
                if not (b.denominator == 1 and b > 0):
                    raise ValueError('Exact obligation: b.denominator == 1 and b > 0')
                endpoint = follow(n, bits)
                target = endpoint if tag == 'own' else F(5 * (endpoint + 3), 2)
                if not (target.denominator == 1 if isinstance(target, F) else True):
                    raise ValueError('Exact obligation: target.denominator == 1 if isinstance(target, F) else True')
                if not follow(int(b), h) == target:
                    raise ValueError('Exact obligation: follow(int(b), h) == target')
                actual.append(dict(n=str(n), b=str(b)))
            records.append(dict(j=j, length=s, count=num, head=h, price=str(slope), offset=str(offset), ordinary=actual))
        count.cache_clear()
    return dict(word=word, tag=tag, status='complete', nodes=nodes, heads=records)

def main():
    ws = ['AAABBBA', 'AAABBBABBB', 'AAABBBAAAAAAAA', 'AAABBABABABAB', 'AAAABBBABBB', 'AAABBBBBBBBA', 'AAABBAABAABAA', 'AAABABABBBAAA']
    rows = []
    for word in ws:
        for tag in ('own', 'F'):
            row = test(word, tag)
            rows.append(row)
            print(json.dumps(dict(word=word, tag=tag, status=row['status'], counts=sum((h['count'] for h in row.get('heads', []))), nodes=row['nodes'])), flush=True)
            Path(__file__).resolve().parents[1].joinpath('output', 'early_heads.json').write_text(json.dumps(rows, indent=2) + '\n')
if __name__ == '__main__':
    main()
