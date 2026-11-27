"""Countertest the proposed logarithmic depth bound at enormous exponents.

No 3**q is allocated. Its exact binary valuation is certified by modular
exponentiation, and already lower-bounds the complete rational future D.
"""
from original_sources import OUT,req
import json

M=2049;mod=1<<(M+1);rows=[]
for A,sgn in ((6,1),(24,-1),(412,1)):
    coefficient=A+1
    q=next(i for i in (0,1) if (coefficient*3**i+sgn)%8==0)
    value=pow(3,q,mod);jump=pow(3,2,mod);first=None;worst=None;wide_bad=[]
    for m in range(3,M):
        req((coefficient*value+sgn)%2**m==0,'lifted exponential congruence')
        if q:
            bound=3*q.bit_length()+3*coefficient.bit_length()+6
            lower=3*m
            row=dict(anchor=A,sgn=sgn,q=str(q),modulus_bits=m,q_bits=q.bit_length(),
                     D_lower=lower,rejected_allowance=bound,
                     relaxed_allowance=6*q.bit_length()+3*coefficient.bit_length()+6)
            if lower>bound and first is None:
                req((coefficient*pow(3,q,1<<m)+sgn)%(1<<m)==0,'independent modular witness')
                first=row
            if worst is None or lower-bound>worst['D_lower']-worst['rejected_allowance']:worst=row
            if lower>row['relaxed_allowance']:wide_bad.append(row)
        if (coefficient*value+sgn)%2**(m+1):
            q+=2**(m-2);value=value*jump%mod
        jump=jump*jump%mod
    rows.append(dict(anchor=A,first_counterexample=first,worst=worst,relaxed_failures=wide_bad))
    print('first exact logarithmic-bound counterexample',first)
    print('relaxed initial-depth counterexamples',len(wide_bad))
req(any(r['first_counterexample'] is not None for r in rows),'an actual counterexample was found')
(OUT/'binary_depth_lifts.json').write_text(json.dumps(rows,indent=2)+'\n')
