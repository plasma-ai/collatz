"""Test whether full mixed-prime residuals must span dimension two."""

from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path

from .ledger import ROWS, need, prefix, rho, source

OUTPUT = Path(__file__).resolve().parents[1] / 'output'


def compositions(total, count):
    for cuts in combinations(range(1, total), count-1):
        points = (0, *cuts, total)
        yield [points[i+1]-points[i] for i in range(count)]


def dependent(a, b):
    pivot = next((i for i, x in enumerate(a) if x), None)
    if pivot is None:
        return True
    return all(a[pivot]*y == b[pivot]*x for x, y in zip(a, b))


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    checked = sources = states = 0
    for K in range(2, 13):
        totals = [E for E in range(K, 2*K) if 3**K < 1<<E and (1<<E)*3**K < 10**K]
        for E in totals:
            for word in compositions(E, K):
                if word != min(word[j:]+word[:j] for j in range(K)):
                    continue
                checked += 1
                n, q = ROWS.reduced(*ROWS.cycle(word))
                if min(n) <= 3*q or len(set(n)) != K:
                    continue
                need(q>1,'unexpected nontrivial integer source: retain and examine')
                order = sorted(range(K), key=n.__getitem__)
                aa = [F(n[order[0]]-3*q, 2*q)]
                aa += [F(n[j]-n[i]-2*q,2*q) for i,j in zip(order,order[1:])]
                if min(aa) < 0:
                    continue
                sources += 1
                for d in (1,2,3,4,6,8,12,16,24,32):
                    if any(ROWS.certificate(n,q,2*p*d) is not None for p in (1,2,3,6)):
                        continue
                    states += 1
                    b=[(x-rho(x,d))/d for x in aa]
                    b2=[(x-rho(x,2))/2 for x in b]
                    b3=[(x-rho(x,3))/3 for x in b]
                    if dependent(b2,b3):
                        need(any(b2) and any(b3),'nonzero rational predecessor states')
                        record=source('mixed_rank_counterexample',word)
                        record['deciding_d']=d
                        record['b']=b
                        record['b2']=b2
                        record['b3']=b3
                        record['rho6']=[rho(x,6) for x in b]
                        record['counts']={'words':checked,'sources':sources,'states':states}
                        (OUTPUT/'mixed_rank.json').write_text(json.dumps(record,default=str,indent=2)+'\n')
                        print('COUNTEREXAMPLE',word,'q',q,'d',d,'rho6',record['rho6'])
                        print('y', [str(F(x,q)) for x in n], 'rank',order)
                        print('b',list(map(str,b)),'b2',list(map(str,b2)),'b3',list(map(str,b3)))
                        print(record['counts'])
                        raise ValueError('dependent pair in the stated finite test')
        print('completed K',K,'words',checked,'sources',sources,'states',states,flush=True)
    need((checked, sources, states) == (14235, 196, 1), 'bounded composition domain and coverage')
    print('NO WITNESS in stated bounded search',checked,sources,states)


if __name__=='__main__':
    main()
