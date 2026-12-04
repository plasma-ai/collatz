"""High-letter first tests for the full-word collision grammar."""
from itertools import product
from math import gcd
import json
from global_block_probe import HERE, decode_unsigned, need, numerator, signed_num


def run():
    records=[]
    for H in [4,21,40,49]:
        tried=0; found=[]
        for e in range(H+1,H+5):
            for m in range(1,2*e+1):
                for length in [1,2,3]:
                    for tail in product(range(1,4),repeat=length):
                        word=[1]*m+[e]+list(tail)
                        n,b=len(word),sum(word)
                        X,Y=1 << b,3**n
                        P=numerator(word)
                        for k in [2,14]:
                            tried+=1
                            partner=decode_unsigned(P+k*(X-Y),n,b)
                            if partner is None:
                                continue
                            need(numerator(partner)-P==k*(X-Y),'high-letter identity')
                            found.append(dict(H=H,e=e,m=m,tail=tail,k=k,
                                left=word,right=partner,clocks=[n,b],
                                signed_gain=1 if X>Y else -1))
        records.append(dict(H=H,tested=tried,found=len(found),examples=found[:4]))
        (HERE/f'high_generators_H{H}.json').write_text(json.dumps(found,indent=2)+'\n')
        print(json.dumps(records[-1]),flush=True)
    (HERE/'high_generator_probe.json').write_text(json.dumps(records,indent=2)+'\n')


def neutrality():
    """Test the specific fixed-residue repair on regenerated word witnesses."""
    out=[]
    for H in [4,21,40,49]:
        values=[]
        for z in json.loads((HERE/f'high_generators_H{H}.json').read_text()):
            if z['k']!=2:continue
            a,b=z['left'],z['right']
            U,V=1 << sum(a),3**len(a)
            need(numerator(b)-numerator(a)==2*(U-V),'exact high generator words')
            need(a[z['m']]>H,'the flagged letter exceeds the tested height')
            q=gcd(7*(U-V)+numerator(a),7*(U+V)-signed_num(a,{z['m']}))
            while q%2==0:q//=2
            while q%3==0:q//=3
            values.append(q)
        out.append(dict(H=H,generators=len(values),neutral_moduli=sorted(set(values))))
    (HERE/'high_generator_neutrality.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    run()
    neutrality()
