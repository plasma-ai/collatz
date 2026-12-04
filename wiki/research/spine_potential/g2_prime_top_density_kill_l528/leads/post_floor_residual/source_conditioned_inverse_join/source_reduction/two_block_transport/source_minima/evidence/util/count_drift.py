"""First test of a clock lower envelope for the actual early shadow.

Unlike an exact-ratio construction, P may differ from O. A uniform bounded
loss, or loss with slope below 2-log_3(8), would bound donor completion.
One future input block fixes the two further bits needed by (n-15)/4.
All endpoints and odd counts below are from one fixed positive source.
"""
from fractions import Fraction
from itertools import product
from arithmetic import T, source, require


def screen(H=18):
    worst=[None]*(H+1); best=[None]*(H+1); ratio_fail=None
    min_source_fail=None; words=0
    for bits in product("01",repeat=H-2):
        W="000"+"".join(bits) # H+1 input blocks
        n=source(W); m=(n-15)//4
        require(4*m==n-15 and 0<m<n,"literal positive early shadow")
        x=n; y=m; P=0
        for j,c in enumerate(W[:H],1):
            for b in ("110" if c=="0" else "101"):
                require(x%2==int(b),"literal original word")
                x=T(x); P+=y%2; y=T(y)
            loss=2*j-P
            row=dict(h=j,loss=loss,n=n,m=m,word=W,x=x,y=y,O=2*j,P=P)
            if worst[j] is None or loss>worst[j]['loss']: worst[j]=row
            if best[j] is None or P<best[j]['P']: best[j]=row
            if y*2**(3*j)>(n+5)*3**P:
                if min_source_fail is None or n<min_source_fail['n']:
                    min_source_fail=row
            if ratio_fail is None and 4*y*3**(2*j)>x*3**P:
                ratio_fail=row
        words+=1
    return dict(H=H,words=words,worst=worst[1:],minimum_P=best[1:],
                first_exact_quarter_failure=ratio_fail,
                first_weaker_physical_budget_failure=min_source_fail,
                scope="finite prefixes; no lower-envelope extrapolation")


def close_gap_classes():
    vals=[]
    for w in product(("110","101","011"),repeat=3):
        mod=mult=1;carry=0
        for bit in ''.join(w):
            if bit=='1': carry=3*carry+mod; mult*=3
            mod*=2
        r=-carry*pow(mult,-1,mod)%mod
        if 502<=r<=507: vals.append(dict(source_residue=r,word=''.join(w)))
    require(sorted(v['source_residue'] for v in vals)==[502,505,507],
            "exhaustive close-gap classes")
    return vals


def order_failures():
    inp=319483;out=73;x=inp;y=out
    iw=''
    for _ in range(21):
        iw+=str(x%2);x=T(x);y=T(y)
    require(iw==''.join('110' if b=='0' else '101' for b in '0000101'),
            'actual seven-block input')
    require(x>y==175 and inp>out and x%8==3,'both coordinates ordered')
    cheapest=min(out+((-D-y)%8)*8**7 for D in (5,7,10))
    require(cheapest==4194377>inp,'ordered pair loses physical source order')
    reps=[(source('000'+''.join(w)),'000'+''.join(w)) for w in product('01',repeat=2)]
    require(min(reps)==(23547,'00011'),'minimum input can have adjacent B blocks')
    return dict(source_pair=[inp,out],endpoints=[x,y],depth=7,
                cheapest_output_lift=cheapest,input_lift=inp,
                depth_five_minimum=min(reps))
