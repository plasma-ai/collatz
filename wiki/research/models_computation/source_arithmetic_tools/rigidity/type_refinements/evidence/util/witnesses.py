"""Check retained integer witnesses without rerunning their lattice searches."""
from fractions import Fraction
from pathlib import Path
import json
from common import require
import local_words as local
from quotients import prefix


def run():
    path=Path(__file__).resolve().parents[1]/'assets'/'row_witnesses.json'
    records=json.loads(path.read_text())['rows']
    require(len(records)==25,'declared exact witness coverage')
    dense=json.loads((local.BASE/'geometric_rows/evidence/assets/dense_direction.json').read_text())
    inter=json.loads((local.BASE/'useful_rows/evidence/assets/interleaved_word.json').read_text())
    words={'dense':list(map(int,dense['word'])),
           'interleaved':list(map(int,inter['word']))+[1]+[0]*429,
           'fixed18':prefix(9,8,891711488,18)[1],
           'q2':prefix(3,2,1,18)[1]}
    for r in records:
        p,q,k=r['p'],r['q'],r['k']
        row=r['row'];endpoint=len(row)-1+k
        word=words[r['fixture']][:endpoint]
        require(len(word)==endpoint,'entire required witness horizon')
        ys=[r['y0']]
        for e in word:
            value=p*ys[-1]+(p-q)*e
            require(e in (0,1) and value%q==0,'witness native guarded step')
            ys.append(value//q)
        if r['ell']:
            groups,_=local.grouped(word,len(row),k,r['ell'])
            require(all(len({row[j] for j in g})==1 for g in groups),
                    'witness really is type constant')
        paid=local.core.full_pair(ys,word,row,p,q,r['chart'],k)
        require(paid['full_gcd']==r['full_gcd'],'witness entire affine gcd')
        require(paid['actual_v2']==r['actual_v2'],'witness actual valuation')
        if 'l1_norm' in r:
            require(sum(map(abs,row))==r['l1_norm'],'witness exact coefficient norm')
            require(local.ge(row,p,q,k),'witness geometric nonvanishing')
        h=r['chart'][2]
        actual_price=Fraction(h*q**(len(row)-1)*paid['price'],
                              paid['full_gcd']*2**paid['actual_v2'])
        if 'fixed_conductor_price' in r:
            require(paid['ambient_K']==paid['actual_v2'],'witness fixed native conductor')
            require(actual_price==Fraction(r['fixed_conductor_price']),
                    'witness fixed-conductor price')
        if r['name']=='native_guard':
            require(sum(row)%5==r['sum_mod5'] and paid['full_gcd']%5!=0,
                    'witness coefficient-sum guard and localized clearing')
            require(paid['actual_v2']==r['native_K']+r['extra'],
                    'witness coefficient-generated precision separated')
            require(paid['primitive_value']==2**paid['actual_v2'],
                    'witness pure dyadic primitive value')
            require(actual_price==Fraction(r['normalized_actual_price']),
                    'witness full guarded actual-divisor price')
    return len(records)
