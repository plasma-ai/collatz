"""Verify the pinned complete K=41 nonzero L/L witness; no search is used."""
import json
from pathlib import Path
from fractions import Fraction as F
from arithmetic import states, word, canonical, normalized, basis, lg, require

ev = Path(__file__).resolve().parents[1]
case = json.loads((ev / 'assets/literal_inputs.json').read_text())['nonzero']
w = word(case['types'], case['permutations'], case['ell'], case['closing'])
xs, K, E, D = states(w)
require((K,E,D)==(41,65,420491770248316829), 'exact positive source totals')
require(min(xs)>1, 'every source state exceeds one')
mu, off = basis(w)
records = []
for labels, coefficients, unit in zip(case['labels'], case['coefficients'], case['units']):
    cf = canonical(xs, labels)
    require([cf[i] for i in labels] == coefficients, 'actual primitive canonical coefficients')
    nn = normalized(xs, cf, D)
    require(nn[1] == F(unit), 'actual signed normalizer')
    a,b,c = labels
    d = lg(xs[b])-lg(xs[a])
    factor = F(2)**d
    z = ((factor*mu[b]-mu[a])/(factor-1), (factor*off[b]-off[a])/(factor-1))
    records.append((cf,nn,z))
require(w[33:35] == [1,1], 'upper word 11')
p, intercept = F(9,4), F(5,4)
require(records[1][2] == (p*records[0][2][0],p*records[0][2][1]+intercept), 'full affine BT identity')
require(records[0][1][1]*records[0][0][33] == p*records[1][1][1]*records[1][0][35], 'actual AMP identity')
gap = records[0][1][0]-records[1][1][0]
require(gap == F(case['gap']) == (xs[6]-xs[2])/96, 'exact gap and original-pair identity')
require(0<gap<2, 'nonzero close gap')
require(normalized(xs,{6:1,2:-1},D)[0]<1, 'original pair is strict')
print(json.dumps(dict(K=K,E=E,labels=case['labels'],gap=str(gap),original_pair_strict=True),indent=2))
