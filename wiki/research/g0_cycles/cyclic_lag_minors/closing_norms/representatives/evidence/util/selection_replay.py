"""Replay exact selected remainders, two-prime norms, clearings and controls.

No search, LLL, FFT or floating approximation is an input to these decisions.
The retained vectors are witnesses, not cached successful output.
"""
from fractions import Fraction
from math import gcd
import json
from arithmetic import (ASSETS,OUTPUT,read,field,shift,gamma,precision,norm,val,
                        require,floor_log2,controls)


def check(row):
    data=field(row['word'],row['mu'],row['c'],2)
    source=data['f']
    if row.get('unit_beta_minus_one'):
        source=[a-b for a,b in zip(shift(source,1),source)]
    Q,F,E,h=row['Q'],row['F'],row['E'],row.get('h',0)
    require([row['mu']**h*x for x in shift(F,E)]==
            [a-b for a,b in zip(source,gamma(data,Q))], 'complete charged identity')
    if not any(F):
        require(row.get('zero'), 'zero remainder is explicitly rejected')
        return dict(name=row.get('source',row.get('name')),zero=True)
    require(not row.get('zero'), 'correct nonzero annotation')
    e=precision(data,F)
    N=norm(shift(F,-e));vmu=val(N,row['mu'])
    ratio=Fraction(N//row['mu']**vmu,data['D'])
    q=data['D']//gcd(data['D'],data['theta_numerator'][0])
    require(gcd(q,2*row['mu'])==1,'native-unit source denominator')
    cleared=q**data['n']*ratio
    require(cleared.denominator==1 and cleared>=1,'literal degree-K clearing floor')
    if q==1:require(ratio.denominator==1 and ratio>=1,'ordinary nonzero norm floor')
    return dict(name=row.get('source',row.get('name')),method=row.get('method',row.get('policy')),
                zero=False,ratio=str(ratio),floor_log2_ratio=floor_log2(ratio),
                degree=data['n'],E=E,h=h,extra_beta=e,other_native=vmu,clearing_q=q)


def main():
    carry=[check(r) for r in read(ASSETS/'carry_choices.json')]
    embedding=[check(r) for r in read(ASSETS/'embedding_choices.json')]
    require(len(carry)==119 and not any(r['zero'] for r in carry),'complete carry witness domain')
    require(len(embedding)==52 and sum(r['zero'] for r in embedding)==34,
            '18 nonzero embedding witnesses and 34 rejected zeros')
    expected={'19/5':[-3]*6,'bounded range 94':[155,157,11,145,164,158],
              'modified 306':[728,740,756,707,717,713]}
    for name,bins in expected.items():
        require([r['floor_log2_ratio'] for r in embedding if r['name']==name]==bins,
                'exact retained embedding norm bins')
    cube=[0]*306;cube[0],cube[102],cube[204]=1,-1,1
    require(norm(cube)==9**102 and Fraction(9**102,2**306)>1,
            'independent half-coefficient cube does not imply subunit norm')
    terminal=[]
    for name,w,mu,c in controls():
        if gcd(len(w),sum(w))!=1:continue
        data=field(w,mu,c,2);D=data['D'];n=data['n']
        require(all(t%D==0 for t in data['theta_numerator']),'actual ordinary control')
        Q=[t//D for t in data['theta_numerator']];Q[0]-=1
        one=[1]+[0]*(n-1);F=gamma(data,one)
        require(F==[a-b for a,b in zip(data['f'],gamma(data,Q))],'terminal quotient one')
        require(norm(F)==D,'terminal control norm floor exactly one')
        twice=[2*x for x in F]
        require(precision(data,twice)==n and shift(twice,-n)==F,'nonzero signed carry self-loop')
        terminal.append(name)
    require(len(terminal)==17,'coprime terminal control domain')
    (OUTPUT/'selection_replay.json').write_text(json.dumps(
        dict(carry=carry,embedding=embedding,terminal_controls=terminal),indent=2)+'\n')
    print('119 carries, 18 embedding norms, 34 zero decisions, 17 terminal controls')


if __name__=='__main__':main()
