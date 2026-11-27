"""Exact later-cut search of every negative power shift, block accelerated.

For each possible odd count o>a there is at most one candidate native word.
All such counts are tested unless a positive certificate is found. The
accelerator groups literal Collatz steps; it does not approximate them.
"""
import argparse,json,time
from array import array
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)
import gmpy2 as gm
from lift_core import N,need

ap=argparse.ArgumentParser()
ap.add_argument('--cut',type=int,required=True)
ap.add_argument('--block',type=int,default=18)
ap.add_argument('--calibration',action='store_true')
ap.add_argument('--audit-only',action='store_true')
args=ap.parse_args()
r=args.cut
NN=527+243*(1<<3940)*(7429+(1<<2048)) if args.calibration else N
need(NN>4*r+20,'coefficient scale')
started=time.monotonic()

odds=array('B',[0]);adds=array('Q',[0]);p3small=[3**j for j in range(args.block+1)]
for k in range(1,args.block+1):
    size=1<<k;mask=(size>>1)-1
    newo=array('B',[0])*size;newb=array('Q',[0])*size
    for x in range(size):
        odd=x&1
        t=(3*x+1)//2 if odd else x//2
        idx=t&mask;o=odds[idx]
        newo[x]=o+odd
        newb[x]=2*adds[idx]+(p3small[o] if odd else 0)
    odds,adds=newo,newb
mask=(1<<args.block)-1

if args.audit_only:
    need(args.block%2==0,'two equal independently literal half blocks')
    h=args.block//2;hm=(1<<h)-1
    small=[]
    for xx in range(1<<h):
        yy=xx;oo=0
        for _ in range(h):
            if yy&1:
                yy=(3*yy+1)//2;oo+=1
            else:
                yy//=2
        small.append((oo,(yy<<h)-3**oo*xx))
    for xx in range(1<<args.block):
        o1,B1=small[xx&hm]
        middle=(3**o1*xx+B1)>>h
        o2,B2=small[middle&hm]
        yy=(3**o2*middle+B2)>>h
        need(odds[xx]==o1+o2 and adds[xx]==(yy<<args.block)-3**(o1+o2)*xx,
             'every accelerator row agrees with independent literal half blocks')
    out={'block':args.block,'full_table_rows':1<<args.block,
         'independent_literal_half_rows':1<<h,'seconds':time.monotonic()-started}
    (OUT/('block_audit_'+str(args.block)+'.json')).write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out),flush=True)
    raise SystemExit

def literal(x, length, want_word=False):
    a=0;C=gm.mpz(0);word=[]
    for j in range(length):
        odd=int(x&1)
        if odd:
            x=(3*x+1)>>1;a+=1;C*=3
        else:
            x>>=1;C+=gm.mpz(1)<<j
        if want_word:
            word.append('O' if odd else 'E')
    return x,a,C,''.join(word)

# First test block actions independently on small and large literal integers.
checks=0
for x in list(range(80))+[(1<<93)+j for j in range(40)]:
    end,o,C,_=literal(gm.mpz(x),args.block)
    idx=x&mask
    need(end==(p3small[odds[idx]]*x+adds[idx])>>args.block and o==odds[idx],
         'literal block accelerator agreement')
    checks+=1

mod=gm.mpz(1)<<(r+1)
initial=gm.powmod(3,gm.mpz(NN),mod)
end,a,C,W=literal(initial-1,r,True)
res=gm.powmod(3,gm.mpz(NN-1),mod)
# Candidate o=a+d has input 3^(N-d), d>=1.
tested=blocks=literal_steps=0
hit=None
for o in range(a+1,r+1):
    d=o-a;x=res-1;b=0;j=0
    while j+args.block<=r:
        idx=int(x&mask)
        b+=odds[idx]
        x=(p3small[odds[idx]]*x+adds[idx])>>args.block
        j+=args.block;blocks+=1
        if b>o or b+r-j<o:
            break
    else:
        while j<r:
            odd=int(x&1)
            b+=odd;x=((3*x+1)>>1) if odd else x>>1
            j+=1;literal_steps+=1
        if b==o and ((x+1)<<r)-gm.mpz(3)**o*res==C:
            dd,oo,CC,V=literal(res-1,r,True)
            need(oo==o and CC==C,'independent complete donor word replay')
            need(gm.powmod(3,gm.mpz(NN-d),mod)==res,'independent original exponent')
            need((512*(1<<d)-729)>0,'strict original leading margin')
            # N dominates the finite constant in the exact original price.
            need(NN> (400*(1<<d)).bit_length()+2,'full original price')
            hit={'shift':-d,'cut':r,'source_odds':a,'donor_odds':o,
                 'source_word':W,'donor_word':V,'constant':str(C),
                 'original_donor':'2^(N-'+str(d)+')-1',
                 'source_clock':'N+'+str(r+9),'donor_clock':'N+'+str(r-d)}
            tested+=1
            break
    tested+=1
    # Exact inverse of3 modulo2^(r+1), using one small division.
    multiplier=(-int(res%3)*pow(int(mod%3),-1,3))%3
    res=(res+multiplier*mod)//3
    if tested%2048==0:
        print(json.dumps({'tested':tested,'of':r-a,'blocks':blocks,
                          'seconds':time.monotonic()-started}),flush=True)

out={'cut':r,'source_odds':a,'calibration':args.calibration,
     'source_evens':r-a,'negative_counts_tested':tested,'all_negative_counts':r-a,
     'complete_negative_fiber':hit is None and tested==r-a,'hit':hit,
     'block_checks':checks,'blocks':blocks,'literal_tail_steps':literal_steps,
     'seconds':time.monotonic()-started,
     'scope':'all negative shifts at this one actual cut if complete; not all affordable donors'}
name='later_fiber_'+('cal_' if args.calibration else '')+str(r)+'.json'
(OUT/name).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v if k!='hit' or v is None else {kk:vv for kk,vv in v.items() if kk not in ['source_word','donor_word','constant']} for k,v in out.items()}),flush=True)
