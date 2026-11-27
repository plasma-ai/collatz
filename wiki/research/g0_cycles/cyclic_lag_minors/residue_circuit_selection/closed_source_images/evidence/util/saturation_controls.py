"""The complete homogeneous selector retains every native ordinary control."""

from evidence_support import OUT, ASSETS, require
from fractions import Fraction as F
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import shift_saturation as ss
from interval_covers import native_controls
from parity_basis import from_bits

data=json.loads(ss.old.ASSET.read_text())
templates=json.loads((OUT / "shift_repair.json").read_text())["sources"]
out=[]
for name,bits,mu,input_c in native_controls(data):
    xs,c=from_bits(bits,mu,input_c)
    x=F(xs[0])
    for template in templates:
        L,R=template["full_common_window"]
        r,Q=ss.old.root_class(bits,L,R,mu,c)
        require(((x-r)%Q==0), 'exact obligation at line 22')
        indices={i+s for i,b in template["support"] for s in range(9)}
        rows={0:(F(1),F(0))}
        for i in range(max([0]+list(indices))):
            a,b=rows[i];bit=bits[i%len(bits)];p=mu if bit else 1
            rows[i+1]=(p*a/2,(p*b+c*bit)/2)
        for i in range(-1,min([0]+list(indices))-1,-1):
            a,b=rows[i+1];bit=bits[i%len(bits)];p=mu if bit else 1
            rows[i]=(2*a/p,(2*b-c*bit)/p)
        vectors=[]
        for s in range(9):
            a=sum(v*rows[i+s][0] for i,v in template["support"])
            b=sum(v*rows[i+s][1] for i,v in template["support"])
            vv=[a*xx+b for xx in (x,x+Q)]
            require((all(y.denominator==1 for y in vv)), 'exact obligation at line 36')
            vectors.append(tuple(int(y) for y in vv))
        basis0=ss.old.hnf2(vectors)
        if len(basis0)<2:
            result=False;index=None
        else:
            basis,I,J,powers=ss.saturate(vectors,mu)
            # The paid interval contains the actual ordinary root at t=0.
            # Every strict class-integral form must vanish there; its
            # endpoint vector is necessarily parallel to (0,1).
            v,stats=ss.second_vector(basis,(0,1),-F(1,10*Q),F(1,10*Q))
            require((v is None), 'exact obligation at line 47')
            result=False;index=str(J)
        out.append({"control":name,"mu":mu,"actual_forcing":c,"template":template["name"],
                    "rank":len(basis0),"nonnative_index":index,
                    "two_independent_strict_forms":result})
require((len(out)==155), 'exact obligation at line 52')
(OUT / "saturation_controls.json").write_text(json.dumps(out,indent=2)+"\n")
print("PASS: complete homogeneous selector on 155 native/cleared source-template pairs; primes 2,5 retained for multiplier five")
