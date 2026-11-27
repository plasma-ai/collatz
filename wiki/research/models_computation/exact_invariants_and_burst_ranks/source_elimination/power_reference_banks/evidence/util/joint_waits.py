"""First test of two free even waits after the compatible h10834 entry.

Complete only for 1<=a,b<=32. Every interruption of the first native O
run and the maximal second O run are included. No statement beyond the
two finite wait bounds is inferred.
"""
import json
import time
from fractions import Fraction as F
from pathlib import Path
from head_terminal import power2, sign, THETA, need

HERE=Path(__file__).resolve().parent.parent/'output'
HERE.mkdir(parents=True,exist_ok=True)


def ordinary(A,B,k):
    need((A*power2(k)+B) % 3**k == 0, 'complete ordinary state guard')


def odd_run(A,B,k):
    ordinary(A,B,k)
    # Valuation of y+1, with an explicit precision failure, never truncation.
    raw = (A*power2(k+128)+B+3**k) % 3**(k+128)
    need(raw != 0, 'odd-run precision not exhausted')
    valuation = 0
    while raw % 3 == 0:
        raw //= 3
        valuation += 1
    need(valuation >= k, 'ordinary numerator valuation')
    return valuation-k


def apply_O(A,B,k,v):
    need(v <= odd_run(A,B,k), 'entire O run native')
    return 2**v*A, 2**v*(B+3**k)-3**(k+v), k+v


if __name__ == '__main__':
    started = time.monotonic()
    # First actual O from H=(8192 X-13690)/2187.
    A0,B0,k0 = 16384,-29567,8
    ordinary(A0,B0,k0)
    rows = []
    first_blocks = []
    payers = []
    for a in range(1,33):
        AA,BB,kk = 2**a*A0,2**a*B0,k0
        vmax = odd_run(AA,BB,kk)
        first_blocks.append({'a':a,'max_v':vmax})
        for v in range(1,vmax+1):
            A,B,k = apply_O(AA,BB,kk,v)
            need(sign(F(A,3**k)-THETA,F(B,3**k)+F(400,729)) >= 0,
                 'one-wait stage itself not already paid')
            for b in range(1,33):
                E,Fc = 2**b*A,2**b*B
                w = odd_run(E,Fc,k)
                if not w:
                    continue
                U,V,d = apply_O(E,Fc,k,w)
                ordinary(U,V,d)
                margin = sign(F(U,3**d)-THETA,F(V,3**d)+F(1129,729))
                need(sign(F(U,3**d),F(V,3**d)) > 0,'actual donor positive')
                # Independently replay the joint guard before any division.
                raw = (2**(a+b+v)*(A0*power2(k0+v+w)+B0) +
                       3**k0*(2**(b+v)-(2**b-1)*3**v)) % 3**(k0+v+w)
                need(raw == 0,'undivided moving joint guard')
                row = {'a':a,'v':v,'b':b,'max_w':w,
                       'leading_ratio_to_original':str(F(U,3**d)/THETA),
                       'full_price_relation':margin,'A':U,'B':V,'denominator_power':d}
                rows.append(row)
                if margin < 0:
                    payers.append(row)
    result = {'entry_h':10834,'first_inverse_O':1,'a_bound':32,'b_bound':32,
              'first_blocks':first_blocks,'rows':rows,'payers':payers,
              'scope':'all a,b in1..32, all native first O interruptions, all second O lengths',
              'seconds':time.monotonic()-started}
    (HERE/'joint_waits.json').write_text(json.dumps(result,indent=2)+'\n')
    best = min(rows,key=lambda row:F(row['leading_ratio_to_original']))
    print(json.dumps({'first_O_interruption_count':sum(r['max_v'] for r in first_blocks),
                      'native_second_blocks':len(rows),'payers':payers,'best':best,
                      'seconds':result['seconds']}),flush=True)
