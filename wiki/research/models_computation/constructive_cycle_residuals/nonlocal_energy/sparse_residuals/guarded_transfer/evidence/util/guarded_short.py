"""Exact first band visit over all +/-1 coordinate channels, with a height filter."""

from common import ASSETS, LOCAL_WORD, OUTPUT, require
import bisect
import json
import os
import sys
from pathlib import Path
from guarded_orbit import centered, vp
from source import source, norm_num
from balanced import add,cost,dot
from guarded_orbit import native_unit
from local_division import coordinate_result

sys.set_int_max_str_digits(0)
ROOT = OUTPUT
print('pid',os.getpid(),flush=True)
w=json.loads((ASSETS/'near_critical_word.json').read_text())
D,ns,ls=source(w)
u=native_unit(w,3,1)
pending=[]
powers=[3**j for j in range(1025)]
for i,N in enumerate(ns):
    for c in (-1,1):
        B=N-c*D
        if not B:continue
        b,s=vp(B,2),vp(B,3)
        scale=2**(b-1)*3**s
        V=B//scale
        M=abs(V)
        h=centered(D,M)
        require((abs(h)>=D), 'guarded_short: 30')
        first=bisect.bisect_right(powers,(M-D)//D)
        require((first>=1), 'guarded_short: 32')
        pending.append([first,i,c,b,s,scale,V,M,h])
pending.sort(key=lambda z:z[0])
counts=[]; best=None; states=[]; cursor=0
for j in range(1,1025):
    while cursor<len(pending) and pending[cursor][0]<=j:
        first,i,c,b,s,scale,V,M,_=pending[cursor]
        modulus=powers[j-1]
        k=-D*pow(M,-1,modulus)%modulus
        h=centered((D+k*M)//modulus,M)
        require(((h*modulus-D)%M==0), 'guarded_short: 42')
        states.append([i,c,b,s,scale,V,M,h])
        cursor+=1
    found=[]
    for z in states:
        i,c,b,s,scale,V,M,h=z
        digit=(-h*pow(M,-1,3))%3
        if digit==2:digit=-1
        h=(h+digit*M)//3
        z[-1]=h
        if abs(h)<D:
            t=(3**j*h-D)//V
            require((t*V+D==3**j*h), 'guarded_short: 54')
            v=add((scale-c*t,u),(t,{i:1}))
            N=dot(v,ns)
            require((N and norm_num(N,even=True)<D), 'guarded_short: 57')
            r=dict(label=ls[i],shift=c,b=b,s=s,scale=str(scale),j=j,t=str(t),
                   norm=norm_num(N,even=True)/D,cost={k:str(a) for k,a in cost(v).items()})
            found.append(r)
    counts.append(dict(j=j,active_channels=len(states),successful_channels=len(found)))
    if found:
        best=min(found,key=lambda r:int(r['cost']['mass']))
        print('first_depth',j,'channels',len(found),'best',best,flush=True)
        break
require((best), 'guarded_short: 66')
literal=coordinate_result(w,best)
out=dict(channels=len(pending),depth_counts=counts,selected=best,literal=literal)
(ROOT/'guarded_short.json').write_text(json.dumps(out,indent=2))
print('literal',{k:v for k,v in literal.items() if k in (
    'indices','backward_length','backward_weight','forward_length','forward_weight',
    'b','j','odd_image','even_image','literal_mass_bits','literal_cost')},flush=True)
