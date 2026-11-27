"""Exact early-cut carry tests; no search failure is a nonexistence proof."""
from fractions import Fraction as F
from pathlib import Path
import json
from check_frontier import need, nmod, lift_target, v3, unit_state, replay

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / 'output'
CORPUS = next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
BRIDGE = json.loads((ROOT/'frontier_validation.json').read_text())['pumping']['bridge']


def inverse(word, n):
    h = 2*n+2
    for letter in word:
        if letter == 'E':
            h = 2*h-1
        else:
            need(h % 3 == 0, 'native ordinary inverse letter')
            h = 2*h//3
        need(h > 0, 'ordinary inverse positivity')
    return h


def affine(word):
    p,c,d = 2,2,1
    for letter in word:
        if letter == 'E':
            p,c = 2*p,2*c-d
        else:
            p,c,d = 2*p,2*c,3*d
    return F(p,d),F(c,d)


def branches():
    rows = []
    # y=4^k*m. Each row specifies Q=2^s*(a*y+b)/3^(s+q).
    # Exact valuation s+q makes the final rank canonical.
    templates = [
        ('t0_backtrack',16,11,0,
         lambda k,s:'EO'*(k-1)+'EEEOE'+'O'*s, 0, 1),
        ('t1_dead_backtrack',32,17,1,
         lambda k,s:'EO'*k+'EEOE'+'O'*s, 1, 2),
        ('t1_live',8,5,1,
         lambda k,s:'EO'*k+'OE'+'O'*s, 1, 5),
    ]
    for name,a,b,q,word,old_t,unit9 in templates:
        for k in range(1,33):
            s = 1
            while not (F(2**s*a*4**k,3**(s+q+k))<1
                       and F(b*2**s,3**(s+q))<1):
                s += 1
            r = s+q
            mod = 3**r
            mm = (-(b)*pow(a*4**k,-1,mod)) % mod
            m = next(mm+i*mod for i in range(3)
                     if v3(a*4**k*(mm+i*mod)+b)==r)
            j,jmod = lift_target(3**k*m,k+r+1)
            need(unit_state(j)==(k,old_t), 'old pump misses this unit branch')
            y9 = 4**k*m % 9
            need(y9 % (3 if old_t==0 else 9) == unit9,
                 'prescribed contrary branch')
            inv = word(k,s)
            gain,carry = affine(inv)
            need(gain==F(2**s*a*4**k,3**(s+q+k)), 'exact leading factor')
            need(carry==F(b*2**s,3**(s+q)), 'exact signed carry')
            check = replay(BRIDGE+inv,j)
            # Replay a small literal representative too, independent of the
            # huge exponential representation.
            nn = 3**k*m
            if nn % 2 == 0:
                nn += 3**(k+r+1)
            qq = inverse(inv,nn)
            need(qq < nn+1 and qq%2==0 and qq%3!=0,
                 'literal paying representative')
            rows.append(dict(branch=name,k=k,s=s,j=j,modulus=jmod,
                             unit_mod9=y9,word=inv,gain=str(gain),
                             carry=str(carry),donor_clock=len(inv)+5,
                             source_clock=4,check=check))
    return rows


def val_expr(p,c,d,j):
    # d is a power of 3; returns v3((p*n+c)/d) on the fixed original.
    q=v3(d)
    digits=q+16
    while True:
        r=(p*nmod(j,digits)+c) % 3**digits
        need(r%d==0, 'whole denominator')
        if r:
            return v3(r)-q
        digits*=2
        need(digits<4096, 'valuation test precision ceiling')


