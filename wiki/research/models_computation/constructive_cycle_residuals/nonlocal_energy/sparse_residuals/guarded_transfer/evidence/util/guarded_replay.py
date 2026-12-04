"""Unfiltered author replay of the guarded band and two literal vectors."""

from common import ASSETS, LOCAL_WORD, OUTPUT, require
import json
import os
import sys
import time
from pathlib import Path
from replay_integer import build

sys.set_int_max_str_digits(0)
ROOT = OUTPUT
print('pid',os.getpid(),flush=True)
started=time.monotonic()
D,ns,ls=build(json.loads((ASSETS/'near_critical_word.json').read_text()))
counts=[0]*138
hit=[]
minimum=None
for N,label in zip(ns,ls):
    for shift in (-1,1):
        a=abs(N-shift*D)
        require((a), 'press_replay: 20')
        while a%2==0:a//=2
        while a%3==0:a//=3
        if minimum is None or a<minimum:minimum=a
        mod=2*a
        h=D%mod
        if 2*h>mod:h-=mod
        for j in range(138):
            if abs(h)<D:
                counts[j]+=1;hit.append((label,shift,j))
            r=h%3
            if r:
                # One of +/-mod clears the remainder. No height prefilter.
                h=(h+mod if (h+mod)%3==0 else h-mod)//3
            else:h//=3
        require((h%2), 'press_replay: 35')
require((all(v==0 for v in counts[:137]) and counts[137]==1), 'press_replay: 36')
require((hit==[('q164',-1,137)]), 'press_replay: 37')
require((minimum>D), 'press_replay: 38')
values={label:N for label,N in zip(ls,ns)}
certificates=[]
for filename in ('local_division.json','guarded_short.json'):
    data=json.loads((ROOT/filename).read_text())
    if 'literal' in data:data=data['literal']
    require((int(data['original_D'])==D), 'press_replay: 44')
    for key,target in (('odd_terms','odd_numerator'),('literal_terms','even_numerator')):
        terms=[(int(c),label) for c,label in data[key]]
        value=sum(c*values[label] for c,label in terms)
        require((value==int(data[target])), 'press_replay: 48')
        require((0<value<D), 'press_replay: 49')
        if key=='literal_terms':require((sum(c for c,_ in terms)%2==0), 'press_replay: 50')
    certificates.append(dict(file=filename,support=len(data['literal_terms']),
                             mass_bits=int(data['literal_cost']['mass']).bit_length(),
                             value=int(data['even_numerator'])/D))
orbits=[]
for mod in (26,146):
    h=5; seq=[]
    while h not in seq:
        seq.append(h)
        r=h%3
        h=((h+mod if (h+mod)%3==0 else h-mod)//3) if r else h//3
    require((h==5 and min(map(abs,seq))==5), 'press_replay: 61')
    orbits.append(dict(modulus=mod,orbit=seq))
out=dict(channels=2*len(ns),depths=138,first_band_depth=137,hit=hit,
         minimum_shift_norm=minimum/D,certificates=certificates,
         point_counterexample_orbits=orbits,seconds=time.monotonic()-started)
(ROOT/'guarded_replay.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out),flush=True)
