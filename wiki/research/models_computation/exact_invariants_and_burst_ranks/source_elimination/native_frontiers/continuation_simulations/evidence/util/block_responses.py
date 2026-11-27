"""Exact complete one-block receivers at the actual frontier.

First test: same odd-depth, least-native-wait order simulation.
Repair: permit any odd depth and all waits in one response block.
The latter is closed by a proved ordinary-price exponent bound, not by
assuming that 4800 Hensel digits suffice. Failure to hit the bound raises.
"""
import sys,json,time
from pathlib import Path
from fractions import Fraction as Q
import gmpy2 as g
from simulation_core import need
from first_tests import layer
from lift_core import N,A0,B0,K0,state_mod,affine_sign,price
OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)


def roots(s,digits,cutoff=None):
    modulus=g.mpz(3)**digits
    yy=g.mpz(state_mod(s,digits))
    need(yy%3!=0,'ordinary ternary unit')
    a=g.mpz(0 if yy%3==2 else 1)
    period=g.mpz(2);power=g.mpz(3)
    z=(g.powmod(2,a,modulus)*yy)%modulus
    unit=g.mpz(4)
    for v in range(1,digits+1):
        need((z+1)%power==0,'complete root lift')
        yield int(a),v,int(period)
        if cutoff is not None and a>=cutoff:return
        if v==digits:
            need(cutoff is None,'precision exhausted without root cutoff')
            return
        newpower=3*power
        zz=z%newpower; uu=unit%newpower
        choices=[j for j in range(3) if (zz*uu**j+1)%newpower==0]
        need(len(choices)==1,'one ordinary Hensel digit')
        j=choices[0]
        a+=j*period
        z=z*(unit**j)%modulus
        unit=unit**3%modulus
        period*=3;power=newpower


def sign_power_product(d,e):
    """Sign of 2^d*3^e-1, for arbitrary integer d and modest integer e."""
    if d>2*abs(e)+1:return 1
    if d< -2*abs(e)-1:return -1
    p=Q(2)**int(d)*Q(3)**int(e)
    return (p>1)-(p<1)


def sign_two_power(a,c,d):
    # sign of c*2^a+d with a>=0, without constructing huge 2^a.
    if c==0:return (d>0)-(d<0)
    if d==0 or (c>0)==(d>0):return 1 if c>0 else -1
    if a>abs(d).bit_length()+2:return 1 if c>0 else -1
    z=c*(1<<int(a))+d
    return (z>0)-(z<0)


def compare(x,a,v,y,b,w):
    """Compare E^a O^v(x) with E^b O^w(y) at actual X.

    All raw frontier leading numerators coincide. When leading terms
    differ, N>100000 dominates every constant in the stated w<=4800
    domain; proof recorded on the owning attempts page. Equal slopes use exact constants.
    v=0,a=0 represents an empty response.
    """
    need(x[0]==y[0] and max(v,w)<=4800 and N>100000,'comparison scope')
    lead=sign_power_product(a+v-b-w,y[2]+w-x[2]-v)
    if lead:return lead
    need(a+v==b+w and x[2]+v==y[2]+w,'unique factorization')
    dd=(1<<v)*3**x[2]-(1<<w)*3**y[2]
    return sign_two_power(a+v,x[1]-y[1],dd)


