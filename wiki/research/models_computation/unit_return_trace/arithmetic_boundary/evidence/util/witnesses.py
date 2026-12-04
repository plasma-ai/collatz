"""Validate retained integer trajectories and critical-word multiplicities."""
from collections import Counter
from pathlib import Path
from fractions import Fraction as F
import json
from checks import require
from critical_green import edge,path
from density_controls import pole_repair,finite_exceptions

ASSETS=Path(__file__).resolve().parents[1]/'assets'
data=json.loads((ASSETS/'integer_witnesses.json').read_text())
require(finite_exceptions(1023)==data['finite_exceptions'],'all finite exception paths and heights')
for record in data['finite_pole_counterexamples']:
    fresh=pole_repair(record['Q'],F(record['beta']))
    require(fresh==record,'full integer inverse-word witness')
counts=Counter()
for n in range(1,data['critical_source_height']+1,2):
    for y,k,A in path(n):
        if y==data['critical_target']:counts[k,A]+=1
require([dict(k=k,A=A,count=v) for (k,A),v in sorted(counts.items())]==data['critical_words'],
        'critical word counts reconstructed from integer starts')
require(sum(c*F(57,10)**k/F(3**A) for (k,A),c in counts.items())>10321,'strict exact critical lower bound')
print('finite exception, pole, and critical word witnesses verified')
