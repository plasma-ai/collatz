"""Character trace controls and exact low-frequency ambiguity of signed data.

The two equal-moment measures are abstract residue sets, not Collatz words.
"""
from checks import require
import json
from math import prod, gcd
from pathlib import Path
import sympy as sp


def control(name,q,m=3):
    D=prod(q)-m**len(q)
    require(D>0, 'D>0')
    weights=[1 % D]
    for Q in q[:-1]:
        weights.append((Q*weights[-1]*pow(m,-1,D))%D)
    require((q[-1]*weights[-1]-m*weights[0])%D==0, '(q[-1]*weights[-1]-m*weights[0])%D==0')
    require(all((q[i]*weights[i]-m*weights[(i+1)%len(q)])%D==0
               for i in range(len(q))), 'all((q[i]*weights[i]-m*weights[(i+1)%len(q)])%D==0 for i in range(len(q)))')
    u=sum(weights)%D
    # Full complex character sum reduced exactly at a primitive Dth root.
    z=sp.Symbol('z')
    characteristic=sp.Poly(sp.cyclotomic_poly(D,z),z)
    p=sp.Poly(sum(z**((u*k)%D) for k in range(D)),z)
    trace=sp.rem(p,characteristic).as_expr()
    require(trace.is_Integer, 'trace.is_Integer')
    # Independent calibration by explicit translation of class labels.
    literal=sum((j+u)%D==j for j in range(D))
    require(int(trace)==literal, 'int(trace)==literal')
    return {'name':name,'D':D,'weights':weights,'unit_class':u,
            'unit_order':D//gcd(u,D),'character_trace':int(trace),
            'literal_trace':literal}


def main():
    data={'controls':[control(*f) for f in [
        ('terminal',[4],3),('rat_19_5',[2,2,8],3),('rat_5_7',[2,8],3),
        ('plus5_13',[2,2,32],5),('plus5_17',[2,8,8],5),
        ('threshold10',[2,2,2,2,4,4,2,4,10],3)]]}
    D,q=125,5
    z=sp.Symbol('z')
    phi=sp.Poly(sp.cyclotomic_poly(D,z),z)
    sets=[[j*D//q+b for j in range(q)] for b in (0,1)]
    rows=[]
    for residues in sets:
        moments=[]
        for k in range(1,q):
            remainder=sp.rem(sp.Poly(sum(z**((k*x)%D) for x in residues),z),phi)
            require(remainder.is_zero, 'remainder.is_zero')
            moments.append(str(remainder.as_expr()))
        rows.append({'residues':residues,'zero_multiplicity':residues.count(0),
                     'moments_1_to_4':moments,
                     'Fejer_majorant_sum_K5':'1'})
    require(rows[0]['zero_multiplicity']!=rows[1]['zero_multiplicity'], "rows[0]['zero_multiplicity']!=rows[1]['zero_multiplicity']")
    data['low_frequency_ambiguity']={'D':D,'M':q,'rows':rows}
    (Path(__file__).resolve().parents[1] / 'output' / 'signed_trace.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))


if __name__=='__main__':
    main()
