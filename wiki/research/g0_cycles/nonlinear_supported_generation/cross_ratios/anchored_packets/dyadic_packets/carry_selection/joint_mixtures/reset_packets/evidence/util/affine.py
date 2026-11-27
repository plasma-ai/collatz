"""Exact source-prefix maps and complete bounded positive native cycles."""
from fractions import Fraction as F

def pref(w):
    ab=[(F(1),F(0))]
    for a in w:
        b,c=ab[-1];ab.append((3*b/2**a,(3*c+1)/2**a))
    return ab

def bounded_cycles(k,M,q=3):
    if k <= 0 or q < 3 or q % 2 == 0:
        raise ValueError('positive odd native parameters required')
    # Every cycle wholly below M is a cycle of this finite partial function.
    done=set();cycles=[]
    for start in range(1,M,2):
        if start in done:continue
        path=[];pos={};x=start
        while 0<x<M and x not in done and x not in pos:
            pos[x]=len(path);path.append(x);y=q*x+k
            if y<=0:break
            a=(y&-y).bit_length()-1;x=y>>a
        if x in pos:
            cyc=path[pos[x]:];imin=cyc.index(min(cyc));cyc=cyc[imin:]+cyc[:imin]
            w=tuple(((q*x+k)&-(q*x+k)).bit_length()-1 for x in cyc)
            cycles.append(dict(states=cyc,w=w,min=min(cyc),max=max(cyc),l=len(cyc),A=sum(w)))
        done.update(path)
    return sorted(cycles,key=lambda z:(z['max'],z['min']))
