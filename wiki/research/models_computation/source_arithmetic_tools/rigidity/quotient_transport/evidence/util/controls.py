"""Exact cycle and signed/positive path controls."""
from pathlib import Path
import json
from common import check
from transport import path
def run():
    fixture=json.loads((Path(__file__).resolve().parents[1]/'assets/controls.json').read_text())
    check(len(fixture['cycles'])==4,'four required cycle controls')
    for p,c,states,values in fixture['cycles']:
        check(len(states)==len(values),'cycle valuation coverage')
        for i,(x,v) in enumerate(zip(states,values)):
            y=p*x+c
            actual=(y&-y).bit_length()-1
            check(actual==v and y//2**v==states[(i+1)%len(states)],'exact odd cycle edge')
    ys,word=path(3,2,1,fixture['q2_prefix_length'])
    check(len(word)==80 and all(x>0 for x in ys),'positive q2 ordinary control')
    for p,q in ((9,8),(243,128),(2187,2048)):
        for y in fixture['signed_fixed_points']:
            e=-y
            check(q*y==p*y+(p-q)*e,'signed native fixed point survives')
