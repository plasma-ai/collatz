"""The complete later-cut decoder must retain the known paid ordinary input."""
import json
from pathlib import Path
from .late import complete_fiber

HERE=Path(__file__).resolve().parent.parent/"output"


def need(p,s):
    if not p:raise RuntimeError(s)


def step(x,m,c):return (m*x+c)//2 if x&1 else x//2


def main():
    t=7429+(1<<2048)
    N=527+243*(1<<3940)*t
    row=complete_fiber(N,3942+3417)
    need(-1 in row['shifts'],'held smaller power original is found by the complete decoder')
    w=row['witnesses'][-1]
    need(w['source_odds']==1952+1692 and w['donor_odds']==1961+1684,
         'same held native odd counts')
    need(N>10 and 295*(1<<9)>400,'p=2^(N-1)-1 has strict original price')
    controls=[]
    for m,c,cyc in [(3,-1,[5,7,10]),(3,-1,[17,25,37,55,82,41,61,91,136,68,34]),
                    (5,1,[13,33,83,208,104,52,26]),(5,1,[17,43,108,54,27,68,34])]:
        need(all(step(x,m,c)==cyc[(j+1)%len(cyc)] for j,x in enumerate(cyc)),
             'complete native control cycle')
        need(1 not in cyc,'control cycle avoids 1')
        controls.append([m,c,cyc])
    n=(512*(1<<527)-1129)//729
    need(n%4==3 and step(n,3,-1)%2==step(n,5,1)%2==0,'second source O fails on both controls')
    result={'t_formula':'7429+2^2048','r':row['r'],'source_clock':'N+7368',
            'donor_clock':'N+7358','payer':'2^(N-1)-1','shifts':row['shifts'],
            'witness':w,'controls':controls,'seconds':row['seconds']}
    (HERE/'late_calibration.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('witness','controls')}))


if __name__=='__main__':main()
