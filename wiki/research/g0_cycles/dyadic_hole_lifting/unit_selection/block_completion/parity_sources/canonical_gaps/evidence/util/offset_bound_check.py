"""First test of the regional geometric offset bound; proof is in L2322_normalized_gap_reference/_proof.md."""
from itertools import product,permutations
from fractions import Fraction as F
import json
choices=sorted(set(permutations([1,1,1,3])));worst=F(0);count=0
for blocks in product(choices,repeat=3):
    w=sum((list(b) for b in blocks),[])
    for r in range(4):
        P=F(1);C=F(0)
        for a in w[r:]:
            P=3*P/2**a;C=(3*C+1)/2**a
            if C/P>=64:raise ArithmeticError('climb offset ratio')
            worst=max(worst,C/P);count+=1
for w in product([2,4],repeat=7):
    C=F(0)
    for a in w:
        C=(3*C+1)/2**a
        if C>1:raise ArithmeticError('descent offset')
        count+=1
for w in [[a] for a in range(1,7)]+[[1,a] for a in range(1,7)]:
    C=F(0)
    for a in w:C=(3*C+1)/2**a
    if C>F(5,4):raise ArithmeticError('closing offset')
    count+=1
print(json.dumps({'checks':count,'max_climb_ratio_tested':str(worst),'proof_climb_bound':'32/9+768/17 < 64','cyclic_offset_bound':'(265/2) 2^W','two_canonical_form_bound':'800 B 2^W'}))
