"""Exact evidence for finite-affine H2 transport and source excursions.

All infinite H2 examples below are formal tapes. Each retained ordinary
integer witness realizes only its specified finite prefix. Proofs, not
these finite tests, carry the infinite conditional conclusions.
"""

from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

HERE = Path(__file__).resolve().parents[1] / "output"
W='101000000011'
V='000111010000'
U='111110100000000011'
Z='000111111100010000'
BRIDGES={2:('11011101100','01111010101'),
         3:('11101101100','11101010101')}


def need(ok,message):
    if not ok:
        raise RuntimeError(message)


def word_data(word,multiplier=3):
    c=o=0
    for i,bit in enumerate(word):
        if bit=='1':
            c=multiplier*c+2**i
            o+=1
    return len(word),o,c,c+2**len(word)-multiplier**o


def next_affine(a,b,xbit,ybit):
    aa=a*Q(3)**(ybit-xbit)
    bb=(3**ybit*b+ybit-aa*xbit)/2
    return aa,bb


def states_for_edge(a,b,xword,yword):
    need(len(xword)==len(yword),'equal edge clocks')
    out=[(a,b)]
    for xbit,ybit in zip(xword,yword):
        a,b=next_affine(a,b,int(xbit),int(ybit))
        out.append((a,b))
    return out


def transport_bound(states):
    slopes=[a for a,b in states]
    need(min(slopes)>0,'all slopes positive')
    ratio=max(slopes)/min(slopes)
    k=0
    while 3**k<ratio:
        k+=1
    deltas=[abs(b+1-a) for a,b in states if b+1-a]
    r=0
    if deltas:
        while Q(3,2)**r*min(deltas)<=max(deltas):
            r+=1
    return dict(K=k,R=r,B=k+(k+1)*r)


def depths(bits):
    d=[0]*(len(bits)+1)
    for j in range(len(bits)-1,-1,-1):
        d[j]=1+d[j+1] if bits[j]=='1' else 0
    return d


def envelopes(ds):
    out=[0]*len(ds)
    for j in range(len(ds)-1,-1,-1):
        out[j]=max(3*ds[j],out[j+1]-2 if j+1<len(ds) else 0)
    return out


def check_depth_bound(x,y,bound):
    dx,dy=depths(x),depths(y)
    b=bound['B']
    for t in range(max(0,len(x)-b)):
        need(dy[t]<=dx[t+b]+2*b,'finite affine depth transport')


def lift(word,source_mod3=None):
    length,odd,c,_=word_data(word)
    modulus=2**length
    residue=(-c*pow(3**odd,-1,modulus)) % modulus
    if source_mod3 is not None:
        residue+=modulus*((source_mod3-residue)*pow(modulus,-1,3)%3)
    if residue<=1:
        residue+=modulus*(3 if source_mod3 is not None else 1)
    return residue


def literal_pair(source,image,xword,yword):
    x,y=source,image
    need(isinstance(source,int) and isinstance(image,int) and 0<image<source,
         'ordinary positive original-source descent')
    for xb,yb in zip(xword,yword):
        need(x%2==int(xb) and y%2==int(yb),'both literal actual parity histories')
        x=(3*x+1)//2 if x%2 else x//2
        y=(3*y+1)//2 if y%2 else y//2
        need(x>=source,'the input has no finite forward descent in the fixture')
    return x,y


def zero_displacement(x,y):
    ax=[i for i,b in enumerate(x) if b=='0']
    ay=[i for i,b in enumerate(y) if b=='0']
    need(len(ax)==len(ay),'equal complete zero counts')
    return max((abs(a-b) for a,b in zip(ax,ay)),default=0)


def prefix_multiplier_min(word):
    value=low=Q(1)
    for bit in word:
        value*=Q(3 if bit=='1' else 1,2)
        low=min(low,value)
    return low,value


def profile_fixtures():
    examples=[]
    cases=0
    for rs in product((12,13,20),repeat=3):
        for kind,word,out,guard in (('half',W,V,1),('pole',U,Z,5)):
            x=''.join('1'*r+word for r in rs)
            y=''.join('1'*r+out for r in rs)
            for source_mod3 in (0,1,2):
                n=lift(x+'1'*guard,source_mod3)
                m=Q(n-1,2) if kind=='half' else Q(17*n-15,32)
                need(m.denominator==1,'paid direct-pole source division')
                xx,yy=literal_pair(n,int(m),x,y)
                need(2*yy==xx-1 if kind=='half' else 32*yy==17*xx-15,
                     'terminal pole phase')
                need(zero_displacement(x,y)<=2 if kind=='half' else
                     zero_displacement(x,y)<=6,'complete-word zero displacement')
                cases+=1
                if rs==(12,13,20) and source_mod3==0:
                    examples.append(dict(kind=kind,runs=rs,source=n,image=int(m),terminal_x=xx,terminal_y=yy))
    for phase,(entry,out_entry) in BRIDGES.items():
        for rs in ((12,12),(12,20),(20,12)):
            x=entry+''.join('1'*r+U for r in rs)
            y=out_entry+''.join('1'*r+Z for r in rs)
            for source_mod3 in (0,1,2):
                n=lift(x+'1'*5,source_mod3)
                m=Q(17*n-(75 if phase==2 else 55),32)
                need(m.denominator==1,'paid original B division')
                xx,yy=literal_pair(n,int(m),x,y)
                need(32*yy==17*xx-15,'B bridge retains pole endpoint')
                cases+=1
                if rs==(12,20) and source_mod3==0:
                    examples.append(dict(kind=f'B{phase}_entry',runs=rs,source=n,image=int(m),terminal_x=xx,terminal_y=yy))
    return cases,examples


