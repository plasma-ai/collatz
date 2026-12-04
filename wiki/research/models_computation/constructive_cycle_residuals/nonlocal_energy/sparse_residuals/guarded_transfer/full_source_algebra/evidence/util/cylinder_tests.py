"""Exact witness against identifying all local cylinders with bottom windows."""
from fractions import Fraction as Q
import json
from pathlib import Path

from algebra_tests import require, source, check

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
w=(1,1,1,1,1,5)
D,ns,ss=source(w)
xs=[Q(n,D) for n in ns]
require(all(x>1 for x in xs), 'eligible positive rational source')
require(4*sum(w)<7*len(w), 'ordinary-source necessary slope bound')
require(xs[3]==Q(589,59) and xs[4]==Q(913,59), 'exact rotations')
v={3:28,4:-18}
value=sum(c*xs[j] for j,c in v.items())
require(value==xs[3]-9==Q(58,59) and 0<value<2, 'strict cylinder')
require(sum(v.values())%2==0 and sum(map(abs,v.values()))==46, 'literal costs')
# The exact e=1 itinerary on positive odd integers is 3 mod 4.
for a in range(1,64,2):
    admissible=(3*a+1)%4==2
    require(admissible==(a%4==3), 'itinerary class')
    if admissible:
        b=(3*a+1)//2
        require(28*a-18*b==a-9 and (a-9)%2==0, 'integer residual')
require(3<9<11, 'the cylinder is above the first itinerary integer')
record=dict(word=list(w),D=D,rotations=[str(x) for x in xs],
            local_window=[1],itinerary_integers='3+4Z',first_positive_integer=3,
            cylinder=[9,11],anchor=3,coefficients=v,residual=str(value),
            mass=46,height=28,support=2,
            corrected_scope='A fixed strict cylinder avoids the entire itinerary lattice; it need not be a bottom window. Global selection may choose local formulas.')
(HERE/'cylinder_tests.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
