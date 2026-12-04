"""Full source, channel transport, and unchanged compressed-shadow replay."""

from common import ASSETS, LOCAL_WORD, OUTPUT, require
import json
import math
import os
import sys
from pathlib import Path

from guarded_orbit import orbit, vp
from source import source, norm_num

sys.set_int_max_str_digits(0)
ROOT = OUTPUT
print('pid',os.getpid(),flush=True)
w=json.loads((ASSETS/'near_critical_word.json').read_text())
D,ns,ls=source(w)
best=None; witness=None; direct=0; transitions=0
for i,N in enumerate(ns):
    for c in (-1,1):
        B=N-c*D
        if not B:continue
        H=norm_num(B,even=True)
        if H<D:direct+=1
        if best is None or H<best:best,witness=H,(ls[i],c)
for i,e in enumerate(w):
    if e in (1,2):
        c=-1 if e==1 else 1
        before=norm_num(ns[i]-c*D,even=True)
        after=norm_num(ns[(i+1)%len(w)]-c*D,even=True)
        require((before==after), 'guarded_source_checks: 29')
        transitions+=1
out=dict(near_critical=dict(shifts_checked=2*len(ns),direct_norm_below_one=direct,
                   minimum=best/D,witness=witness,homogeneous_transitions=transitions))
print(out,flush=True)
(ROOT/'guarded_source_checks.json').write_text(json.dumps(out,indent=2))

# Complete original denominator, no expansion into millions of coordinates.
n,t=2119641,360180
K,A=2*n,3*n+t
pow2=1<<t
D=(1<<A)-3**K
require((D>20*(pow2-1)>0), 'guarded_source_checks: 41')
s=vp(pow2-1,3); b=3*n-2
H=5*(pow2-1)//(3**s)
scale=(1<<(b-1))*3**s
V=2*H
h=D%V
if 2*h>V:h-=V
require((h%2 and 0<abs(h)<=H<D), 'guarded_source_checks: 48')
z,rem=divmod(h-D,V)
require((rem==0), 'guarded_source_checks: 50')
qnum=(1<<b)*3**s*H-D
Fnum=scale*D+z*(qnum+D)
require((Fnum==scale*h and Fnum), 'guarded_source_checks: 53')
require((norm_num(Fnum,even=True)<D), 'guarded_source_checks: 54')
mass_bound=5*scale+6*abs(z)
out['compressed_shadow']=dict(n=n,t=t,K=K,A=A,D_bits=D.bit_length(),
        qplus_v2=b,qplus_v3=s,H_bits=H.bit_length(),first_j=0,
        centered_residue_bits=abs(h).bit_length(),guarded_coefficient_bits=abs(z).bit_length(),
        mass_bound_bits=mass_bound.bit_length(),
        exact_norm_inequality=True,conductor_bound=True)
(ROOT/'guarded_source_checks.json').write_text(json.dumps(out,indent=2))
print('compressed_shadow',out['compressed_shadow'],flush=True)
