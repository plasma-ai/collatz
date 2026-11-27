"""Direct full-source congruence versus old image membership, same real metric."""
from fractions import Fraction as F
from math import gcd,lcm,log2
from pathlib import Path
import json,sys
from flint import fmpq_mat,fmpz_mat

ROOT=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
UTIL=ROOT/'wiki/theory/g1_tower/L3356_short_contact_primitive_witness/evidence/util'
sys.path.insert(0,str(UTIL))
import kernel as k
from words import critical_entropic
sys.set_int_max_str_digits(0)
OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUT=OUTPUT/'comparisons.jsonl'

def check(ok,msg):
    if not ok: raise RuntimeError(msg)

def trial(label,word,n,N,support,a,eta,Y,actual=False,keep=False):
    f,J,_=k.c.source_data(word,N+1,eta)
    z=k.snapshot(f,J,n,N,support,a,Y)
    check(z['image_rank']==2,'full rational image')
    e=z['M'];mod=2**e
    # Independent finite parity-cylinder calculation, in the original x chart.
    carry=0;odds=0
    for t,bit in enumerate(word[:e]):
        if bit:
            carry=a*carry+eta*2**t;odds+=1
    rho_x=-carry*pow(a**odds,-1,mod)%mod
    rho=((a-2)*rho_x+eta)%mod
    check(rho==k.c.Q.bank_residue(word,e,a,eta),'independent bank congruence')
    check((z['a2']*rho+z['b2'])%mod==0 and z['c2']%mod==0,
          'old complete image lies in direct congruence lattice')
    if actual: check((Y-rho)%mod==0,'one actual integer bank')
    form=k.mat_list(z['Q'])
    red,_=k.c.Q.gauss([[a,(-a*rho)%mod],[0,mod]],form)
    w=red[0] if red[0][1]%a else red[1]
    check(w[0]%a==0 and w[1]%a!=0,'actual integer root guard')
    check((w[0]*rho+w[1])%mod==0,'new independently paid precision')
    mu2=k.c.Q.quadratic(w,w,form)
    check(mu2<=z['mu2'],'larger lattice cannot raise the minimum')
    lift=fmpq_mat([w])*z['Q']*z['R'].transpose()*fmpq_mat(z['K'])
    check(lift*fmpq_mat(z['T'])==fmpq_mat([w]),'rational contact lift')
    weights=[2**(n-m)*a**m for m in support]
    D=sum(abs(k.c.Q.fq(lift[0,j]))*weights[j] for j in range(len(support)))
    denominator=lcm(*(k.c.Q.fq(v).denominator for v in lift.entries()))
    pint=[int(k.c.Q.fq(v)*denominator) for v in lift.entries()]
    raw=list(map(int,(fmpz_mat([pint])*z['T']).entries()))
    check(raw==[denominator*w[0],denominator*w[1]],'clearing the entire rational lift')
    g=gcd(*raw);wg=gcd(*w)
    check(wg >> k.v2(wg) == 1,'chosen direct-family minimum has no odd endpoint content')
    check(g==denominator*wg,'full endpoint content cancels clearing exactly')
    check(F(sum(abs(pint[j])*weights[j] for j in range(len(support))),g)==D/wg,
          'complete source coefficient cost after full primitive division')
    value=Y*w[0]+w[1]
    check(value!=0 and abs(value)<=D*z['price'],'actual root test and original source price')
    primitive=[v//g for v in raw]
    effective=e-k.v2(wg)
    check((primitive[0]*rho+primitive[1])%2**effective==0,
          'primitive precision after full dyadic division')
    cert=D*z['price']<mod
    if actual:
        check(value%mod==0 and not cert,'actual bank ceiling still holds')
    old_index=k.v2(z['a2']*z['c2'])
    out=dict(label=label,n=n,N=N,a=a,eta=eta,e=e,old_index_bits=old_index,
             new_index_bits=e,lost_old_membership_bits=old_index-e,
             old_norm_bits=k.c.bitlog(z['mu2'])/2,new_norm_bits=k.c.bitlog(mu2)/2,
             old_margin=e-k.c.bitlog(z['l1'])-k.c.bitlog(z['price']),
             new_margin=e-k.c.bitlog(D)-k.c.bitlog(z['price']),certificate=cert,
             denominator_v2=k.v2(denominator),gcd_v2=k.v2(g),effective_precision=effective,
             outside_old_image=not(w[0]%z['a2']==0 and
                 (w[1]-(w[0]//z['a2'])*z['b2'])%z['c2']==0))
    if keep:
        P=[0]*(n+1)
        for j,m in enumerate(support): P[n-m]=pint[j]
        # Source contact replay directly from integer coefficients, independent
        # of the kernel's stored multiplication certificate.
        product=[sum(P[l]*f[t-l] for l in range(min(n,t)+1)) for t in range(N)]
        check(not any(product[n+1:]),'direct integer contact replay')
        raw_direct=[sum(P[l]*2**l*a**(n-l) for l in range(n+1)),
                    sum(product[t]*2**t*a**(n-t) for t in range(n+1))]
        check(raw_direct==raw,'direct integer image replay')
        witness=dict(a=a,eta=eta,n=n,N=N,e=e,Y=str(Y),
                     parity_prefix=''.join(map(str,word[:max(e+1,2*N+100)])),
                     source=list(map(str,f)),P=list(map(str,P)),
                     image=list(map(str,raw)),complete_gcd=str(g),
                     primitive=list(map(str,primitive)),rho=str(rho),
                     normalized_source_norm=str(D/wg),source_price=str(z['price']),
                     effective_precision=effective)
        (OUTPUT/'candidate_n181.json').write_text(
            json.dumps(witness,indent=2)+'\n')
    with OUT.open('a') as file:file.write(json.dumps(out)+'\n')
    print(json.dumps(out),flush=True)

def run_comparisons():
    OUTPUT.mkdir(exist_ok=True)
    OUT.write_text('')
    word,_=critical_entropic(6000,3)
    data=json.loads((ROOT/'wiki/theory/g1_tower/L3356_short_contact_primitive_witness/evidence/assets/short_contact_n181.json').read_text())
    trial('retained_n181',word,181,289,data['support_odd_ordinals'],3,1,2**89,keep=True)
    word,_=critical_entropic(6000,11)
    trial('formal11',word,100,200,list(range(101)),3,1,2**89)
    for seed,a,eta,n in ((27,3,1,24),(97,3,1,24),(7,5,1,16),(17,3,-1,4)):
        word=k.c.Q.word_integer(seed,4000,a,eta)
        trial('actual'+str(seed),word,n,2*n,list(range(n+1)),a,eta,(a-2)*seed+eta,True)
