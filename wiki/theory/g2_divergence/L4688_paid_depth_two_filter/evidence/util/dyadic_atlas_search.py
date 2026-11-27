"""Bounded exact atlas search allowing odd as well as even dyadic exponents."""
from fractions import Fraction as F
from pathlib import Path
import json
from carry_checks import ev
from sparse_atlas_search import uniform
from excursion_reset import transition

HERE=Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(exist_ok=True)


def closed(k,p,d):
    queue=[(0,F(-5))]
    seen=set()
    rows=[]
    while queue and len(seen)<40:
        delta,q=queue.pop()
        if (delta,q) in seen:
            continue
        if not uniform(k,q):
            return None
        seen.add((delta,q))
        outs=[]
        for depth in (0,d):
            following=transition(k,p,delta,q,depth)
            outs.append([depth,following[0],str(following[1])])
            queue.append(following)
        rows.append([delta,str(q),outs])
    return rows if not queue else None


def main():
    rows=[]
    tested=0
    for k in range(3,17):
        found=[]
        for p in range(1,1 << k,2):
            for d in (3,4,5):
                tested+=1
                answer=closed(k,p,d)
                if answer is not None:
                    item=dict(k=k,p=p,d=d,states=answer)
                    rows.append(item)
                    found.append(item)
        print(json.dumps(dict(k=k,tested=tested,found=found)),flush=True)
    (HERE/'dyadic_atlas_search.json').write_text(json.dumps(dict(tested=tested,rows=rows),indent=2)+'\n')


if __name__=='__main__':
    main()
