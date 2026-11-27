"""Exact author checks for block windows."""
from fractions import Fraction as F
from itertools import combinations
import json
import math
import mixed_blocks as m

from common import OUTPUT, check


def cuts(rows,a):
    first=rows[0]
    out=[(F(1),first['source_before'])]
    for row in rows:
        h=F(2**(row['end']-first['t']),a**(row['O']+row['d']-first['O']))
        out.append((h,row['source_after']))
    return out


def triple_metric(cs,idx):
    # Solve z0+z1+z2=u, sum(Si zi)=v, sum(hi zi)=0.
    h=[cs[i][0] for i in idx]
    s=[cs[i][1] for i in idx]
    aa,bb=h[0]-h[2],h[1]-h[2]
    cc,dd=s[0]-s[2],s[1]-s[2]
    determinant=aa*dd-bb*cc
    if not determinant:
        return None
    def coords(w):
        u,v=w
        rhs1,rhs2=-h[2]*u,v-s[2]*u
        z0=(rhs1*dd-bb*rhs2)/determinant
        z1=(aa*rhs2-rhs1*cc)/determinant
        z2=u-z0-z1
        return z0,z1,z2
    for w in ((1,0),(0,1)):
        z=coords(w)
        m.check(sum(z)==w[0] and sum(s[i]*z[i] for i in range(3))==w[1]
                and not sum(h[i]*z[i] for i in range(3)),"three-cut source image and balance")
    return coords


def metrics(cs):
    out=[]
    for idx in combinations(range(len(cs)),3):
        cc=triple_metric(cs,idx)
        if cc:
            out.append((idx,cc))
    m.check(bool(out),"mixed block image has rank two")
    return out


def norm(w,ms):
    return min((sum(abs(x) for x in cc(w)),idx) for idx,cc in ms)


def width(cs,Y):
    def pair(i,j):
        hi,si=cs[i]
        hj,sj=cs[j]
        return abs((Y+si)*hj-(Y+sj)*hi)/(hi+hj)
    return max((pair(i,j),(i,j)) for i,j in combinations(range(len(cs)),2))


def optimize(cs,rho,e,Y):
    ms=metrics(cs)
    choices=[]
    for idx,cc in ms:
        w,D,z,_=m.minimum(rho,e,Y,cc)
        choices.append((D,idx,w,z))
    D,idx,w,z=min(choices)
    m.check(norm(w,ms)[0]==D,"sparsified global norm agrees at the winner")
    m.check(math.gcd(*w)==2**m.v2(math.gcd(*w)),"global optimizer removes full odd content")
    return dict(cost=D,cuts=idx,image=w,coefficients=z,triple_count=len(ms)),ms


def bounded_oracle_checks():
    # Exact positive h and source sums, deliberately unrelated to an orbit.
    # Every image satisfies |u|<=D and |v|<=3D, bounding this exhaustive oracle.
    cs=[(F(1),F(0)),(F(2,3),F(1)),(F(1,2),F(2)),(F(1,4),F(3))]
    ms=metrics(cs)
    count=0
    for e in range(1,4):
        for rho in range(2**e):
            for Y in (1,4):
                chosen,_=optimize(cs,rho,e,Y)
                D=chosen['cost']
                boundu=math.floor(D)
                boundv=math.floor(3*D)
                for u in range(-boundu,boundu+1):
                    v0=(-rho*u)%2**e
                    low=math.ceil(F(-boundv-v0,2**e))
                    high=math.floor(F(boundv-v0,2**e))
                    for j in range(low,high+1):
                        v=v0+j*2**e
                        if Y*u+v:
                            m.check(norm((u,v),ms)[0]>=D,"independent finite lattice enumeration")
                count+=1
    # A dense feasible lift must be no cheaper than its sparsification.
    dense=0
    for aa in range(-2,3):
        for bb in range(-2,3):
            for cc in range(-2,3):
                z=(F(aa),F(bb),F(cc),-(aa+cs[1][0]*bb+cs[2][0]*cc)/cs[3][0])
                w=(sum(z),sum(z[i]*cs[i][1] for i in range(4)))
                m.check(norm(w,ms)[0]<=sum(abs(x) for x in z),"exact sparse lift beats each dense lift")
                dense+=1
    return dict(lattice=count,dense_lifts=dense)


