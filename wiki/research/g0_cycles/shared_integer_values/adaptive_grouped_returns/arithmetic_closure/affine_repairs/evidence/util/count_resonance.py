"""Complete necessary count test for denominator-retaining shorter decoders."""
import json
from pathlib import Path
from defect_surgery import ROOT, physical, need


def count_pairs(q, original_k):
    powers={}
    x=1%q
    for s in range(1,4*original_k):
        x=2*x%q
        powers.setdefault(x,[]).append(s)
    pairs=[]
    y=1%q
    for r in range(1,2*original_k):
        y=3*y%q
        for s in powers.get(y,[]):
            if r<s<2*r:
                pairs.append((r,s))
    return pairs


words=json.loads((ROOT/'assets/words.json').read_text())
out={}
for name in ('coprime_contents_61','sparse_certificates_179'):
    row=physical(words[name])
    q,k=int(row['q']),row['k']
    pairs=count_pairs(q,k)
    need((k,row['e']) in pairs,'original half counts retain the denominator')
    for r,s in pairs:
        need((2**s-3**r)%q==0,'exact determinant divisibility')
    out[name]=dict(k=k,e=row['e'],q_bits=q.bit_length(),pairs=pairs,
                   r_range=[1,2*k-1],s_restriction='r<s<2r')
    print(name,'all shorter denominator-retaining count pairs',pairs)
for k in range(2,8):
    need(count_pairs(1,k)==[(r,s) for r in range(1,2*k) for s in range(r+1,2*r)],
         'q=1 imposes no count restriction')
(Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=2)+'\n')
print('integer-denominator controls leave every tested count pair allowed')
