"""Exact small witness around the two legal odometers recomputed by actual_carry.py.
This check verifies ceiling closure and comparison, not legality of those counts;
actual_carry.py supplies the separately rerun legal construction.
"""
from core import *
from height_prefix import base_numerator
import json
K,E=47468,75235;eps,T=balanced(K,E);D=(1<<E)-3**K
Z0=2122153487;Z=orbit(Z0,eps);assert Z[-1]==Z0
N=base_numerator(eps,3);baseN0=N
for i in range(K):
 assert Z[i]*D<=2*N
 Nn=3*N+D;assert Nn%(1<<eps[i])==0;N=Nn>>eps[i]
assert N==baseN0
F=[1+int(i in (1,5,6,11)) for i in range(K)]
Nf=0
for i in range(K):Nf=3*Nf+(F[i]<<T[i])
u1=2062824779;u2=2113303175
assert u1*D>2*Nf-Z0*D
assert u2*D>Nf
print(json.dumps({'closed_witness_Z0':Z0,'all_phases_Z_le_two_xbase':True,
 'source_x0_floor':Nf//D,'hypothetical_integral_first_carry_upper_floor':(2*Nf-Z0*D)//D,
 'actual_first_carry_phase0':u1,'first_carry_excess_floor':(u1*D-(2*Nf-Z0*D))//D,
 'second_carry_exceeds_source_at_phase0':True,'second_carry_phase0':u2}))
