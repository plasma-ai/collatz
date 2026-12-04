"""Exact fixed-strip counts and the elementary width-two entropy lower bound."""
from checks import require
import json
from pathlib import Path


def main():
    out=[]
    # floor(j*log2(3)) from exact powers.
    for n in (16,64,256,1024):
        cur={0:1}
        ds=[]
        old_floor=0
        for j in range(1,n+1):
            f=(3**j).bit_length()-1
            d=f-old_floor
            ds.append(d)
            cur={b:sum(v for a,v in cur.items() if a<b) for b in (f,f+1)}
            old_floor=f
        # d=1 events cannot be adjacent, apart from no special exception.
        require(all(not(a==b==1) for a,b in zip(ds,ds[1:])), 'all(not(a==b==1) for a,b in zip(ds,ds[1:]))')
        # Prefix starts at (1,1). If final d=1, the pending triangular step
        # changes total by 3/2; each earlier d=1 paired with a d=2 changes it by 3.
        d2=ds[1:].count(2)
        d1=ds[1:].count(1)
        if ds[-1]==1:
            predicted=3**d1*2**(d2-d1+1)
        else:
            predicted=2*3**d1*2**(d2-d1)
        require(sum(cur.values())==predicted, 'sum(cur.values())==predicted')
        out.append({'n':n,'ones_after_first':d1,'twos_after_first':d2,
                    'last_increment':ds[-1],'count':str(sum(cur.values()))})
    (Path(__file__).resolve().parents[1] / 'output' / 'width_two.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
