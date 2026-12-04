"""First homogeneous crossing versus native ordinary source descent."""
from fractions import Fraction
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]/'output'/'construction'


def inspect(x,d=3,c=1,limit=10000):
    n=x
    A=T=C=0
    power=1
    floor=x
    boundaries=0
    clock=n.bit_length()
    local_A=0
    seen={n}
    while T<limit:
        v=d*n+c
        a=(v&-v).bit_length()-1
        C=d*C+c*(1<<A)
        A+=a
        T+=1
        power*=d
        n=v>>a
        local_A+=a
        if local_A>=clock or n==1:
            boundaries+=1
            local_A=0
            clock=n.bit_length()
        floor=min(floor,n)
        if n<x or power < (1<<A):
            return dict(x=x,d=d,c=c,T=T,A=A,C=C,n=n,
                        boundaries=boundaries,native_descent=n<x,
                        homogeneous_cross=power<(1<<A),
                        q=[C,power],minimum=floor)
        if n in seen:
            return dict(x=x,d=d,c=c,T=T,A=A,C=C,n=n,
                        boundaries=boundaries,native_descent=False,
                        homogeneous_cross=False,cycle_detected=True,
                        q=[C,power],minimum=floor)
        seen.add(n)
    raise ValueError(('step limit',x,d,c))


def main(quick=False):
    maps=[]
    for d,c in ((3,1),(3,-1),(5,1)):
        failure=[]
        first=None
        discrepancy=[]
        count=0
        censored=0
        cycles=[]
        top=(1<<10 if quick else 1<<18) if d==3 else 1<<10
        for x in range(3,top,2):
            try:
                row=inspect(x,d,c,2000)
            except ValueError:
                if d==5:
                    censored+=1
                    continue
                raise
            count+=1
            if row.get('cycle_detected'):
                cycles.append(row)
            if row['homogeneous_cross'] and not row['native_descent']:
                failure.append(row)
                if len(failure)>=20:
                    break
            if row['native_descent'] and not row['homogeneous_cross']:
                discrepancy.append(row)
            if first is None or Fraction(*row['q'])>Fraction(*first['q']):
                first=row
        if (d,c)==(3,1) and (failure or discrepancy):
            raise ValueError('target first-crossing scan mismatch')
        maps.append(dict(d=d,c=c,checked=count,bound=top,
                         censored_at_2000_edges=censored,
                         cycles=cycles,
                         false_crossings=failure,
                         descent_without_cross=discrepancy[:20],
                         max_q=first))
        print('map',d,c,'checked',count,'false crossings',len(failure),
              'descent without crossing',len(discrepancy),
              'max q',float(Fraction(*first['q'])),flush=True)
        if failure:
            print('first',failure[0],flush=True)
    (OUT/'crossing_scan.json').write_text(json.dumps(maps,indent=2)+'\n')
