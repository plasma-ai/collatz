"""Full original bank and same-source coefficient-two scope witness."""

from pathlib import Path
import sys
REPO = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
BANK = REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'assets'
sys.path.insert(0, str(REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'util'))
D = Path(__file__).resolve().parents[1] / 'assets'
O = Path(__file__).resolve().parents[1] / 'output'
O.mkdir(exist_ok=True)

import json, math
from guarded import *
def main():
    product=product_check()
    record=json.loads(INPUT.read_text())[0]
    sources,targets,live,counts,pruning=input_check(record)
    print('PASS: ordinary rows, all four prefixes, complete product, independent pruning',flush=True)
    cert=json.loads((D/'original_dual.json').read_text())
    require(cert['kind']=='dual' and cert['columns']==16392 and cert['label']==record['label'],'certificate scope')
    weights={}
    for r in cert['rows']:
        i=r['row'];w=int(r['weight'])
        require(i in live and i not in weights and w>0 and str(w)==str(r['weight']),'positive unique retained weight')
        require(r['source']==sources[i] and r['target']==targets[i],'original row identity')
        weights[i]=w
    require(bool(weights),'nonempty dual')
    require(sum(weights.values())==int(cert['normalization']),'exact rational normalization')
    require(math.gcd(*weights.values())==1,'primitive integer certificate')
    endpoint_weights={}
    for i,w in weights.items():
        endpoint_weights[sources[i]]=endpoint_weights.get(sources[i],0)+w
        endpoint_weights[targets[i]]=endpoint_weights.get(targets[i],0)-w
    residual=[0]*16392
    endpoints=[(n,w) for n,w in endpoint_weights.items() if w]
    for k,(n,w) in enumerate(endpoints):
        offset=8196*int(n%128==127)
        for j,f in enumerate(local_bank(n)):
            residual[offset+j]+=w*f
        if (k+1)%50==0:print(f'checked {k+1}/{len(endpoints)} signed endpoints',flush=True)
    maximum=max(residual)
    require(maximum<=0,'exact nonpositive weighted drop in every original bank column')
    support_prefixes={B:sum(sources[i]%16384==B for i in weights) for B,R,C,t in PREFIXES}
    report={'decision':'INFEASIBLE','core_rows':len(live),'bank_columns':len(residual),'positive_support':len(weights),'zero_weight_core_rows':len(live)-len(weights),'integer_weight_sum':str(sum(weights.values())),'largest_weighted_residual':str(maximum),'strictly_negative_columns':sum(x<0 for x in residual),'zero_columns':sum(x==0 for x in residual),'minimum_weighted_residual':str(min(residual)),'all_input_prefix_counts':counts,'support_prefix_counts':support_prefixes,'product':product,'pruning':pruning}
    print(json.dumps(report,indent=2),flush=True)
    print('PASS: exact sparse positive dual excludes nonnegative scalar readouts and finite lexicographic tuples in this bank',flush=True)
    if True:
        scope=json.loads((D/'original_escape.json').read_text())
        require(scope['kind']=='scope_witness','scope witness kind')
        channel=scope['context'];output=scope['output'];maps=scope['maps']
        require(channel in (0,1) and output in (0,1),'scope readout')
        require(len(maps)==2 and all(len(m)==6 for m in maps),'scope map dimensions')
        require(all(type(c) is int and c in (0,1,2) for m in maps for c in m),'scope coefficient bounds')
        require(sum(c==2 for m in maps for c in m)==1,'exactly one coefficient two')
        def extra(n):
            if int(n%128==127)!=channel:return 0
            x,y=1,0;tail=n//128
            while tail:
                tail,bit=divmod(tail,2);a,b,c,d,e,f=maps[bit]
                x,y=a*x+b*y+e,c*x+d*y+f
            return (x,y)[output]
        drops={i:extra(sources[i])-extra(targets[i]) for i in live}
        pairing=sum(w*drops[i] for i,w in weights.items())
        require(pairing>0 and pairing==int(scope['integer_dual_pairing']),'scope witness exact positive dual pairing')
        require(int(scope['dual_normalization'])==sum(weights.values()),'scope normalization')
        require(min(drops.values())==scope['core_minimum_drop']<0,'scope witness is not a finite payer')
        for word,predicate in [('negative',lambda d:d<0),('positive',lambda d:d>0),('zero',lambda d:d==0)]:
            require(sum(predicate(d) for d in drops.values())==scope[word+'_core_rows'],'scope original-row signs')
        i,n,y=scope['negative_example']
        require(i in live and n==sources[i] and y==targets[i] and drops[i]==scope['core_minimum_drop'],'scope negative literal edge')
        print('PASS: coefficient-two scope witness escapes this dual, with 122 negative, 127 positive and 82 zero core drops',flush=True)

if __name__=='__main__':main()
