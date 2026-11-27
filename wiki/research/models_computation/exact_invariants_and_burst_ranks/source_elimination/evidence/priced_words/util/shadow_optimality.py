"""Exact first test of the control-shadow predecessor cost theorem."""
import json
from pathlib import Path

B = Path(__file__).resolve().parents[1] / 'output'


CHECK_COUNT = 0


def need(ok, label):
    global CHECK_COUNT
    CHECK_COUNT += 1
    if not ok:
        raise RuntimeError(label)


def greedy(r):
    if r==0:return 0,10
    if r%2:return (3*r-1)//2,7
    return 3*r//2-1,5


cap=26
depth=12
states=[(10,0,())]
rows=[]
total=0
for r in range(depth+1):
    sg,cg=greedy(r)
    need(min(s for _,s,_ in states)==sg,'least total division count')
    minimizers=[]
    for c,S,word in states:
        total+=1
        need(S>=sg,'greedy count lower bound')
        need(c*2**sg<=cg*2**S,'normalized offset upper bound')
        if S==sg:
            need(c==cg,'unique minimum endpoint')
            minimizers.append(word)
        if c not in (5,7,10):need(c>=9,'off-cycle floor')
        A=14
        source=(2**S)*(3**(A-r))-c
        baseline=(2**sg)*(3**(A-r))-cg
        need(source>=2**(S-sg)*baseline,'physical ancestor comparison')
    need(len(minimizers)==1,'unique greedy word')
    rows.append({'r':r,'states':len(states),'min_S':sg,'min_c':cg,'word':list(minimizers[0])})
    next_states=[]
    for c,S,word in states:
        if c%3==0:continue
        smin=1 if c%3==1 else 2
        for s in range(smin,cap-S+1,2):
            cp=(2**s*c+1)//3
            need(3*cp==2**s*c+1,'literal control predecessor')
            next_states.append((cp,S+s,word+(s,)))
    states=next_states

need(54**2>8*19**2,'gamma exceeds sqrt8')
need(54*9>4*19*5,'odd phase5 comparison')
need(54*9>2*19*7,'odd phase7 comparison')
need(54*9>2*19*10,'odd initial10 comparison')
for A in range(4,102,2):
    N=3*A//2-3
    for r in range(A+1):
        S,c=greedy(r)
        need(2**S*3**(A-r)-c>=2**(N+2)-5,'minimum over the whole reserve')
    need(2**(N+2)-5>2**N-1,'original rank exclusion')

(B/'shadow_optimality.json').write_text(json.dumps({'cost_cap':cap,'depth':depth,'total_states':total,'rows':rows},indent=2)+'\n')
print(json.dumps({'states':total,'depth':depth,'cost_cap':cap,'rows':rows},indent=2))
