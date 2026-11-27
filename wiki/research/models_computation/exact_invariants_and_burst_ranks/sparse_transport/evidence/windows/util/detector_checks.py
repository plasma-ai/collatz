"""Check saved carry and residue certificates without running a selector."""
from pathlib import Path
import json
from math import gcd
from functools import reduce

ROOT=Path(__file__).resolve().parents[1]/"assets"
A,B,d=3**40,2**63,3**19
M=A-B;c0=8*d+2**33
from common import need

def val(x):
    x=abs(x)
    return (x&-x).bit_length()-1 if x else None
def contact(bits,w,c):
    need(all(sum(c[i]*bits[i+j] for i in range(len(c)))==0 for j in range(w)), 'window identity')
def carry(bits,w,c,u):
    tail=[sum(c[i]*bits[i+w+j] for i in range(len(c))) for j in range(u)]
    T=0
    for j,bj in enumerate(tail):T=A*T+B**j*bj
    return tail,T

boundary=json.loads((ROOT/'boundary.json').read_text())
for item in boundary.values():
    cc=item['selected']
    if cc is None:continue
    c=cc['coefficients'];bits=item['prefix'];w=item['w']
    contact(bits,w,c)
    tail,T=carry(bits,w,c,cc['lookahead'])
    need(tail==cc['residuals'] and T==int(cc['carry']),'stored carry')
    need(val(T)==cc['s']<63*cc['lookahead'],'carry failure')
    need(sum(abs(x) for x in c)==cc['norm'],'coefficient norm')

controls=json.loads((ROOT/'controls.json').read_text())
for n in controls['native']:
    cc=n['certificate'];Z=int(n['Z']);Y0=int(n['Y0']);D=cc['D'];w=16
    need(val(Z)==63*w+cc['s'],'native exact valuation')
    need(abs(Z)*B**D<=cc['norm']*A**D*(Y0+d),'native source upper bound')
    need(B**(w+D)*2**cc['s']<=cc['norm']*A**D*(Y0+d),'negative source margin')
    need(int(n['atom_denominator'])==int(n['source']['R'])**2,'original mass denominator')
for f in controls['field']:
    need(sum(f['coefficients'])==1 and sum(map(abs,f['coefficients']))==2**f['r']-1,'field affine unit and norm')
c=controls['persistent_carry']['coefficients'];states=controls['persistent_carry']['states']
bits=controls['persistent_carry']['prefix'];w=4
contact(bits,w,c)
need(sum(c[i]*states[i] for i in range(len(c)))==0,'persistent evaluated zero')
need(all(states[i+1]==3*(states[i]-bits[i])//2 and 2*states[i+1]==3*states[i]-3*bits[i]
         for i in range(len(bits))),'infinite-rule prefix')
T=0
for j,bj in enumerate(controls['persistent_carry']['tail']):
    T=3*T+2**j*bj
    need(T%2**(j+1)==0,'integral persistent carry')
large=controls['primitive_large_norm'];c=large['coefficients']
contact(boundary['random_16']['prefix'],16,c)
need(reduce(gcd,(abs(x) for x in c),0)==1 and sum(map(abs,c))>B,'primitive above-ceiling form')
need(sum(c[i]*boundary['random_16']['prefix'][i+16] for i in range(len(c)))%B!=0,'above-ceiling detector')

affine=json.loads((ROOT/'affine.json').read_text())
need(gcd(M,c0)==1,'native congruence gcd')
for row in affine['panels'].values():
    c=row['selected']
    if c is None:continue
    contact(row['prefix'],row['w'],c)
    need(sum(c)%M!=0 and sum(map(abs,c))==row['norm'],'affine detector')
for n in affine['native']:
    if n['certificate'] is None:continue
    row=n['certificate'];Z=int(n['Z'])
    need(Z%B**16==0 and Z%M==c0*row['sum']%M!=0,'native affine form')
for row in affine['stationary_obstruction']:
    p=row['w']
    need(all(sum(row['prefix'][i:i+p])==p-1 for i in range(row['N'])),'constant weight reason')

for item in json.loads((ROOT/'native_constant_control.json').read_text()):
    cc=item['affine'];c=cc['coefficients'];w=item['w'];D=cc['D'];Z=int(cc['Z'])
    contact(item['prefix'],w,c)
    need(Z%B**w==0 and Z%M==(c0*sum(c))%M!=0,'same-native-constants form')
    need(B**(w+D)<=cc['norm']*A**D*int(item['source_cap']),'paid larger alphabet margin')

print('Saved carry, affine, persistent-carry and same-constant controls passed.')
