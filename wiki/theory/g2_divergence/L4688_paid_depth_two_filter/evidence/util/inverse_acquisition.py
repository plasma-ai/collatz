"""Guarded original acquisition of the uniform sparse-gap charts.

The search is deliberately a beam, not an impossibility certificate.  All
retained successful words are replayed on the whole binary cylinder by an
affine identity and on three positive lifts by literal shortcut steps.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys
from carry_checks import ev, require

HERE = Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(exist_ok=True)


def v2(x):
    return (x & -x).bit_length()-1


def acquire(head, p, k, q, phase=0, stages=14, width=500,
            split_depth=0, split_residue=0):
    word = head+ev.I*8
    n, period = ev.seed(word), 1 << len(word)
    n += period*split_residue
    period *= 3**split_depth
    dn = v2(n+1)
    x, actual = ev.word_run(n, len(head))
    require(actual == head, 'input cylinder')
    b = F(p, 1 << k)*(x+5)+q
    a = F(p, 1 << k)*F(3**head.count('1'), 1 << len(head))*period
    if b.denominator != 1 or a.denominator != 1 or b <= 0:
        return dict(integral=False)
    a, b = int(a), int(b)
    for _ in range(phase):
        require(a % 2 == 0, 'output phase uniform parity')
        if b % 2:
            a, b = 3*a//2, (3*b+1)//2
        else:
            a, b = a//2, b//2
    ta, tb = a, b

    def score(aa, bb):
        depth = min(v2(aa), v2(bb+1))
        ratio = max(aa/period, (bb+1)/(n+1))
        return 9*math.log2(ratio)+8*(dn-depth)

    def bound(aa, bb):
        depth = min(v2(aa), v2(bb+1))
        ratio = max(F(aa, period), F(bb+1, n+1))
        return ratio**9*F(2)**(8*(dn-depth))

    queue = [(a,b,'',0)]
    seen = {(a,b)}
    best = (score(a,b), a,b,'',0)
    found = None
    level = 0
    for level in range(stages):
        candidates = []
        for a,b,w,odds in queue:
            for evens in range(33):
                aa, bb = a << evens, b << evens
                if aa % 3 or bb % 3 != 2:
                    continue
                aa, bb = 2*aa//3, (2*bb-1)//3
                ww, oo = '1'+'0'*evens+w, odds+1
                while bb > 0:
                    ss = score(aa,bb)
                    if ss < best[0]:
                        best = ss,aa,bb,ww,oo
                    if ss < 0 and bound(aa,bb) < 1:
                        found = aa,bb,ww,oo
                        break
                    if aa % 3 or bb % 3 != 2 or oo >= head.count('1')+1+split_depth:
                        break
                    aa,bb = 2*aa//3,(2*bb-1)//3
                    ww,oo = '1'+ww,oo+1
                if found:
                    break
                if bb > 0 and (aa,bb) not in seen and oo < head.count('1')+1+split_depth:
                    seen.add((aa,bb))
                    candidates.append((aa,bb,ww,oo))
            if found:
                break
        if found:
            break
        candidates.sort(key=lambda item: score(item[0],item[1]))
        queue = candidates[:width]
        if not queue:
            break
    result = dict(integral=True,phase=phase, visited=len(seen), stages=level+1,
                  best_log2_bound=best[0], best_word=best[3], found=found is not None,
                  split_depth=split_depth,split_residue=split_residue)
    if found:
        a,b,w,odds = found
        for lift in (0,1,2,11):
            endpoint, out = ev.word_run(b+a*lift, len(w))
            require(out == w and endpoint == tb+ta*lift, 'actual original ancestor')
            require(ev.price(b+a*lift)<ev.price(n+period*lift), 'original price')
        require(F(3**w.count('1'), 1 << len(w))*a == ta,
                'whole-cylinder slope equality')
        require(F(3**w.count('1')*(b+1)+ev.deposit(w), 1 << len(w)) == tb+1,
                'whole-cylinder intercept equality')
        result.update(original_residue=str(n), modulus_exponent=len(word),
                      ternary_multiplier=3**split_depth,
                      source_slope=str(F(a,period)),
                      source_intercept=str(F(b)-F(a,period)*n),
                      price_bound=str(bound(a,b)), source_word=w, source_odds=odds)
    return result


def main():
    kind = sys.argv[1] if len(sys.argv)>1 else 'depth3'
    if kind == 'depth3':
        heads = [('depth3',ev.I*6+'1110')]
    elif kind == 'varied':
        heads = [(f'r{r}d{d}',ev.I*r+'1'*d+'0') for r in (1,2,3,6,12) for d in (3,4,5,6)]
    elif kind in ('old','new_old','split_old'):
        heads = [('Q',ev.Q)]
    else:
        raise ValueError(kind)
    charts = [(15,4,F(-5)),(11,4,F(-5)),(13,4,F(-5)),
              (33,4,F(-13)),(39,4,F(-13)),(35,6,F(-5)),(113,8,F(-5))]
    if kind == 'new_old':
        charts = [(631,10,F(-5)),(1893,10,F(-13)),
                  (835,10,F(-5)),(2505,10,F(-14)),
                  (19203,16,F(-5)),(26963,16,F(-5)),(27907,16,F(-5)),
                  (5483,13,F(-5)),(5951,13,F(-5))]
    if kind == 'split_old':
        charts = [(13,4,F(-5)),(15,4,F(-5)),(631,10,F(-5)),(835,10,F(-5))]
    rows=[]
    for name,head in heads:
        for p,k,q in charts:
            splits=[(0,0)] if kind!='split_old' else [(h,c) for h in (1,2) for c in range(3**h)]
            for h,c in splits:
                for phase in (0,1,2,3):
                    row = acquire(head,p,k,q,phase,split_depth=h,split_residue=c)
                    row.update(name=name, head=head, chart=[p,k,str(q)])
                    rows.append(row)
                    print(json.dumps({key:value for key,value in row.items()
                         if key not in ('original_residue','price_bound','head','best_word')}),flush=True)
                    if row.get('found'):
                        break
            if rows[-1].get('found') and kind == 'varied':
                break
    (HERE/f'inverse_acquisition_{kind}.json').write_text(json.dumps(rows,indent=2)+'\n')


if __name__ == '__main__':
    main()