def main():
    started=time.monotonic()
    full=layer((A0,B0,K0),12)
    live=sorted((s for s in full if state_mod(s,1)),
                key=lambda s:(Q(s[0],3**s[2]),Q(s[1],3**s[2])))
    profiles=[list(roots(s,96)) for s in live]
    failures=[];survivors=[]
    for i,x in enumerate(live):
        for j in range(i+1,len(live)):
            y=live[j]
            fail=None
            for (a,v,_),(b,w,_) in zip(profiles[i],profiles[j]):
                need(v==w,'matching odd count')
                if compare(x,a,v,y,b,w)>0:
                    fail={'left':i,'right':j,'v':v,'left_wait':a,'right_wait':b}
                    break
            (failures if fail else survivors).append(fail or {'left':i,'right':j})
    need(failures,'the repaired conjecture is exercised')
    M=max(f['right_wait'] for f in failures)
    # Every frontier z lies between 2^(N-8) and 2^(N+16).
    for s in live:
        need(affine_sign(Q(s[0],3**s[2])-Q(1,256),Q(s[1],3**s[2]))>0,'lower frontier envelope')
        need(affine_sign(Q(s[0],3**s[2])-65536,Q(s[1],3**s[2]))<0,'upper frontier envelope')
    # Right challenge q+1<2^(N+M+17). A no-larger one-block left endpoint
    # has v<N+M+18 and a<v+M+26, hence a<N+2M+44.
    cutoff=N+2*M+64
    receivers=[]
    for i,s in enumerate(live):
        best=(0,0);eligible=[];last=None
        for a,v,p in roots(s,4800,cutoff):
            last=(a,v,p)
            if a>=cutoff:break
            if a-v>=M+26:continue
            eligible.append((a,v))
            if compare(s,a,v,s,*best)<0:best=(a,v)
        need(last is not None and last[0]>=cutoff,'all higher odd counts excluded')
        aa,vv,pp=last
        mod=3**vv
        need((g.powmod(2,aa,mod)*state_mod(s,vv)+1)%mod==0,'independent cutoff guard')
        if best[1]:
            aa0,vv0=best
            need((g.powmod(2,aa0,3**vv0)*state_mod(s,vv0)+1)%(3**vv0)==0,'best full native guard')
        receivers.append({'state':list(map(str,s)),'word':full[s],
                          'best_wait':best[0],'best_odds':best[1],
                          'cutoff_v':vv,'cutoff_a_bits':aa.bit_length(),
                          'eligible':eligible})
        print(json.dumps({'receiver':i,'best':best,'eligible':len(eligible),'cutoff_v':vv,'seconds':round(time.monotonic()-started,3)}),flush=True)
    repaired=[];still=[]
    for f in failures:
        i,j=f['left'],f['right']
        rec=receivers[i]
        a,v=rec['best_wait'],rec['best_odds']
        c=compare(live[i],a,v,live[j],f['right_wait'],f['v'])
        row={**f,'best_response_wait':a,'best_response_odds':v,'comparison':c}
        (repaired if c<=0 else still).append(row)
    # Independent ordinary specializations for the comparison arithmetic,
    # not substitutions in native-source checks.
    formula_checks=0
    for i,x in enumerate(live):
        for j,y in enumerate(live):
            for a,v,b,w in [(0,0,0,0),(1,2,0,1),(2,3,3,4),(7,9,9,7)]:
                smallX=1<<20000
                xx=Q(x[0]*smallX+x[1],3**x[2])
                yy=Q(y[0]*smallX+y[1],3**y[2])
                lx=Q(2,3)**v*(2**a*xx+1)-1
                ry=Q(2,3)**w*(2**b*yy+1)-1
                need(compare(x,a,v,y,b,w)==(lx>ry)-(lx<ry),'exact formal comparison calibration')
                formula_checks+=1
    out={'scope':'Actual frontier12; same-v failure panel through96; complete one-block response minima below the stated challenge envelope by exact cutoff.',
         'live_count':len(live),'same_depth_failures':len(failures),'same_depth_survivors':survivors,
         'failure_v_max':max(f['v'] for f in failures),'M':M,
         'repaired_by_different_depth':len(repaired),'still_no_one_block_response':still,
         'repaired':repaired,'receivers':receivers,'formula_checks':formula_checks,
         'seconds':time.monotonic()-started}
    (OUT/'block_responses.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('receivers','repaired','still_no_one_block_response')}),flush=True)
    if still:print(json.dumps({'first_complete_failure':still[0]}),flush=True)


if __name__=='__main__':main()
