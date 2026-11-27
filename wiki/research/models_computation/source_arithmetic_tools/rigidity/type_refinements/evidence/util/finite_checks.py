"""Reproduce exact local-word, refinement and full-price checks.

Run from the repository root under the memory wrapper. Expected runtime:
several minutes for the complete declared scope. No infinite or uniform
claim is asserted by these finite checks.
"""
from common import OUT, require
from pathlib import Path
from fractions import Fraction
from itertools import product
from math import gcd
import importlib.util
import json
import sys

sys.set_int_max_str_digits(100000)
HERE=Path(__file__).resolve().parent

def module(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+'.py'))
    value=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value

def main():
    local=module('local_words')
    local.main()
    data=json.loads((local.BASE/'useful_rows/evidence/assets/interleaved_word.json').read_text())
    word=list(map(int,data['word']))+[1]+[0]*429
    inter=local.test('interleaved',word,862,431,[12])
    require(inter[0]['kernel_dimension']==21, "finite_checks: inter[0]['kernel_dimension'] == 21")
    require(all(r['norm']==5 for r in inter[0]['useful_rows']), "finite_checks: all((r['norm'] == 5 for r in inter[0]['useful_rows']))")
    (OUT / 'interleaved_local12.json').write_text(json.dumps(inter,indent=2)+'\n')
    module('refinement').main()
    module('joint_prices').main()
    boxed=json.loads((OUT/'joint_prices.json').read_text())
    require(len(boxed)==7,'seven declared joint-price boxes')
    require(sum(r['candidates'] for r in boxed)==32523,
            'complete nonzero joint-box evaluations')
    require(sum(r['zero_candidates'] for r in boxed)==238,
            'complete source-zero joint-box evaluations')

    a=json.loads((OUT / 'refinement.json').read_text())
    split=next(r for r in a['scans'][0]['records'] if not r['rank_increase'])
    require(split['rank_before']==split['old_types']==32, "finite_checks: split['rank_before'] == split['old_types'] == 32")
    require(split['order']==592480440820, "finite_checks: split['order'] == 592480440820")
    require(gcd(*split['raw_row'])==1, "finite_checks: gcd(*split['raw_row']) == 1")
    require(split['raw_norm']==8605823838261>26*2**32, "finite_checks: split['raw_norm'] == 8605823838261 > 26 * 2 ** 32")
    short=next(z for z in json.loads((OUT / 'local_words.json').read_text())
               if z['name']=='norm26' and z['ell']==6)
    fixture=json.loads((local.BASE/'geometric_rows/evidence/assets/dense_direction.json').read_text())
    word=list(map(int,fixture['word']))
    prices=[]
    for p,q,chart in local.core.NATIVE:
        ys=local.core.realized(p,q,word,chart)
        candidates=[('first_split',split['raw_row']),
                    ('joint_ell6',next(r['row'] for r in short['useful_rows'] if r['p']==p)),
                    ('unrestricted26',fixture['rows'][0]['row'])]
        records=[]
        for label,row in candidates:
            v=local.core.full_pair(ys,word,row,p,q,chart,32)
            h=chart[2];g=v['full_gcd']
            price=Fraction((h//(h&-h))*v['price'],(g//(g&-g))*q**32)
            require(price>=1, 'finite_checks: price >= 1')
            v['label']=label;v['normalized_price']=str(price)
            records.append(v)
        require(Fraction(records[0]['normalized_price'])>Fraction(records[1]['normalized_price'])>Fraction(records[2]['normalized_price']), "finite_checks: Fraction(records[0]['normalized_price']) > Fraction(records[1]['normalized_price']) > Fraction(records[2]['normalized_price'])")
        prices.append(dict(p=p,q=q,source=ys[0],comparisons=records))
    (OUT / 'split_vs_joint_prices.json').write_text(json.dumps(prices,indent=2)+'\n')

    witnesses=[]
    for p,q,m in [(9,8,3),(243,128,2),(2187,2048,2)]:
        def residue(w):
            mod=q**len(w)
            return -(p-q)*sum(e*q**i*pow(p,-i-1,mod) for i,e in enumerate(w))%mod
        prev={residue(w) for w in product((0,1),repeat=m-1)}
        bad=[(w,residue(w),residue(w)//q) for w in product((0,1),repeat=m)
             if residue(w)//q not in prev]
        require(bad, 'finite_checks: bad')
        witnesses.append(dict(p=p,q=q,m=m,previous=sorted(prev),witness=bad[0]))
    zeta=Fraction(18,17)
    distance=zeta*Fraction(9,8)-1
    require(distance==Fraction(13,68)>Fraction(1,9), 'finite_checks: distance == Fraction(13, 68) > Fraction(1, 9)')
    witnesses.append(dict(formal_band_source=8,period='01',zeta=str(zeta),
                          first_failed_distance=str(distance)))
    (OUT / 'scope_witnesses.json').write_text(json.dumps(witnesses,indent=2)+'\n')
    print('PASS: local rules, minimal split, joint prices, fixed sources, boundary and scope witnesses.')

if __name__=='__main__':
    main()
