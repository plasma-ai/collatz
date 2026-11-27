"""Non-power-of-two and exact-timing checks for the controlled-source test."""
import controlled_sources as C
import evaluated_image_residual as E
from pathlib import Path
import json

P=C.P


def timing():
    depths=[];starts=[];time=0
    for i in range(1,150):
        d=i+3
        starts.append(time)
        depths += list(range(d,0,-1))+[0]
        time += d+1
    scores=[3*d-2*j for j,d in enumerate(depths)]
    # The finite end is discarded: every other stage has its exact next
    # maximum visible and all subsequent stage-start scores strictly drop.
    for i in range(1,148):
        d=i+3;start=starts[i-1]
        cutoff=(2*d-1)//5
        for r in range(d+1):
            j=start+r
            pd=scores[j] == max(scores[j:])
            P.check(pd == (r<=cutoff),'exact whole-future pd criterion')
            if pd:
                P.check(5*depths[j]>=3*d+1,'all late pd depths tend to infinity')
    return dict(kind='timing',stages=147,formula='r <= floor((2D-1)/5)')
