"""Independent literal rows and the entire bounded denominator-13 graph."""
from fractions import Fraction as Q
from pathlib import Path
import json
from first_tests import SOURCES, KNOWN, bits, rank, orbit, point, primitive, require, json_ready, carry
from weighted_returns import edge, inverse_check, bounded_return
from convolution import literal

OUT=Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
data=json.loads((OUT/'source_selector_all_controls.json').read_text())[-1]
require(data['width']==9 and len(data['accepted'])==1,'unique first source-selected rule')
cert=data['accepted'][0]
table=cert['table']

def apply(w):
    return tuple(table.get(''.join(str(w[(i+j)%len(w)]) for j in range(9)),w[i]) for i in range(len(w)))

for name,w,m,d in SOURCES:
    if name=='prime186793_native':
        continue
    tape=bits(w)
    require(apply(tape)==tape,'pointwise identity on '+name)
    require(orbit(tape,m,d)==orbit(apply(tape),m,d),'every native control row')
for tape in KNOWN:
    require(apply(tape)==tape,'constant and negative controls')

w=(1,)*12+(2,3,7)
u=bits(w)
v=apply(u)
X=literal(w)
require(len(primitive(u))==24 and sum(u)==15,'actual original primitive period')
require(primitive(v)==(1,1,1,1,1,0,0,0),'actual target primitive period')
require(point(v)==Q(211,13),'literal coded anchor')
coefficient=Q(14455403,211*186793)
require(coefficient*point(v)==X[0],'decorated inverse anchor')
recovered=[coefficient*point(v)]
for e in w:
    x,actual_e=edge(recovered[-1])
    require(actual_e==e,'entire inverse source has its actual valuations')
    recovered.append(x)
require(tuple(recovered[:-1])==X and recovered[-1]==X[0],'entire source inverse and closure')

weights=json.loads((OUT/'complete_prime_weights.json').read_text())
expected={tuple(r['canonical_numerators']) for r in weights['outputs']}
bound=int(13*max(X))
graph={n:int(edge(Q(n),3,13)[0]) for n in range(1,bound+1,2)}
done=set()
cycles=set()
for n in graph:
    values=[]
    loc={}
    while n in graph and n not in done and n not in loc:
        loc[n]=len(values)
        values.append(n)
        n=graph[n]
    if n in loc:
        cyc=tuple(values[loc[n]:])
        cyc=min(cyc[i:]+cyc[:i] for i in range(len(cyc)))
        cycles.add(cyc)
    done.update(values)
nonconstant={c for c in cycles if len(c)>1}
require(expected<=nonconstant,'every weighted target occurs in the full bounded graph')
missing=nonconstant-expected
print('additional bounded cycles',sorted(missing),flush=True)
require({c for c in cycles if len(c)==1}=={(1,),(13,)},'exact fixed-point exclusions')

for row in weights['outputs']:
    i,j=row['pair']
    h,c=row['h'],row['weight']
    seed=(c*X[i]+(3**h-c)*X[j])/3**h
    require(seed==Q(row['seed']),'rebuild weight witness')
    reason,result=bounded_return(seed,w,X)
    require(reason=='accepted','whole literal weighted return')
    inverse_check(seed,X,w,i,j,c,3**h,result)
    require(tuple(result['target'])==tuple(map(Q,row['target'])),'target phase agreement')
    wrong=((c+1)*X[i]+(3**h-c-1)*X[j])/3**h
    require(wrong.denominator%186793==0,'changed weight fails full-p cancellation')

# Fixing all retained cycles is weaker than preserving ordinary integers.
x=169
prefix=[]
while x!=1:
    require(len(prefix)<100,'explicit ordinary trajectory reaches 1')
    prefix.append(x%2)
    x=(3*x+1)//2 if x%2 else x//2
L=len(prefix)
at=lambda i:prefix[i] if i<L else (1,0)[(i-L)%2]
out_prefix=tuple(table.get(''.join(str(at(i+j)) for j in range(9)),at(i)) for i in range(L))
ordinary_image=Q(2**L-carry(out_prefix),3**sum(out_prefix))
require(ordinary_image==Q(4591,3),'explicit ordinary nonintegrality counterexample')
z=ordinary_image
for bit in out_prefix:
    require(z.denominator%2 and z.numerator%2==bit,'literal transformed ordinary prefix parity')
    z=(3*z+1 if bit else z)/2
    require(z>0,'positive transformed ordinary prefix')
require(z==1,'literal transformed ordinary prefix reaches the fixed tail')
counterexample=dict(input=169,input_prefix=prefix,output_prefix=out_prefix,image=str(ordinary_image),tail=(1,0))
(OUT/'ordinary_rule_counterexample.json').write_text(json.dumps(json_ready(counterexample),indent=2)+'\n')

result=dict(integer_bound=bound,vertices=len(graph),cycles=sorted(cycles),
            missing_from_weighted_family=sorted(missing),
            coded_inverse_coefficient=str(coefficient),control_count=len(SOURCES)-1,
            ordinary_rule_counterexample=counterexample,
            selected_rule_width=9,weighted_parameter_count=sum(weights['counts'].values()))
(OUT/'verified.json').write_text(json.dumps(json_ready(result),indent=2)+'\n')
print(json.dumps(json_ready(result)),flush=True)
