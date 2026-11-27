"""First test of replacing the quarter by a fixed finite power companion list.

This checks rational shadow words at U=3 for shifts 1..24. It is not a
statement about all shifts, positive trajectories, or unbounded word selection.
"""
from fractions import Fraction
from pathlib import Path
import json
from terminal_panel import require, affine

HERE = Path(__file__).resolve().parents[1] / "output"


def shadow(r):
    x=Fraction(2);z=Fraction(3,3**r)-1
    pu=pl=0;uw=lw='';seen={};rows=[]
    for t in range(10000):
        key=(x,z)
        require(not(x==z and pl-pu==r), 'unexpected affine merger: live repair')
        if key in seen:
            start=seen[key];duration=t-start
            delta=(pl-pu)-rows[start]['odd_difference']
            # An equal-value phase could become an affine identity after more
            # periods only if its odd difference reaches r. Check that too.
            for row in rows[start:]:
                if not row['equal']:continue
                gap=r-row['odd_difference']
                if delta==0:
                    require(gap!=0,'cycle affine merger')
                else:
                    require(gap%delta!=0 or gap//delta<0,'later cycle affine merger')
            return {'shift':r,'transient':start,'period':duration,
                    'cycle_odd_difference_drift':delta,'rows':rows,
                    'upper_word':uw,'lower_word':lw,
                    'verdict':'No affine merger at this rational shadow at any clock.'}
        seen[key]=t
        rows.append({'clock':t,'upper':str(x),'lower':str(z),
                     'odd_difference':pl-pu,'equal':x==z})
        u=x.numerator%2;l=z.numerator%2
        pu+=u;pl+=l;uw+='O' if u else 'E';lw+='O' if l else 'E'
        x=(3*x+1)/2 if u else x/2
        z=(3*z+1)/2 if l else z/2
        au,bu,du=affine(uw);al,bl,dl=affine(lw)
        require(x==Fraction(2*au+bu,du) and
                z==(al*(Fraction(3,3**r)-1)+bl)/dl,'rational affine replay')
    raise RuntimeError('censored rational shadow: no exclusion recorded')


def main():
    rows=[shadow(r) for r in range(1,25)]
    result={'scope':'Only the fixed shifts1..24; no all-shift theorem.', 'rows':rows}
    (HERE/'power_companions.json').write_text(json.dumps(result,indent=2)+'\n')
    print('Exact rational-shadow exclusions:',len(rows))
    print('No new fixed-power affine merger; adaptive shifts and variable words remain open.')


if __name__=='__main__':main()
