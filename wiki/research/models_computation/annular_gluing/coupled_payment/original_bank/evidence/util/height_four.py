"""Exact first countertest of extrapolating the observed height-at-most-four profile.

Enumerate every coefficient vector of l1 norm <=2 and compare their images.
Every nonzero kernel vector of norm <=4 is a difference of two such vectors.
Base 9 encodes row vectors injectively for differences with entries [-4,4].
"""
import json
import random
import runpy
import sys
from pathlib import Path
import os

HERE=Path(__file__).resolve().parent
OUT = Path(os.environ["COMPARISON_OUTPUT"])
ASSETS = HERE.parent / "assets"
old=runpy.run_path(str(HERE/'native.py'))
N=256
K=N-1
d=3*K//4
witness=json.loads((ASSETS/'height_four.json').read_text())
eps=list(map(int,witness['word']))
old['need'](len(eps)==N and set(eps)<={0,1},'literal binary witness')
columns=[sum(eps[k-j]*9**(k-d-1) for k in range(d+1,K)) for j in range(d+1)]
atoms=[(sgn*col,((j,sgn),)) for j,col in enumerate(columns) for sgn in (-1,1)]
images={0:()}
collision=None


def add(image,vec):
    global collision
    other=images.get(image)
    if other is not None and other!=vec:
        collision=(other,vec)
        return
    images[image]=vec


for value,vec in atoms:
    add(value,vec)
for i,(v,a) in enumerate(atoms):
    for w,b in atoms[i:]:
        ja,sa=a[0]
        jb,sb=b[0]
        if ja==jb:
            if sa+sb==0:
                continue
            vec=((ja,sa+sb),)
        else:
            vec=tuple(sorted((a[0],b[0])))
        add(v+w,vec)
old['need'](collision is None,'the chosen word has no height-at-most-four annihilator')
word=''.join(map(str,eps))
y=old['native_source'](word)
old['path'](y,eps)
old['need'](y==witness['source'],'retained native source')
result=dict(word=word,N=N,K=K,d=d,source=y,source_bits=y.bit_length(),
            coefficient_vectors=len(images),height_at_most_four=False)
(OUT/'height_four.json').write_text(json.dumps(result,indent=2)+'\n')
print({k:v for k,v in result.items() if k not in ('word','source')})
