"""One-original two-reset atlas and full-depth transfer finite first tests."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys


def need(test, message):
    if not test:
        raise RuntimeError(message)


def T(x, q=3, c=1):
    return (q*x+c)//2 if x % 2 else x//2


def v2(x):
    need(x != 0, 'valuation of zero')
    return (x & -x).bit_length()-1


def step(state, i, j):
    a,b=state
    aa=a*F(3**j,3**i)
    return aa,(3**j*b+j-aa*i)/2


def word_map(w):
    p,c=1,0
    for t,bit in enumerate(w):
        if bit=='1':
            p*=3
            c=3*c+2**t
    return p,c,2**len(w)


def states_on(state,wx,wy):
    need(len(wx)==len(wy),'length')
    states=[state]
    for i,j in zip(wx,wy):
        state=step(state,int(i),int(j))
        states.append(state)
    return states


U,V='11101010000','11000000101'
C,D='0010','0101'
E=(F(5),F(0))
O=(F(5,3),F(2,3))
forward=states_on(E,U,V)
back=states_on(O,C,D)
need(forward[-1]==O and back[-1]==E,'reset paths')
need(step(E,0,0)==E and step(O,1,1)==O,'reset loops')
atlas=set(forward+back)
for src,wx,wy,dst in [(E,U,V,O),(O,C,D,E)]:
    px,cx,den=word_map(wx)
    py,cy,_=word_map(wy)
    need(py*src[0]==dst[0]*px,'slope identity')
    need(py*src[1]+cy-dst[0]*cx==den*dst[1],'intercept identity')


def realize(schedule):
    wx=''.join('1'*s+C+'0'*r+U for s,r in schedule)
    wy=''.join('1'*s+D+'0'*r+V for s,r in schedule)
    px,cx,mod=word_map(wx)
    py,cy,_=word_map(wy)
    h=(px-cx)*pow(3*px,-1,mod)%mod
    need((py*(5*h-1)+cy)%mod==0,'both whole binary guards')
    h += ((2-h)*pow(mod,-1,3)%3)*mod
    need(h%3==2,'prescribed three-divisible original sources')
    if 3*h-1<=0:
        h+=3*mod
    x,y=3*h-1,5*h-1
    need(x>0 and y>0 and v2(x+1)==v2(y+1),'positive original depth')
    need(F(x+1,y+1)**9==F(3,5)**9,'entire original J9 ratio')
    original_source=2*h-1
    need(T(original_source)==x,'fixed source clock offset one')
    need(original_source%3==0 and y%3==0,'three-divisible originals')
    need(F(original_source+1,y+1)**9 / 2**8 == F(2,5**9),'cheapest known original price')
    initial_price=(y+1)**9 // 2**(8*v2(y+1))
    floor_pass=True
    first_floor_failure=None
    xx,yy,a=x,y,O[0]
    visited=set()
    ox=oy=0
    for clock,(i,j) in enumerate(zip(wx,wy)):
        current_price=(yy+1)**9 // 2**(8*v2(yy+1))
        if current_price<initial_price and first_floor_failure is None:
            floor_pass=False
            first_floor_failure=clock
        b=yy-a*xx
        need((a,b) in atlas,'same finite atlas')
        visited.add((a,b))
        need(xx%2==int(i) and yy%2==int(j),'literal guards')
        a,bnew=step((a,b),int(i),int(j))
        ox+=int(i);oy+=int(j)
        xx,yy=T(xx),T(yy)
        need(yy==a*xx+bnew,'both coordinates')
        need(a==O[0]*F(3)**(oy-ox),'original count defect')
    need((a,yy-a*xx)==O,'same final reset')
    final_price=(yy+1)**9 // 2**(8*v2(yy+1))
    if final_price<initial_price and first_floor_failure is None:
        floor_pass=False
        first_floor_failure=len(wx)
    return dict(h=h,m=x,n=y,original_source=original_source,head_length=len(wx),head_states=len(visited),
                forward_floor=floor_pass,first_floor_failure=first_floor_failure)


def full_depth(n):
    xx=n
    best=0
    for t in range(15*(n+1).bit_length()+1):
        best=max(best,3*v2(xx+1)-2*t)
        xx=T(xx)
    return best


def compare(x,y,head_length,horizon=100000):
    a=O[0]
    states=set()
    trace=[]
    seen={}
    xx,yy=x,y
    for t in range(horizon):
        b=yy-a*xx
        states.add((a,b))
        trace.append((xx,yy))
        key=(xx,yy,a)
        if key in seen:
            start=seen[key]
            break
        seen[key]=t
        i,j=xx%2,yy%2
        a,_=step((a,b),i,j)
        xx,yy=T(xx),T(yy)
    else:
        return dict(completed=False,horizon=horizon)
    exps=[]
    for a,b in states:
        z=a/O[0];e=0
        while z>1:
            z/=3;e+=1
        while z<1:
            z*=3;e-=1
        need(z==1,'slope exponent')
        exps.append(e)
    span=max(exps)-min(exps)
    N=len(states)
    K=(span+1)*(N+1)+span
    alpha=v2(O[0].numerator)-v2(O[0].denominator)
    margin=5*K+3*abs(alpha)
    need(all(a in (1,2) and b in (1,2) for a,b in trace[start:]),'exact native tail')
    Dx=3 if trace[-1][0]==1 else 1
    Dy=3 if trace[-1][1]==1 else 1
    maxdiff=abs(Dx-Dy)
    prefix_atlas_violations=[]
    for clock in range(len(trace)-2,-1,-1):
        xx,yy=trace[clock]
        Dx=max(3*v2(xx+1),Dx-2)
        Dy=max(3*v2(yy+1),Dy-2)
        maxdiff=max(maxdiff,abs(Dx-Dy))
        need(abs(Dx-Dy)<=margin,'complete D transfer')
        if clock<head_length and Dx>max(9,Dy):
            prefix_atlas_violations.append(dict(clock=clock,D_source=Dx,D_input=Dy))
    need(Dx==full_depth(x) and Dy==full_depth(y),'independent universal cutoff')
    return dict(completed=True,cycle_start=start,pair_states=N,odd_defect_span=span,K=K,
                depth_difference=maxdiff,bound=margin,Dm=Dx,Dn=Dy,
                prefix_depth_bound_failures_after_exit=sorted(prefix_atlas_violations,key=lambda r:r['clock'])[:3])


rows=[]
schedules=[[(s,r)] for s,r in [(1,0),(2,1),(3,2),(8,12),(30,50),(100,200)]]
schedules += [[(20,0)]*j for j in (2,4,8)]
schedules += [[(20,0)]*3+[(s,r)]+[(20,0)]*3 for s,r in ((10,30),(50,100),(200,400))]
schedules += [[(s,r) for s,r in zip((10,20,40,80),(1,2,4,8))]]
schedules += [[(20,0)]*100+[(200,400)]+[(20,0)]*3]
for sched in schedules:
    z=realize(sched)
    cmp=compare(z['m'],z['n'],z['head_length'])
    need(cmp['completed'],'fixture reaches full tail')
    rows.append(dict(schedule=sched,h=str(z['h']),m=str(z['m']),n=str(z['n']),
                     bits=z['n'].bit_length(),original_source=str(z['original_source']),original_source_price_ratio=str(F(2,5**9)),
                     forward_floor=z['forward_floor'],first_floor_failure=z['first_floor_failure'],
                     head_length=z['head_length'],head_states=z['head_states'],
                     initial_depth=v2(z['n']+1),paid_ratio=str(F(3,5)**9),
                     original_source_D=max(3*v2(z['original_source']+1),cmp['Dm']-2),
                     source_clock_offset=1,complete=cmp))
controls=[]
for q,c,starts in [(3,-1,[1,5,17]),(5,1,[1,13,17])]:
    for n in starts:
        orb=[];xx=n
        while xx not in orb:
            orb.append(xx);xx=T(xx,q,c)
        need(xx==n,'native control cycle')
        controls.append(dict(q=q,c=c,original=n,cycle=orb))
bank=json.loads((Path(__file__).resolve().parents[3] / 'run_clearing/evidence/assets/original_bank.json').read_text())
original_z=int(bank['input_z'])
ge=1990154519345679494715849384
acquisition=dict(retained_input_shifted_mod5=original_z%5,prescribed_GE_shifted_mod5=ge%5,
                 Mersenne_powers2_mod5=[pow(2,k,5) for k in range(1,9)],
                 source_mod3='the unchanged source 2h-1 and input 5h-1 are 0 mod 3 when h=2 mod 3')
need(original_z%5!=0 and ge%5!=0,'entrance exclusions')
json.dump(dict(atlas_states=[[str(a),str(b)] for a,b in sorted(atlas)],outward=[U,V],returning=[C,D],
               rows=rows,controls=controls,acquisition=acquisition),open(sys.argv[1],'w'),indent=1)
print('atlas states',len(atlas),'fixed positive pairs',len(rows))
for r in rows:
    print('schedule length',len(r['schedule']),'bits',r['bits'],'head',r['head_length'],'head states',r['head_states'],
          'floor',r['forward_floor'],'D',r['complete']['Dn'],r['complete']['Dm'],'full-tail depth difference',r['complete']['depth_difference'])
print('acquisition',acquisition)
