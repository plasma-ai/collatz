"""Verify the exact literal source with a norm false positive."""
import json
import math
from pathlib import Path
from sympy import resultant, symbols
from least import require

HERE = Path(__file__).resolve().parents[1]
r = json.loads((HERE/'assets/norm_mode.json').read_text())[0]
K,A,b = r['K'],r['A'],r['b']
xs,es = r['states'],r['word']
D = 2**A-3**K
require(len(set(xs)) == K and len(es) == K and sum(es) == A, 'primitive counts')
require(all(x > 0 and x%2 for x in xs), 'positive odd states')
require(all(3*x+b == (1 << e)*y for x,e,y in zip(xs,es,xs[1:]+xs[:1])), 'literal source')
M = max(xs)
h = [(M//x).bit_length()-1 for x in xs]
z = [x << e for x,e in zip(xs,h)]
order = sorted(range(K),key=z.__getitem__)
rank = {i:j for j,i in enumerate(order)}
require(M < 8*min(xs) and sum(e > 0 for e in h) == 5, 'near geometry and q')
require(all(rank[(i+1)%K] == (rank[i]+A-K)%K for i in range(K)), 'mechanical permutation')
hr = [h[i] for i in order]
require(hr == r['height_by_rank'], 'rank coefficients')
g = r['g']
require(pow(g,K,D) == 2 and pow(g,A,D) == 3, 'selected generator')
T = symbols('T')
H = sum(2**hr[j]*T**(K-1-j) for j in range(K))
N = abs(int(resultant(T**K-2,H,T)))
Hg = sum(2**hr[j]*pow(g,K-1-j,D) for j in range(K)) % D
require((D,N,Hg,math.gcd(D,Hg)) == (1631,363713,637,7), 'full norm false positive')
require(N%D == 0 and Hg != 0, 'norm is not selected ideal admission')
(HERE/'output/norm_mode.json').write_text(json.dumps(dict(r,norm=N,HmodD=Hg),indent=2)+'\n')
print('full norm false positive',D,N,Hg)
