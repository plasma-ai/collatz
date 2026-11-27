"""Sharpen the macro run charge using actual contraction of each core.

The old proof and finite verification remain valid. This is an exact
first test of the sharper necessary inequality on its finite remainder.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys
import time

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT
import affine_guard as ag
from all_blocks import D,FBAR


def main():
    started=time.monotonic()
    ag.require(3**5<2**8,'log2 3 < 8/5')
    # For r<=3, sum_(j<r)(8/5)^j <= 129/25.
    ag.require(sum((F(8,5)**j for j in range(3)),F(0))==F(129,25),'all run weights charged')
    data=json.loads((HERE/'adaptive_macro.json').read_text())
    a=(2*D)**129; b=(3*FBAR)**129
    survivors=[]; exact=0
    for row in data['surviving_totals']:
        A,K,L=row['A'],row['K'],row['minimum_required_ones']
        delta=(1<<A)-3**K
        low=a.bit_length()-1+129*(delta.bit_length()-1)+25*L
        high=b.bit_length()+129*A
        if low>=high:
            continue
        exact+=1
        if a*delta**129*(1<<(25*L)) < b*(1<<(129*A)):
            survivors.append(row)
    ag.require(survivors,'sharper finite remainder')
    top=max(survivors,key=lambda r:r['integer_upper'])
    ag.require(top['integer_upper']<=data['ordinary_verification']['limit'],'existing complete ordinary check covers the sharpened result')
    out={'r_at_most':3,'rational_run_weight':'129/25',
         'input_total_count':len(data['surviving_totals']),
         'exact_comparisons_after_bit_filter':exact,'surviving_totals':survivors,
         'largest_height_case':top,'wall_seconds':time.monotonic()-started}
    (HERE/'sharp_run_height.json').write_text(json.dumps(out,indent=2))
    print('PASS sharper run inequality, totals',len(survivors),'max K',max(r['K'] for r in survivors),
          'maximum ordinary height',{k:top[k] for k in ['A','K','integer_upper']},
          'seconds',time.monotonic()-started,flush=True)


if __name__=='__main__':
    main()