def actual_windows():
    out=[]
    for seed,a,eta in ((751,3,1),(4095,3,1),(17,3,-1),(7,5,1)):
        Y=(a-2)*seed+eta
        word=m.actual(seed,400,a,eta)
        rows=m.blocks(word,a,eta)
        start=next(i for i in range(len(rows)-1)
                   if (rows[i]['d'],rows[i]['g'])!=(rows[i+1]['d'],rows[i+1]['g']))
        for length in (2,4,6):
            chosen_rows=rows[start:start+length]
            cs=cuts(chosen_rows,a)
            e=chosen_rows[-1]['end']+1
            rho=m.bank(word,e,a,eta)
            m.check(rho==Y%2**e,"one fixed integer bank covers the complete window")
            best,ms=optimize(cs,rho,e,Y)
            K,pair=width(cs,Y)
            price=abs(Y)+abs(cs[-1][1])
            Droot=norm((1,-Y),ms)[0]
            M=2**e
            D=best['cost']
            m.check(M/K<=D<=M/K+Droot/2,"exact width floor and nearest-root-line upper bound")
            m.check(K<price,"strict full-price defect at the positive chart bank")
            # The real width is attained on the reported two-cut direction.
            i,j=pair
            z=[F(0)]*len(cs)
            z[i],z[j]=cs[j][0],-cs[i][0]
            value=sum(z[k]*(Y+cs[k][1]) for k in range(len(cs)))
            m.check(abs(value)==K*sum(abs(x) for x in z),"two-cut width witness")
            out.append(dict(seed=seed,a=a,eta=eta,Y=Y,blocks=length,start_block=start,e=e,
                            cost=str(D),width=str(K),price=str(price),root_cost=str(Droot),
                            floor_paid_ratio=str(price/K),margin=e-m.log2q(D*price),
                            winner=list(best['cuts']),image=list(map(str,best['image'])),
                            triples=best['triple_count']))
    return out


def determinants():
    total=0
    for a in (3,5):
        for eta in (-1,1):
            for d in range(1,9):
                for e in range(1,9):
                    for g in range(1,5):
                        for h in range(1,5):
                            ci,cj=a**d-2**(d+g),a**e-2**(e+h)
                            Hi,Hj=eta*2**d*(2**g-1),eta*2**e*(2**h-1)
                            tau=ci*Hj-cj*Hi
                            if (d,g)==(e,h):
                                m.check(not tau,"identical block gives rank one")
                            elif d!=e:
                                m.check(m.v2(tau)==min(d,e),"unequal-depth determinant exact two-valuation")
                                if g==h:
                                    m.check(tau==eta*(2**g-1)*(a**d*2**e-a**e*2**d),
                                            "equal-gap depth-jump resultant")
                            else:
                                m.check(tau==eta*2**d*(a**d-2**d)*(2**h-2**g),
                                        "equal-depth distinct-gap determinant")
                                m.check(m.v2(tau)==d+min(g,h),"equal-depth determinant exact two-valuation")
                            total+=1
    return total


def p9_bounds():
    # Integer inequalities support the symbolic all-order estimate. No floats
    # are used to decide a sign or a root exclusion.
    out=[]
    for d in range(2,41):
        O,t,E=4*d*d+3*d-8,4*d*d+11*d-17,4*d*d+21*d+1
        bound_square=F(6*2**(E-t)*3**O*3**(2*d+1),2**(2*d+1))
        # Y=8 has full price <=12 and mismatch valuation exactly two.
        m.check(144*bound_square < 2**(2*E),"positive-three P9 upper paid bound below dyadic scale")
        m.check(bound_square < 2**(2*(E-2)),"short-vector bound excludes the positive bank root")
        out.append(dict(d=d,e=E,log2_bound_margin=E-0.5*m.log2q(144*bound_square)))
    return out


def initialized_growth():
    # A nested best family has a valid explicit starting ratio and a paid
    # monotonicity inequality. Its raw precision may outgrow its primitive
    # precision, so this is not claimed to be an H1 supplier.
    seed,a,eta=4095,3,1
    Y=seed+1
    word=m.actual(seed,500,a,eta)
    rows=m.blocks(word,a,eta)
    out=[]
    previous=None
    for length in range(2,8):
        cs=cuts(rows[:length],a)
        e=rows[length-1]['end']+1
        best,ms=optimize(cs,Y%2**e,e,Y)
        price=Y+cs[-1][1]
        amplitude=F(2**e)/best['cost']
        constant_cost=norm((0,1),ms)[0]
        m.check(amplitude>=1/constant_cost,"valid restricted-family initialization")
        if previous:
            m.check(amplitude>=previous['amplitude'],"nested best paid radius is monotone before price")
        out.append(dict(blocks=length,e=e,amplitude=amplitude,
                        price=price,ratio=amplitude/price,
                        initialized_lower=1/(price*constant_cost)))
        previous=out[-1]
    return [{k:(str(v) if isinstance(v,F) else v) for k,v in row.items()} for row in out]


