"""Complete graph below each declared native height, with every vertex checked."""
import json
from fractions import Fraction
from math import gcd

from .core import affine, need, phases

def cycles_below(m,d,M):
    # Every one of these M-1 integers is a graph vertex, whether or not
    # it is reached from the dyadic-seed family.
    outgoing={x:((m*x+d)//2 if x%2 else x//2) for x in range(1,M)}
    done=set()
    cycles=[]
    for start in range(1,M):
        if start in done:continue
        active={}
        path=[]
        x=start
        while x in outgoing and x not in active and x not in done:
            active[x]=len(path)
            path.append(x)
            x=outgoing[x]
        if x in active:
            cyc=path[active[x]:]
            j=cyc.index(min(cyc))
            cyc=cyc[j:]+cyc[:j]
            word=''.join(str(y%2) for y in cyc)
            A,S,Q=affine(word,m)
            need((Q-A)*cyc[0]==d*S,'full graph cycle divisor')
            need(phases(word,m,d)==list(map(Fraction,cyc)),'all graph phases')
            common=0
            for y in cyc:common=gcd(common,y)
            cycles.append(dict(minimum=min(cyc),maximum=max(cyc),
                               word=word,p=len(word),k=word.count('1'),
                               D=Q-A,S=S,phase_gcd=common,
                               min_above_d=min(cyc)>d))
        done.update(path)
    need(done==set(range(1,M)),'every bounded-height vertex examined')
    cycles.sort(key=lambda row:row['maximum'])
    return dict(m=m,d=d,strict_cap=M,vertices=M-1,
                edges_inside=sum(1 for y in outgoing.values() if 0<y<M),
                cycles=cycles)


def run():
    rows=[cycles_below(*x) for x in [(3,233,6418),(3,233,1792),
           (3,235,3572),(3,-1,10),(3,-1,136),(5,1,208),(5,1,108)]]
    first=rows[0]['cycles']
    need([(c['minimum'],c['maximum'],c['p'],c['k']) for c in first]
         ==[(233,466,2,1),(5,1792,107,48)],'all-period native hard instance')
    need(not any(c['p']<2*c['k'] for c in first),
         'no capped output has nonterminal unit signature')
    for row in rows:
        print(json.dumps({**row,'cycles':[{k:v for k,v in c.items()
                                         if k!='word'} for c in row['cycles']]}),flush=True)
    return rows
