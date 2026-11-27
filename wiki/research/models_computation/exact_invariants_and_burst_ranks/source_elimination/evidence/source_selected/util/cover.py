"""First priced-cylinder construction on the unchanged original exponent family."""
import argparse,json,time
from pathlib import Path
N0=181549864782; P=188286357654
R_A=2**36; R_B=17*2**30-4*3**23; R_D=3**23
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent/'output'

def need(b,s):
    if not b:raise RuntimeError(s)

def run(emax,omax,stop):
    # state: u=2^ell, b,d=3^o; H=(u*(4*2^N-4)-b)/d.
    stack=[(1,0,1,0,0,0,1,'')]
    paid={}; states=0; depth={}; start=time.monotonic(); cap=False
    powcache={}
    def xp(mod,j):
        key=mod,j
        if key not in powcache:powcache[key]=pow(2,N0+P*j,mod)
        return powcache[key]
    while stack:
        if states>=stop:cap=True;break
        u,b,d,e,o,j,mod,w=stack.pop(); states+=1
        depth[o]=depth.get(o,0)+1
        need((4*u*xp(d,j)-4*u-b)%d==0,'endpoint integrality')
        L=d*R_A-4*u*R_D
        K=d*R_B+(4*u+b)*R_D
        # All j in cylinder satisfy N>=N0; this bound proves positivity
        # and determines the sign without constructing 2^N.
        need(N0>(4*u+b).bit_length()+2,'positive entire source cylinder')
        need(N0>abs(K).bit_length()+2,'uniform price sign')
        if L>0 or (L==0 and K>0):
            # Incoming H may need O normalization; positivity makes it finite.
            # Only final O gives an even head; last E cannot be a first pay,
            # since it strictly increases a positive shifted head.
            need(w.endswith('O'),'first paid endpoint even')
            key=(j,mod)
            if key not in paid:paid[key]={'j':j,'modulus':mod,'inverse_word':w,'e':e,'o':o,'u':u,'b':b,'d':d,'L':L,'K':K}
            continue
        if e<emax:stack.append((2*u,2*b+d,d,e+1,o,j,mod,w+'E'))
        if o>=omax:continue
        dd=3*d
        if o<24:
            if (4*u*xp(dd,j)-4*u-b)%dd==0:
                stack.append((2*u,2*b,dd,e,o+1,j,mod,w+'O'))
        else:
            hits=[j+k*mod for k in range(3) if (4*u*xp(dd,j+k*mod)-4*u-b)%dd==0]
            need(len(hits)==1,'one ternary digit lift')
            stack.append((2*u,2*b,dd,e,o+1,hits[0],3*mod,w+'O'))
    # Remove cylinders covered by a shallower paying cylinder.
    cover=[]; chosen=set()
    for row in sorted(paid.values(),key=lambda q:(q['modulus'],q['j'])):
        ancestor=1; covered=False
        while ancestor<=row['modulus']:
            if (row['j']%ancestor,ancestor) in chosen:covered=True;break
            ancestor*=3
        if not covered:
            cover.append(row);chosen.add((row['j'],row['modulus']))
    from fractions import Fraction
    mass=sum((Fraction(1,r['modulus']) for r in cover),Fraction())
    out={'emax':emax,'omax':omax,'states':states,'capped':cap,'remaining_states':len(stack),'seconds':time.monotonic()-start,'raw_payments':len(paid),'cover_count':len(cover),'mass':str(mass),'cover':cover,'depth_counts':depth,'max_powcache':len(powcache)}
    (ROOT/f'cover_e{emax}_o{omax}.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('cover','depth_counts')}),flush=True)
    print('first',json.dumps(cover[:8]),flush=True)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--even',type=int,default=12);a.add_argument('--odd',type=int,default=40);a.add_argument('--states',type=int,default=500000);z=a.parse_args();run(z.even,z.odd,z.states)
