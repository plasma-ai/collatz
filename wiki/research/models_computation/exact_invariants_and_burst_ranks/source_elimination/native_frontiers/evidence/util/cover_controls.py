"""Literal controls for bounded-odd-depth dominance and the main fixture."""
import json
from itertools import product
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)
from frontier_probe import descendants,layer_at,prune,replay,need

checks=0


def check(condition,message):
    global checks
    need(condition,message);checks+=1


def legal_words(x,depth,a,c):
    rows=[(x,'')]
    for _ in range(depth):
        nxt=[]
        for y,w in rows:
            nxt.append((2*y,w+'E'))
            if (2*y-c)%a==0:
                nxt.append(((2*y-c)//a,w+'O'))
        rows=nxt
    return rows


def literal(x,w,a,c):
    for letter in w:
        if letter=='E':x*=2
        else:
            check((2*x-c)%a==0,'every retained word remains native')
            x=(2*x-c)//a
            check(x>0 and x%2==1,'ordinary positive odd predecessor')
    return x


for a,c in [(3,1),(3,-1),(5,1)]:
    for digits in range(1,5):
        for x in range(1,40):
            for j in range(1,4):
                y=x+a**digits*j
                for q,w in legal_words(y,digits,a,c):
                    xx=literal(x,w,a,c)
                    check(q-xx==2**len(w)*(y-x)//a**w.count('O'),'exact terminal difference')
                    check(0<xx<q,'ordinary cheaper continuation')


def future(x,a,c):
    seen=[]
    while x not in seen:
        check(len(seen)<1000,'control not unresolved')
        seen.append(x)
        x=(a*x+c)//2 if x%2 else x//2
    return seen

control_rows=[]
for a,c in [(3,-1),(5,1)]:
    orbit=future(5,a,c)
    low={x for q in range(1,5) for x in future(q,a,c)}
    check(not (set(orbit)&low),'control original5 has no cheaper common future')
    control_rows.append({'multiplier':a,'constant':c,'original':5,
                         'future':orbit,'all_smaller_futures':sorted(low)})

z=59273317
profile=descendants(z,25)
check(all(row['minimum']>=z for row in profile[:9]),'no inverse payer discarded before cut8')
frontier=layer_at(z,8);kept=prune(frontier,1,3)
brute=set()
for letters in product('EO',repeat=8):
    x=z
    for letter in letters:
        if letter=='E':x*=2
        elif x%3==2:x=(2*x-1)//3
        else:break
    else:brute.add(x)
check(brute==set(frontier),'independent complete 256-word frontier')
word='EEEEEEEOEOOOOOOOOOOOOOOOO'
check(len(word)==25 and replay(z,word)==15400959,'complete literal paying word')
check(15400959<z,'unchanged original price')
check(replay(z,word[:8]) not in kept,'payer crosses discarded state')
x=15400959
for _ in range(25):x=(3*x+1)//2 if x%2 else x//2
check(x==z,'independent forward common-future clock')
out={'checks':checks,'controls':control_rows,
     'source':z,'cut':8,'full_frontier_size':len(frontier),'kept_size':len(kept),
     'prefix_minima':[r['minimum'] for r in profile[:9]],
     'first_inverse_payer_clock':next(i for i,r in enumerate(profile) if r['minimum']<z),
     'payer':15400959,'word':word,'scope':'bounded-depth identities; explicit control failures; fixture prefix'}
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out),flush=True)