def residue(p,c,d,j,mod=3):
    q=v3(d)
    return ((p*nmod(j,q+2)+c)//d)%mod


def greedy(j,limit=128,bmax=5):
    # Keep the entire actual signed affine value (p*n+c)/d. At every
    # canonical productive state, select among E^b O^t, b=1,3,...,bmax,
    # maximal t, keeping either actual payment or a productive endpoint.
    # This is an actual adaptive single path, not a completeness search.
    p,c,d = 2,2,1
    word=''
    trace=[]
    for tick in range(limit):
        need(residue(p,c,d,j)==2, 'productive starting rank')
        candidates=[]
        for b in range(1,bmax+1,2):
            pp,cc=p*2**b,2**b*c-(2**b-1)*d
            t=val_expr(pp,cc,d,j)
            need(t>=1, 'odd E count permits O')
            pp,cc,dd=2**t*pp,2**t*cc,d*3**t
            # Price on the huge original: p<d suffices only after checking
            # that the carry and its bit size cannot reverse the sign.
            nn=181549864782+188286357654*j
            need(nn > max(abs(cc-dd).bit_length(),d.bit_length())+100,
                 'price and positivity far from leading boundary')
            paid=pp<dd or (pp==dd and cc<dd)
            res=residue(pp,cc,dd,j)
            if paid or res==2:
                candidates.append((F(pp,dd),F(cc,dd),b,t,pp,cc,dd,paid,res))
        need(bool(candidates),'at most three odd E counts include a productive one')
        cand=min(candidates)
        ratio,carry,b,t,p,c,d,paid,res=cand
        word+='E'*b+'O'*t
        trace.append(dict(step=tick,b=b,t=t,ratio=str(ratio),carry=str(carry),
                          residue=res,paid=paid))
        if paid:
            check=replay(BRIDGE+word,j)
            return dict(paid=True,word=word,trace=trace,check=check,
                        limit=limit,bmax=bmax)
    return dict(paid=False,word=word,trace=trace,limit=limit,bmax=bmax,
                status='finite policy run only; no inverse exclusion')


def ordinary_obstruction():
    # Source 27 has source clock 4 equal to 47. Exhaust every smaller
    # positive canonical donor, finishing each actual orbit at 1.
    n=27; target=47
    need(inverse('',n)==56,'bridge rank')
    source=n
    for _ in range(4):
        source=(3*source+1)//2 if source%2 else source//2
    need(source==target,'ordinary local source meeting')
    rows=[]
    for q in range(2,28,2):
        if q%3==0:continue
        x=q-1; seen=[]
        while x!=1:
            need(x not in seen and len(seen)<1000,'finite control orbit')
            need(x!=target,'no cheaper canonical donor reaches this cut')
            seen.append(x)
            x=(3*x+1)//2 if x%2 else x//2
        rows.append(dict(rank=q,orbit=seen+[1]))
    # The known positive cycle never visits47 either. Any noncanonical
    # positive even rank below28 would normalize to a cheaper canonical
    # rank, so the same test excludes it.
    # The bridge head55 itself has no ancestor among1,...,54.
    bridge_rows=[]
    for a in range(1,55):
        x=a; seen=[]
        while x!=1:
            need(x!=55,'55 is the least positive ancestor of55')
            need(x not in seen and len(seen)<1000,'complete small orbit')
            seen.append(x)
            x=(3*x+1)//2 if x%2 else x//2
        bridge_rows.append(dict(head=a,orbit=seen+[1]))
    reachable={}
    for row in rows:
        for t,x in enumerate(row['orbit']):
            reachable.setdefault(x,(row['rank'],t))
    reachable.setdefault(2,(2,1))
    x=27;path=[]
    while x not in reachable:
        path.append(x)
        x=(3*x+1)//2 if x%2 else x//2
    need((len(path),x)==(59,23),'first later payment')
    need(reachable[x]==(16,1),'actual cheap donor clock')
    return dict(source=27,source_clock=4,meeting=47,original_rank=28,
                k=3,t=0,donors=rows,bridge_minimal_ancestor=bridge_rows,
                first_later_payment=dict(source_clock=59,donor_rank=16,
                                         donor_clock=1,meeting=23,path=path),
                scope='all native inverse words at this ordinary cut; not the exponential family')


def late_crt():
    # Combine arbitrary bridge-anchor reserve with an actual later native
    # merger, preserving canonical head clocks and the original rank.
    # This extends the retained L5514 j=0 guard, not its coverage.
    def native_word(res,t):
        out=''
        for _ in range(t):
            out+='O' if res%2 else 'E'
            res=(3*res+1)//2 if res%2 else res//2
        return out
    def compose(word,constant):
        a,c,d=1,constant,1
        for w in word:
            if w=='O':a,c=3*a,3*c+d
            d*=2
        return a,c,d
    a0=121033243190; da=125524238436
    t=226; mod2=2**222
    source_word=native_word((pow(3,a0,2**t)-10)%2**t,t)
    donor_word=native_word((pow(3,a0-3,2**t)-1)%2**t,t)
    aa,cc,dd=compose(source_word,-10)
    ap,cp,dp=compose(donor_word,-1)
    need(source_word.count('O')==110 and donor_word.count('O')==113,
         'retained native odd counts')
    need(aa*27==ap and cc==cp and dd==dp,'literal late affine merger')
    rows=[]
    uncovered=[]
    for K in (4,5,6,8,16,32,64,128,256):
        target=27+3**K
        j3,mod3=lift_target(target,K+1)
        need(mod3==3**K,'exact ternary exponent cylinder')
        j=mod2*((j3*pow(mod2,-1,mod3))%mod3)
        need(j%mod2==0 and j%mod3==j3,'CRT keeps both actual guards')
        need(nmod(j,K+1)==target,'exact distance from ordinary anchor27')
        need(unit_state(j)==(3,0),'fixed coarse reserve and contrary unit')
        N=181549864782+188286357654*j
        A=a0+da*j
        need(3*A==2*N+6 and N%3==0,'native power-transport exponents')
        sw=native_word((pow(3,A,2**t)-10)%2**t,t)
        dw=native_word((pow(3,A-3,2**t)-1)%2**t,t)
        need(sw==source_word and dw==donor_word,'same literal late words')
        need(A>abs(cc).bit_length()+20,'positive actual endpoints')
        need(A-3 < N-3,'canonical donor below retained R>2^(N-3)')
        floor=0
        while 2**(floor+K)<3**K:floor+=1
        rows.append(dict(K=K,j=j,j_modulus=mod2*mod3,k=3,t=0,
                         minimum_inverse_E=floor,
                         source_clock=N+262,canonical_donor_clock=A+223,
                         canonical_rank_exponent=A-3,N=N,A=A))
        if K>=6:
            bad=1+mod2*(((j3-1)*pow(mod2,-1,mod3))%mod3)
            need(bad%mod2==1 and bad%mod3==j3,'contrary actual CRT guards')
            need(nmod(bad,K+1)==target and unit_state(bad)==(3,0),
                 'same exact ternary depth on uncovered originals')
            yy=64*(nmod(bad,12)//27)
            need(v3(16*yy+11)==2,'backtrack run too short to pay')
            need(bad%2==1,'neither retained even-j late guard occurs')
            uncovered.append(dict(K=K,j=bad,j_modulus=mod2*mod3,
                                  k=3,t=0,t0_backtrack_s=2,
                                  scope='misses this explicit early/late supplier, not all possible donors'))
    return dict(source_word=source_word,donor_word=donor_word,
                source_odd=110,donor_odd=113,constant=cc,
                terminal_clock=226,rows=rows,uncovered=uncovered)


def main():
    inputs=json.loads((CORPUS/'wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_exit/assets/native_inputs.json').read_text())
    fixed=[('j0',0),('j8',8)]+[(x,inputs[x]) for x in ('paid_j','eoe_j','ee_j')]
    actual=[]
    for name,j in fixed:
        k,t=unit_state(j)
        digits=k+32
        m=nmod(j,digits)//3**k
        y=4**k*m
        actual.append(dict(name=name,j=j,k=k,t=t,
                           t0_s=v3(16*y+11),
                           t1_dead_s=v3(32*y+17)-1,
                           t1_live_s=v3(8*y+5)-1,
                           policy=greedy(j)))
    result=dict(branches=branches(),fixed=actual,ordinary=ordinary_obstruction(),
                late_crt=late_crt())
    (ROOT/'carry_tests.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(branch_tests=len(result['branches']),
        fixed=[{k:v for k,v in r.items() if k not in ('policy','j')}|
               dict(paid=r['policy']['paid'],steps=len(r['policy']['trace']),
                    minimum_ratio=str(min(F(t['ratio']) for t in r['policy']['trace'])))
               for r in actual],
        ordinary_donors=len(result['ordinary']['donors']),
        crt_tests=len(result['late_crt']['rows']),
        uncovered_tests=len(result['late_crt']['uncovered'])),indent=2))


if __name__=='__main__':main()
