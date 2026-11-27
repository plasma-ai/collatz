"""Fraction comparison, exact unit counterexample and cumulative transport."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm, floor
import json
from fraction_optimizer import triple_coords
from optimizer import anchors, width
from unit import unit_minimum
from primitive import orbit_prefix
from common import check, OUTPUT

def fraction_unit(rows,n,Y):
    hs=[F(str(r['h'])) for r in rows]
    ss=[F(str(r['S'])) for r in rows]
    E=rows[n]['t']+rows[n]['d']
    M=2**E
    candidates=[]
    for J in combinations(range(n+1),3):
        cc=triple_coords(hs,ss,J)
        if cc is None:
            continue
        root=cc((1,-Y))
        offset=cc((0,M))
        for r,b in zip(root,offset):
            if r:
                j=floor((-b/r-1)/2)
                for u in (2*j+1,2*j+3):
                    w=(u,M-Y*u)
                    z=cc(w)
                    candidates.append((sum(abs(q) for q in z),J,w,z))
    D,J,w,z=min(candidates)
    check(sum(z)==w[0] and sum(ss[J[k]]*z[k] for k in range(3))==w[1],'unit image')
    check(sum(hs[J[k]]*z[k] for k in range(3))==0,'unit mixed constraint')
    check(gcd(*w)==1 and Y*w[0]+w[1]==M,'unit complete gcd and value')
    degree=rows[n]['O']
    coeff=[z[k]/(3**rows[J[k]]['O']*2**(degree-rows[J[k]]['O'])) for k in range(3)]
    clearing=lcm(*(q.denominator for q in coeff))
    check(gcd(clearing*w[0],clearing*w[1])==clearing,'unit full polynomial clearing')
    return dict(D=D,J=J,w=w,z=z,E=E,r=F(M)/((Y+ss[n])*D))


def run():
    seed=1179740239
    Y=seed+1
    rows=anchors(seed)
    old,new=fraction_unit(rows,9,Y),fraction_unit(rows,11,Y)
    for n,w in ((9,old),(11,new)):
        fast=unit_minimum(rows,n,Y)
        check(str(w['D'])==str(fast['D']),'independent complete unit minimum')
    check(new['r']<old['r']<F(1,2),'unit completed-witness failure')
    check(3*rows[10]['d']-2*(rows[10]['t']-rows[9]['t']-rows[9]['d'])==10,'qualifier clearance')
    pd=all(3*r['d']-2*r['t']<=3*rows[9]['d']-2*rows[9]['t'] for r in rows[10:])
    check(pd, 'unit counterexample anchor is present-dominated')
    check(old['w'] == (233, -1568976) and old['D'] == F(13528687, 617), 'old exact unit witness')
    check(new['w'] == (29823, 978911312) and new['D'] == F(11353665727242820113, 2861940681071), 'new exact unit witness')
    check(old['r'] == F(26559826857, 2499438451937), 'old exact unit ratio')
    check(new['r'] == F(269432193330333326883717, 35839484580461927067054143), 'new exact unit ratio')
    check(new['r']/old['r'] == F(15644145908338960986376560549, 22112961986145009000372406231), 'exact unit gain')
    check(new['D'] > 128*old['D'], 'unit loss persists after price charge')
    for n in (9, 11):
        actual_width, _ = width(rows, n, Y)
        check(str(actual_width) == str(F(5683385980615131136, 4846187115)), 'exact unchanged continuous width')
    _,prefix=orbit_prefix(seed,3,1,100)
    for w in (old,new):
        O,v=prefix[w['E']-1]
        M=2**w['E']
        check(-v*pow(3**O,-1,M)%M==Y%M,'independent causal prefix')
    # One fixed full-source root lift across a finite sequence of actual
    # windows. Every step tests the constructive odd-slope transport bound.
    test=[]
    for ss in (27,183,1764009,1179740239):
        rr,pp=orbit_prefix(ss,3,1,300)
        YY=ss+1
        hs=[F(str(r['h'])) for r in rr]
        vs=[F(str(r['S'])) for r in rr]
        root=None
        for n in range(2,8):
            for J in combinations(range(n+1),3):
                cc=triple_coords(hs,vs,J)
                if cc:
                    zz=cc((1,-YY))
                    root=(n,J,zz,sum(abs(z) for z in zz))
                    break
            if root:
                break
        start,J,zz,C=root
        prev=None
        for n in range(start,min(len(rr),20)):
            now=fraction_unit(rr,n,YY)
            q=now['D']/2**now['E']
            if prev:
                check(q<=prev['q']+C/F(2**now['E']),'summable inverse-quality loss')
                scale=2**(now['E']-prev['E'])
                u=scale*prev['w'][0]+1
                v=2**now['E']-YY*u
                check(gcd(u,v)==1,'primitive transport image')
            prev=dict(q=q,E=now['E'],w=now['w'])
        # A first test of source-aware precision selection: pay a concrete
        # absolute error allowance before using the rounded primitive pin.
        selected=[]
        for n in range(start,len(rr)):
            E=rr[n]['t']+rr[n]['d']
            Pi=YY+F(str(rr[n]['S']))
            if C*Pi/F(2**E)<=F(1,2**(len(selected)+2)):
                selected.append((n,E,str(C*Pi/F(2**E))))
                if len(selected)==3:
                    break
        check(len(selected)==3,'three causal paid-error thresholds reached in finite test')
        test.append(dict(seed=ss,root_triple=J,root_cost=str(C),selected=selected))
    out=dict(seed=seed,old={k:str(v) for k,v in old.items() if k!='z'},
             new={k:str(v) for k,v in new.items() if k!='z'},
             gain=str(new['r']/old['r']),pd=pd,transport=test)
    (OUTPUT / 'unit_values.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Independent unit-value counterexample confirmed; pd:',pd,flush=True)
    print('Four fixed-root transport sequences and three thresholds each passed',flush=True)
