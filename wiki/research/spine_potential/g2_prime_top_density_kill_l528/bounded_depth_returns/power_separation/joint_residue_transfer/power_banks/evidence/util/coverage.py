"""First tests of extending the positive-centre bank to unrestricted returns.

Finite ordinary histories are diagnostics, not divergent-orbit counterexamples.
"""

from util.checking import need
from fractions import Fraction as F
from pathlib import Path
import json




def v2(z):
    return (z&-z).bit_length()-1


def block(z,d,e,p=3):
    zz=F(z)
    for _ in range(d): zz*=F(p,2)
    for _ in range(e): zz=(zz+1)/2
    direct=F(p**d,2**(d+e))*z+1-F(1,2**e)
    need(zz==direct,'general complete-run identity')
    return zz


def main():
    centres=[]
    for p in (3,5):
        for d,e in ((1,1),(2,1),(3,1),(4,1),(2,2),(1,2)):
            A=F(p**d,2**(d+e))
            b=1-F(1,2**e)
            c=b/(A-1)
            for z in (2,4,8,12):
                need(block(z,d,e,p)+c==A*(z+c),'general run centre')
            centres.append(dict(p=p,d=d,e=e,multiplier=str(A),centre=str(c)))
    need(block(2,1,1)==2,'positive Collatz fixed return at depth one')
    # The retained twelve-depth-four ordinary witness.
    z=7623399336584049392
    initial=z
    depths=[]
    anchors=[]
    for _ in range(12):
        need(v2(z)==4,'literal depth-four departure')
        anchors.append(len(depths))
        for _ in range(4):
            depths.append(v2(z))
            need(z%2==0,'odd shortcut is available')
            z=3*z//2
        depths.append(v2(z))
        need(z%2==1,'even shortcut is available')
        z=(z+1)//2
    depths.append(v2(z))
    need(depths[-1]==2,'terminal depth-two guard')
    for t in anchors:
        need(depths[t]>depths[t+1],'anchor depth drops')
        for j in range(t+1,len(depths)):
            need(3*depths[j]-2*(j-t)<=3*depths[t],'finite pd cone')
    return dict(centres=centres,
                depth_one=dict(z=2,return_value=2,centre=-2,
                               note='This is the ordinary positive 3x+1 cycle, not a divergence counterexample.'),
                depth_four=dict(root=initial,time=60,odd_count=48,terminal=z,
                                terminal_depth=depths[-1],checked_pd_anchors=len(anchors),
                                note='A finite ordinary history with no P5 block; no infinite ordinary realization is inferred.'))
