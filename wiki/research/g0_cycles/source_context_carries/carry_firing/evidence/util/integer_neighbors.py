"""Exact integer-neighbour targets and legal, unfinished firing witnesses."""
from pathlib import Path
from fractions import Fraction
from itertools import product
import json
from stable_carries import source, rotate_min, require

from locations import ASSETS, OUTPUT as HERE
def trajectory(start,forcing,k,multiplier=3,max_mass=None):
    state=start
    states=[]
    word=[]
    mass=0
    for _ in range(k):
        require(state>0 and state%2==1,'positive odd state')
        states.append(state)
        nxt=multiplier*state+forcing
        e=(nxt & -nxt).bit_length()-1
        require(e>=1,'positive exponent')
        state=nxt>>e
        mass+=e
        word.append(e)
        if max_mass is not None and mass>max_mass:
            return None
    if state!=start:
        return None
    return word,states,mass


def neighbors(name,word):
    word,xs,d=rotate_min(list(word))
    m=xs[0]
    c=m.denominator
    hits=[]
    tested=0
    for gap in range(2,(m.numerator-1)//m.denominator+1,2):
        tested+=1
        ans=trajectory(m.numerator-c*gap,c,len(word),max_mass=sum(word))
        if ans is None or ans[2]!=sum(word):
            continue
        target,states,_=ans
        delta=0
        fs=[]
        for e,t,x,y in zip(word,target,xs,states):
            fs.append(x-Fraction(2)**delta*Fraction(y,c))
            delta+=t-e
        require(delta==0,'same total')
        hits.append({'gap':gap,'target':target,'dominated':all(f>=0 for f in fs),
                     'deficits':[str(f) for f in fs]})
    return {'name':name,'word':word,'minimum':str(m),'tested':tested,'hits':hits}


def fire_to_target(word,target,multiplier=3):
    d,xs=source(word,multiplier)
    dt,ys=source(target,multiplier)
    require(d==dt>0,'same positive determinant')
    k=len(word)
    delta=0
    offsets=[]
    deficits=[]
    for e,t,x,y in zip(word,target,xs,ys):
        offsets.append(delta)
        deficits.append(x-Fraction(2)**delta*y)
        delta+=t-e
    require(delta==0 and xs[0]>ys[0] and min(deficits)>=0,'dominated target')
    h=max(0,-min(offsets))
    while True:
        heights=[h+v for v in offsets]
        firing=[2**h*v for v in deficits]
        remaining_potential=[2**H*y-x for H,x,y in zip(heights,xs,ys)]
        if (all(v.denominator==1 for v in firing) and
                all(u>1+(multiplier-1)*x for u,x in zip(remaining_potential,xs))):
            break
        h+=1
        require(h<10000,'height search')
    # L variables are cyclically shifted from M variables.
    remaining=[int(firing[(i+1)%k]) for i in range(k)]
    original=remaining[:]
    chips=[2**h-1]*k
    fired=[0]*k
    while any(remaining):
        moves=[i for i,e in enumerate(word) if remaining[i] and chips[i]>=2**e]
        require(moves,'legal partial firing schedule')
        i=moves[0]
        chips[i]-=2**word[i]
        chips[(i+1)%k]+=multiplier
        remaining[i]-=1
        fired[i]+=1
    require(chips==[2**H-1 for H in heights],'Mersenne output')
    require(fired==original,'exact firing vector')
    return {'multiplier':multiplier,'source_word':word,'target_word':target,
            'source_states':[str(x) for x in xs],'target_states':[str(y) for y in ys],
            'height':h,'profile':heights,'firing_M':[int(v) for v in firing],
            'legal_firings':sum(fired),'final_chips':chips}


def main():
    rows=json.loads((HERE/'stable_carries.json').read_text())
    outputs=[]
    for row in rows:
        if row['K']>400:
            continue
        out=neighbors(row['name'],row['word'])
        outputs.append(out)
        print(json.dumps({k:v for k,v in out.items() if k!='word'}),flush=True)
    small=[]
    tested_words=set()
    for k in range(2,13):
        for word in product((1,2),repeat=k):
            if 2**sum(word)<=3**k:
                continue
            w,_,_=rotate_min(list(word))
            w=tuple(w)
            if w in tested_words:
                continue
            tested_words.add(w)
            out=neighbors('small',w)
            if out['hits']:
                small.append(out)
    control=fire_to_target([1,3,3],[1,1,5],5)
    witnesses=[]
    for out in small:
        for hit in out['hits']:
            if hit['dominated']:
                witnesses.append(fire_to_target(out['word'],hit['target']))
                break
        if len(witnesses)>=3:
            break
    result={'guard_neighbours':outputs,'small_domain':'all binary source words K2..12, D>0, minimum anchored',
            'small_source_count':len(tested_words),'small_hits':small,
            'native_five_control':control,'three_witnesses':witnesses}
    (HERE/'integer_neighbors.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'small_source_count':len(tested_words),'small_hit_sources':len(small),
                      'constructed_three_witnesses':len(witnesses),'native_five_control':control}),flush=True)


if __name__=='__main__':
    main()
