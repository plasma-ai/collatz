"""Separate language and literal-control checks for the paired constructions."""
from itertools import product
from pathlib import Path
from profile_locations import ROOT, OUTPUT
import json
from fragment_order import TRANS,actual
from paired_excursions import need

def language_direct(w):
    if any(w[i:i+3]==[1,1,1] for i in range(len(w)-2)):return False
    i=0
    while i<len(w):
        if w[i]==1:i+=1;continue
        j=i
        while j<len(w) and w[j]==2:j+=1
        if i>0 and j<len(w) and (j-i)%2:return False
        i=j
    return True

def language_states(w):
    states=set(range(4))
    for e in w:states={TRANS[s][e] for s in states if e in TRANS[s]}
    return bool(states)

def accelerated(x,K):
    w=[];xs=[x]
    for _ in range(K):
        v=3*x+1;e=0
        while v%2==0:v//=2;e+=1
        w.append(e);x=v;xs.append(x)
    return w,xs

def main():
    checked=0
    for K in range(1,17):
        for tup in product([1,2],repeat=K):
            w=list(tup)
            need(language_direct(w)==language_states(w),'independent paired-fragment language')
            checked+=1
    x,y=13659610284033,13659610284059
    a,ap=accelerated(x,27);b,bp=accelerated(y,27)
    need(sum(a)==sum(b)==43 and ap[-1]==11841926815151 and bp[-1]==11841926815129,
         'held binary ordinary reversal replay')
    need(not(language_direct(a) and language_direct(b)),
         'known unrestricted binary counterexample is outside paired-fragment pair')
    # Genuine integer paired-boundary inputs kill unpriced cross-count order.
    aa=[1,1,2,2];bb=[2,2]
    aaa,bbb=actual(aa,199),actual(bb,289)
    need(aaa[-1]==253>163==bbb[-1] and 199<289 and 199%9==289%9==1,
         'mixed-clock union order fails on actual paired boundaries')
    # The larger forcing has a real two-lap split, unlike unit forcing.
    u=3;seen=[]
    for _ in range(2):seen.append(u);u=(3*u+7*(u%2))//4
    need(seen==[3,4] and u==3,'forcing-seven split two-cycle')
    target=[5,11]
    need((3*target[0]+7)//2==target[1] and (3*target[1]+7)//8==target[0],
         'forcing-seven literal target')
    out=dict(language_exhaustive_checks=checked,binary_counterexample_words=[a,b],
             paired_membership=[language_direct(a),language_direct(b)],
             mixed_clock_inputs=[199,289],mixed_clock_outputs=[253,163],
             split_forcing_seven=[3,4],target_forcing_seven=target)
    (OUTPUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=2)+'\n')
    print(out)

if __name__=='__main__':main()
