"""Fully paid compatible centers for repeated 01 bursts.

Exact finite family search, not a complete rational-center optimization.
The center matches one shared bank, with one full primitive gcd.
"""
from checks import require, OUT, BASE, ROOT
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys

HERE=Path(__file__).resolve().parent
BASE=ROOT/'wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint'
sys.path.insert(0,str(BASE/'center_chains/evidence/util'))
from chain_checks import relation,history,height,out
from moving_pencil import raw_replay,lgfrac


def tiny(q):
    return dict(fraction=str(q),height=height(q))


def priced(ms,ns,ss,qs):
    z=relation(ms,ns,ss,qs)
    require(not z['zeros'], "not z['zeros']")
    require(all(r>=0 for r in z['Q']), "all((r >= 0 for r in z['Q']))")
    return dict(centers=[tiny(q) for q in qs],price=z['Wstar'],
                log2_price=lgfrac(z['Wstar']),residuals=z['Q'],
                full_gcd=math.gcd(*z['terms']),outside_gcd=out(math.gcd(*z['terms'])),
                primitive=z['primitive'],primitive_height=z['H'])


def main():
    words=json.loads((BASE/'packet_trees/evidence/assets/words.json').read_text())
    results=[]
    for w in words:
        if w['name'] not in ('regular_ramp','shallow_burst'):
            continue
        es=raw_replay(w)[:2]
        for e in es:
            b=(len(e['word'])-1)//2
            require(e['word']=='01'*b+'0', "e['word'] == '01' * b + '0'")
            require(e['C']==4**(b+1)-3**(b+1), "e['C'] == 4 ** (b + 1) - 3 ** (b + 1)")
            # The two local endpoint centers make a homogeneous exact link.
            qi=-F(1,3**(e['d']-1))
            qo=-F(1,2**(e['dn']-1))
            require((1 << e['K'])*(e['m2']+qo)==3**e['D']*(e['m']+qi), "(1 << e['K']) * (e['m2'] + qo) == 3 ** e['D'] * (e['m'] + qi)")
        ms,ns,ss=history(es)
        depths=[es[0]['d'],es[0]['dn'],es[1]['dn']]
        q0=-F(1,3**(depths[0]-1))
        q2=-F(1,2**(depths[2]-1))
        r=depths[1]-1
        qin=-F(1,3**r);qout=-F(1,2**r)
        endpoints={label:priced(ms,ns,ss,[q0,q,q2])
                   for label,q in [('qin',qin),('qout',qout),('half',(qin+qout)/2)]}
        best=None
        checked=0
        improvements=[]
        for s in range(2**r,3**r+1):
            q=-F(1,s)
            z=priced(ms,ns,ss,[q0,q,q2])
            checked+=1
            if best is None or F(z['price'])<F(best['price']):
                best=dict(denominator=s,**z)
                improvements.append(dict(denominator=s,price=z['price'],
                                         outside_gcd=z['outside_gcd']))
        natural=relation(ms,ns,ss,[F(0)]*3)
        outside_content_bound=out(math.gcd(
            3**(depths[0]-1)*ms[0]-1,2**(depths[2]-1)*ms[2]-1))
        all_interval_lower=F((ms[0]+1)*3**(depths[0]-1)
                             *2**(r+depths[2]-1),outside_content_bound)
        require(all_interval_lower>F(natural['Wstar']), "all_interval_lower > F(natural['Wstar'])")
        result=dict(word=w['name'],depths=depths,N=ns[-1],S=ss[-1],M=ms[0],
                    endpoint_choices=endpoints,unit_fraction_centers_checked=checked,
                    best_unit_fraction=best,improving_candidates=improvements,
                    natural_price=natural['Wstar'],natural_log2_price=lgfrac(natural['Wstar']),
                    fixed_endpoint_outside_content_bound=outside_content_bound,
                    all_rational_middle_interval_price_lower=str(all_interval_lower),
                    log2_interval_lower=lgfrac(all_interval_lower),
                    scope='all q1=-1/s with integer 2^r<=s<=3^r; endpoints fixed')
        results.append(result)
    # Exact cancellation bounds for interior fixed rational mixtures.
    mixing=[]
    for lam in (F(1,2),F(1,3),F(2,3),F(3,5),F(8,9)):
        for r in (4,8,16,32):
            q=-(lam/F(2**r)+(1-lam)/F(3**r))
            require(-F(1,2**r)<q<-F(1,3**r), '-F(1, 2 ** r) < q < -F(1, 3 ** r)')
            mixing.append(dict(lam=str(lam),r=r,center=str(q),height=height(q),
                               log2_height=math.log2(height(q))))
    (OUT / 'burst_centers.json').write_text(json.dumps(dict(rows=results,mixing=mixing),indent=2)+'\n')
    print(json.dumps([dict(word=z['word'],depths=z['depths'],N=z['N'],
              natural_log2_price=z['natural_log2_price'],
              endpoints={k:v['log2_price'] for k,v in z['endpoint_choices'].items()},
              unit_fraction_centers_checked=z['unit_fraction_centers_checked'],
              best_denominator=z['best_unit_fraction']['denominator'],
              best_log2_price=z['best_unit_fraction']['log2_price'],
              best_full_outside_gcd=z['best_unit_fraction']['outside_gcd']) for z in results],indent=2))


if __name__=='__main__':
    main()
