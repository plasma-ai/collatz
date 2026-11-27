"""Construction-first search along explicitly prescribed legal firing orders."""
from pathlib import Path
from fractions import Fraction
import json
from stable_carries import source, require

from locations import ASSETS, OUTPUT as HERE
def checkpoint(word,xs,initial,chips,fired):
    if any(c & (c+1) for c in chips):
        return None
    hs=[(c+1).bit_length()-1 for c in chips]
    target=[e+hs[(i+1)%len(word)]-hs[i] for i,e in enumerate(word)]
    if min(target)<1:
        return None
    us=[initial*x-fired[(i-1)%len(word)] for i,x in enumerate(xs)]
    ys=[(x+u)/2**h for x,u,h in zip(xs,us,hs)]
    if ys[0]>=xs[0]:
        return None
    require(min(ys)>0,'positive checkpoint target')
    c=xs[0].denominator
    require(all((c*y).denominator==1 and int(c*y)%2 for y in ys),'native ordinary target')
    for i,e in enumerate(target):
        require(2**e*ys[(i+1)%len(word)]==3*ys[i]+1,'whole native return')
    return {'initial_load':initial,'heights':hs,'target_word':target,
            'native_target_minimum':str(c*min(ys)),
            'firing_L':fired[:],'final_chips':chips[:]}


def path(word,xs,q,mode):
    k=len(word)
    chips=[q]*k
    fired=[0]*k
    checks=0
    while True:
        if mode=='parallel':
            moves=[c//2**e for c,e in zip(chips,word)]
            if not any(moves):
                return None,checks
            for i,n in enumerate(moves):
                chips[i]-=2**word[i]*n
                chips[(i+1)%k]+=3*n
                fired[i]+=n
            checks+=1
            ans=checkpoint(word,xs,q,chips,fired)
            if ans:
                return ans,checks
        else:
            moved=False
            order=range(k) if mode=='forward' else range(k-1,-1,-1)
            for i in order:
                n=chips[i]//2**word[i]
                if not n:
                    continue
                chips[i]-=2**word[i]*n
                chips[(i+1)%k]+=3*n
                fired[i]+=n
                moved=True
                checks+=1
                ans=checkpoint(word,xs,q,chips,fired)
                if ans:
                    return ans,checks
            if not moved:
                return None,checks


def main():
    rows=json.loads((HERE/'stable_carries.json').read_text())
    results=[]
    for row in rows:
        if row['name'] not in ('one7_two10','bad40','relation40','small122','small11222'):
            continue
        word=row['word']
        _,xs=source(word)
        for mode in ('forward','reverse','parallel'):
            hits=[]
            checks=0
            for q in range(1,257):
                ans,n=path(word,xs,q,mode)
                checks+=n
                if ans:
                    hits.append(ans)
            result={'name':row['name'],'schedule':mode,'loads':[1,256],
                    'checked_checkpoints':checks,'hits':hits}
            results.append(result)
            print(json.dumps({k:v if k!='hits' else len(v) for k,v in result.items()}),flush=True)
            (HERE/'checkpoint_paths.json').write_text(json.dumps(results,indent=2)+'\n')


if __name__=='__main__':
    main()
