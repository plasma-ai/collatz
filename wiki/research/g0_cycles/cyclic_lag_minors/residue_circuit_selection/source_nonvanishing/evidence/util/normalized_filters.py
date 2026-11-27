"""Pay the falling-factorial index under literal homogeneous clearing."""
from nonvanishing_paths import OUTPUT, ROOT, SUPPORT
from checks import require
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
import sys

HERE=OUTPUT
UTIL=SUPPORT
sys.path.insert(0,str(UTIL))
import circuit_paths
circuit_paths.OUTPUT=HERE
from audit import ASSET
from native_circuits import from_bits,norm
from residue_circuits import shortcut


def homogeneous(x,c,nodes,Q):
    value=F(1)
    for n in nodes:
        value*=x-c*n
    return value/(Q**len(nodes)*factorial(len(nodes)))


nodes=[1,3,5,7,9]
unit=homogeneous(F(19,5),1,nodes,2)
cleared=homogeneous(F(19),5,nodes,2)
require((cleared == 5**5*unit == F(-182,5)), 'normalized_filters: cleared == 5**5*unit == F(-182,5)')
require(((5*cleared).denominator==1), 'normalized_filters: (5*cleared).denominator==1')

data=json.loads(ASSET.read_text())
controls=[(name,shortcut(w),mu,c) for name,w,mu,c in data['sources'] if len(w)<=10]
controls += [('interleaving '+str(i+1),list(map(int,bits)),3,1)
    for i,bits in enumerate(data['controls']['short_interleaved_words'])]
r=data['controls']['high_control']
controls += [('offset 5077565',list(map(int,r['word'])),3,r['c'])]
rows=[]
for name,bits,mu,c in controls:
    xs,forcing=from_bits(bits,mu,c)
    n=xs[0]
    require((isinstance(n,int)), 'normalized_filters: isinstance(n,int)')
    R,Q=4,16
    a,b=1,0
    for j in range(R):
        if bits[j%len(bits)]:
            a,b=mu*a,mu*b+forcing*2**j
    residue=-b*pow(a,-1,Q)%Q
    require((n%Q==residue), 'normalized_filters: n%Q==residue')
    roots=[n-Q,n,n+Q]
    value=homogeneous(F(n),1,roots,Q)
    require((value==0), 'normalized_filters: value==0')
    check=homogeneous(F(n+2*Q),1,roots,Q)
    require((check==1 and norm(check,mu)>=1), 'normalized_filters: check==1 and norm(check,mu)>=1')
    rows.append({'name':name,'mu':mu,'native_forcing':forcing,
        'residue':residue,'root':n,'filter_value':'0',
        'ordinary_nonzero_test':str(check)})
require((len(rows)==31 and rows[-1]['native_forcing']==5077565), "normalized_filters: len(rows)==31 and rows[-1]['native_forcing']==5077565")
out={'degree_five_index_loss':{'Q':2,'nodes':nodes,'degree':5,
    'denominator':2**5*factorial(5),'unit_value':str(unit),
    'literal_cleared_value':str(cleared),'extra_index':5},'controls':rows}
(HERE/'normalized_filters.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: degree-five clearing retains a denominator 5; all31 native zero filters keep their actual ordinary roots.')