def formal_ramps(word,out,ceiling):
    rs=[]
    resets=[]
    for width in (8,16,32,64,128):
        resets.append(len(rs))
        rs.extend(range(12,12+width))
    x=y=''
    starts=[]
    for r in rs:
        starts.append(len(x))
        x+='1'*r+word
        y+='1'*r+out
    ex,ey=envelopes(depths(x)),envelopes(depths(y))
    for j in resets:
        need(ex[starts[j]]<=ceiling,'formal shallow envelope at ramp reset')
    need(max(depths(x))>100,'formal runs are beyond every small fixed depth test')
    need(zero_displacement(x,y)<=len(word),'formal blockwise zero matching')
    return x,y,dict(symbols=len(x),input_max_depth=max(depths(x)),
                    reset_envelopes=[ex[starts[j]] for j in resets],
                    output_reset_envelopes=[ey[starts[j]] for j in resets])


def strict_extension():
    # Positive finite affine states, but zero-ordinal displacement need not
    # be bounded even after one fixed ordinal offset.
    w,v='010000','000111'
    a0,b0=Q(1,3),Q(-2,3)
    a1,b1=Q(3),Q(2)
    first=states_for_edge(a0,b0,w,v)
    second=states_for_edge(a1,b1,v,w)
    need(first[-1]==(a1,b1) and second[-1]==(a0,b0),'two-pole alternating cycle')
    states=set(first+second)
    fwd=transport_bound(states)
    rev=transport_bound({(1/a,-b/a) for a,b in states})
    x=y=''
    resets=[]
    marker_counts=[]
    j=0
    for width in (8,16,32,64,128):
        resets.append(len(x))
        for r in range(8,8+width):
            marker_counts.append((x.count('0')-y.count('0'),r))
            x+='1'*r+(w if j%2==0 else v)
            y+='1'*r+(v if j%2==0 else w)
            j+=1
    check_depth_bound(x,y,fwd)
    check_depth_bound(y,x,rev)
    ex,ey=envelopes(depths(x)),envelopes(depths(y))
    need(all(ex[t]<=39 and ey[t]<=39 for t in resets),'both formal reset envelopes')
    need(any(c==0 and r>=100 for c,r in marker_counts) and
         any(c==2 and r>=100 for c,r in marker_counts),
         'two distinct zero-count offsets persist on arbitrarily long common runs')
    return dict(states=len(states),forward_bound=fwd,reverse_bound=rev,
                symbols=len(x),reset_envelopes_x=[ex[t] for t in resets],
                reset_envelopes_y=[ey[t] for t in resets])


def main():
    identities=[]
    for label,xword,yword,a,b in (('half',W,V,Q(1,2),Q(-1,2)),
                                ('17/32',U,Z,Q(17,32),Q(-15,32))):
        states=states_for_edge(a,b,xword,yword)
        need(states[-1]==(a,b),'closed exact affine excursion')
        need(next_affine(a,b,1,1)==(a,b),'common odd pole loop')
        low,end=prefix_multiplier_min('1'*12+xword)
        need(low>=1 and end>1,'expanding input with no uncharged prefix loss')
        controls={}
        for mult,add in ((3,1),(3,-1),(5,1)):
            length,odd,cx,_=word_data(xword,mult)
            _,oy,cy,_=word_data(yword,mult)
            need(odd==oy,'same complete odd counts')
            residual=a*add*cx+(2**length-mult**odd)*b-add*cy
            controls[f'{mult}x{add:+d}']=str(residual)
            need((residual==0)==(mult==3 and add==1),'source identity separates both cousin controls')
        fwd=transport_bound(set(states))
        rev=transport_bound({(1/a,-b/a) for a,b in states})
        x,y,ramp=formal_ramps(xword,yword,48 if label=='half' else 60)
        check_depth_bound(x,y,fwd)
        check_depth_bound(y,x,rev)
        identities.append(dict(label=label,input=word_data(xword),output=word_data(yword),
                               forward_bound=fwd,reverse_bound=rev,controls=controls,
                               zero_displacement=zero_displacement(xword,yword),ramp=ramp))
    for phase,(xword,yword) in BRIDGES.items():
        a,b=Q(17,32),Q(-75 if phase==2 else -55,32)
        states=states_for_edge(a,b,xword,yword)
        need(states[-1]==(Q(17,32),Q(-15,32)),'exact B-to-pole bridge')
        need(prefix_multiplier_min(xword)[0]>=1,'B entry itself pays its prefix')
    need(4599-2**13+3**5==-3350,'same-clock quarter-pole obstruction')
    cases,examples=profile_fixtures()
    result=dict(scope=__doc__,identities=identities,ordinary_finite_fixtures=cases,
                examples=examples,strict_extension=strict_extension(),
                quarter_pole_forced_carry=-3350)
    (HERE/'finite_affine_transport.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ('ordinary_finite_fixtures','strict_extension','quarter_pole_forced_carry')}),flush=True)


if __name__=='__main__':
    main()
