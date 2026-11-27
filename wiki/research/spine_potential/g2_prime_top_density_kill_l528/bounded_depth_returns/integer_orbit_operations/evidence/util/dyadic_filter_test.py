"""Exact finite tests for the dyadic-coefficient integrality extension."""

from fractions import Fraction
from itertools import product
from pathlib import Path
import json

from modular_height_attack import strongly_connected
from filter_seed_checks import literal, need

BASE=Path(__file__).resolve().parents[1]
HERE=BASE/'output'
ASSETS=BASE/'assets'
P,Q=243,128
F=[-1,0,-1,0,1,1,1,1,-1]


def main():
    records=[]
    for denominator in (2,4,8,16):
        numerator=F[:]
        numerator[0]+=denominator-1
        degree=8
        adjacency=[[] for _ in range(2**degree)]
        outputs={}
        for word in product((0,1),repeat=degree+1):
            dot=sum(c*b for c,b in zip(numerator,word))
            if dot not in (0,denominator):
                continue
            start=sum(b << (degree-1-i) for i,b in enumerate(word[:-1]))
            end=((start << 1)&255)+word[-1]
            adjacency[start].append(end)
            outputs[start,end]=dot//denominator
        components=strongly_connected(adjacency)
        recurrent=[c for c in components if len(c)>1 or any(x in adjacency[x] for x in c)]
        branching=[c for c in recurrent if sum(y in c for x in c for y in adjacency[x])>len(c)]
        rho=sum(Fraction(c,denominator)*Fraction(P,Q)**i for i,c in enumerate(numerator))
        need(0<rho<Fraction(106,107), 'contracting rational polynomial')
        selected=max(recurrent,key=len)
        state=min(selected)
        path=[state]
        seen={state:0}
        while True:
            state=min(x for x in adjacency[state] if x in selected)
            path.append(state)
            if state in seen:
                start=seen[state]
                cycle=path[start:]
                break
            seen[state]=len(path)-1
        first=cycle[0]
        bits=[(first>>(7-i))&1 for i in range(8)]
        period=[x&1 for x in cycle[1:]]
        bits += period*12
        deposits=[0]
        for j,bit in enumerate(bits):
            deposits.append(P*deposits[-1]+Q**j*(-9+bit))
        modulus=Q**len(bits)
        seed=-deposits[-1]*pow(P**len(bits),-1,modulus)%modulus or modulus
        values=literal(seed,bits)
        filtered=[sum(Fraction(c,denominator)*v for c,v in zip(numerator,values[j:]))
                  for j in range(len(values)-degree)]
        digits=[sum(Fraction(c,denominator)*b for c,b in zip(numerator,bits[j:]))
                for j in range(len(bits)-degree)]
        need(all(d in (0,1) for d in digits),'binary dyadic output')
        need(all(v.denominator==1 for v in filtered[:-1]),'one future macro forces integrality')
        output=[int(v) for v in filtered[:-1]]
        need(literal(output[0],[int(d) for d in digits[:-1]])==output,'literal dyadic descendant')
        need(0<output[0]<seed,'strict dyadic source descent')
        records.append(dict(denominator=denominator,numerator=numerator,rho=str(rho),
            recurrent_sizes=sorted(map(len,recurrent)),branching_components=[sorted(c) for c in branching],
            input_word=bits,input_seed=seed,output_seed=output[0],
            final_denominator=filtered[-1].denominator))
        print(json.dumps({k:records[-1][k] for k in ('denominator','rho','recurrent_sizes','branching_components')}),flush=True)
    # A simple interval-valued contraction on the first-image language.
    graph=json.loads((ASSETS/'filter_graph.json').read_text())
    adj={int(k):v for k,v in graph['core_edges'].items()}
    states={(v,()) for v in adj}
    for _ in range(7):
        states={(nxt,word+(out,)) for at,word in states for nxt,_,out in adj[at]}
    words={w for _,w in states}
    numerator=[31,0,0,1,0,1,-1]
    rho=sum(Fraction(c,32)*Fraction(P,Q)**i for i,c in enumerate(numerator))
    image={sum(Fraction(c,32)*b for c,b in zip(numerator,w)) for w in words}
    need(0<rho<Fraction(106,107) and min(image)==0 and max(image)==1,'rational relaxed contraction')
    need(any(v not in (0,1) for v in image),'relaxation loses literal digit condition')
    result=dict(dyadic=records,interval_only=dict(numerator=numerator,denominator=32,
                rho=str(rho),output_values=list(map(str,sorted(image)))))
    (HERE/'dyadic_filter_test.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result['interval_only']),flush=True)


if __name__=='__main__':
    main()
