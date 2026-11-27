"""Literal native cycles under both signs and multiplier five."""
TRANS = {0: {1: 1, 2: 3}, 1: {1: 2, 2: 3}, 2: {2: 3}, 3: {2: 0}}

def advance(mask, e):
    return sum(1 << q for q in {TRANS[s][e] for s in range(4)
               if mask >> s & 1 and e in TRANS[s]})

def check_native_controls():
    controls=[]
    for mult,force,start in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),
                             (3,1,1),(3,1,-1),(3,1,-5),(3,1,-17)]:
        x=start;states=[];w=[];rho=a=0
        while x not in states:
            if len(states)>100:raise ValueError('control did not close')
            states.append(x);y=mult*x+force
            e=(abs(y) & -abs(y)).bit_length()-1
            w.append(e);x=y//(1 << e)
            rho=mult*rho+force*(1 << a);a+=e
        if x!=start:raise ValueError('control had a preperiod')
        mod=1 << (a+1)
        residue=((1 << a)-rho)*pow(mult**len(w),-1,mod)%mod
        if start%mod!=residue:raise ValueError('native control cylinder failed')
        cyclic=False
        for q in range(4):
            mask=1 << q
            # The grammar phase may have a larger period than the native point.
            for copies in range(4):
                for e in w:mask=advance(mask,e)
                cyclic |= bool(mask >> q & 1)
        if cyclic != (mult==3 and force==1 and start==1):
            raise ValueError('unexpected grammar control admission')
        controls.append(dict(multiplier=mult,forcing=force,start=start,states=states,
                             word=w,cyclic_paired=cyclic,residue=residue,modulus=mod))
    return controls