def finite_qualified_gain_test():
    # Use the first two complete block filters as a certified subfamily.
    # At later cut precision, this supplies a rigorous LOWER bound on the
    # optimum of every window retaining it. A future optimum has ratio <=1
    # at this actual bank, giving an UPPER bound on any claimed paid gain.
    witnesses=[]
    for N in (12,16,20,24,28,32):
        seed,Y=2**N-1,2**N
        word=m.actual(seed,1200,3,1)
        rows=m.blocks(word,3,1)
        if (rows[0]['d'],rows[0]['g'])==(rows[1]['d'],rows[1]['g']):
            continue
        coords=m.pair_metric(rows[0],rows[1],3)
        for j in range(2,min(len(rows)-1,100)):
            row=rows[j]
            if row['d']<3:
                continue
            future=max(rows[j+1:],key=lambda r:3*r['d']-2*(r['t']-row['t']-row['d']))
            clearance=3*future['d']-2*(future['t']-row['t']-row['d'])
            if clearance<=9:
                continue
            e=row['t']+row['d']
            m.check(m.bank(word,e,3,1)==Y%2**e,"full actual prefix certifies the pre-block congruence")
            w,D,cc,_=m.minimum(Y%2**e,e,Y,coords)
            price=Y+rows[j-1]['source_after']
            m.check(rows[j-1]['source_after'] == F(row['v'],row['u']),
                    'old price includes every complete preceding block')
            ratio=F(2**e)/(D*price)
            m.check(0<ratio<=1,"actual compatible old certificate has a paid ceiling")
            if ratio>F(100,101):
                # Embed at the full old degree, before the selected block.
                # Precision e is supplied independently by the actual prefix.
                native_degree=rows[1]['O']+rows[1]['d']
                old_degree=row['O']
                shift=old_degree-native_degree
                m.check(shift>=0,'old complete-window degree contains the pair')
                powers=(shift,shift+rows[1]['d'],shift+rows[0]['d']+rows[1]['d'])
                polynomials=[cc[i]/(2**q*3**(old_degree-q))
                             for i,q in enumerate(powers)]
                clearing=math.lcm(*(p.denominator for p in polynomials))
                gcd=math.gcd(*w)
                full_gcd=math.gcd(clearing*w[0],clearing*w[1])
                m.check(full_gcd==clearing*gcd,'qualified witness clears the whole image gcd')
                m.check(e+m.v2(clearing)-m.v2(full_gcd)==e-m.v2(gcd),
                        'qualified witness retains exactly the paid primitive precision')
                m.check(Y*w[0]+w[1]!=0 and (Y*w[0]+w[1])%2**e==0,
                        'qualified old witness has nonzero value at its certified scale')
                witnesses.append(dict(N=N,Y=str(Y),block=j,t=row['t'],d=row['d'],
                                      gap=row['g'],clearance=clearance,e=e,
                                      old_degree=old_degree,clearing=str(clearing),
                                      full_gcd=str(full_gcd),effective=e-m.v2(gcd),
                                      witness_t=future['t'],witness_d=future['d'],
                                      old_ratio_lower=str(ratio),
                                      gain_upper=str(1/ratio),image=list(map(str,w))))
                break
    m.check(bool(witnesses),"first test finds a qualified deep block with gain below 1.01")
    m.check([w['N'] for w in witnesses] == [24,28], 'both declared fixed-gain witnesses retained')
    witness = witnesses[-1]
    m.check((witness['block'],witness['t'],witness['d'],witness['gap'],witness['e'],
             witness['witness_t'],witness['witness_d'],witness['clearance'])
            == (27,139,6,1,145,148,6,12), 'exact qualifying anchor witness for seed 2**28-1')
    m.check(F(witness['old_ratio_lower']) ==
            F(41742027831190401398320185705363146742316798985505,
              41823794722191899720969027124095171417698383618794),
            'retained lower bound recomputed with the whole old source price')
    return witnesses


def run():
    output=dict(oracle=bounded_oracle_checks(),determinants=determinants(),
                windows=actual_windows(),P9_bounds=p9_bounds(),
                initialized_growth=initialized_growth(),
                qualified_gain=finite_qualified_gain_test())
    (OUTPUT/'block_windows.json').write_text(json.dumps(output,indent=2)+'\n')
    print('Exact independent oracle:',output['oracle'])
    print('All block-type determinant checks:',output['determinants'])
    print('Complete actual windows with exact value-width pin:',len(output['windows']))
    print('P9 exact upper-bound checks:',len(output['P9_bounds']))
    print('Correctly initialized nested-family transitions:',len(output['initialized_growth'])-1)
    print('Qualified deep-block fixed-gain counterexamples:',
          [{k:r[k] for k in ('N','block','d','gap','clearance','e','gain_upper')}
           for r in output['qualified_gain']])
    print('All full-source window, root-pin and sparse-lift checks passed.')
