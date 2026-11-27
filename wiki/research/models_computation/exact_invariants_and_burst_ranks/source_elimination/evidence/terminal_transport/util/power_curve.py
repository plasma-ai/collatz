"""First test of the coupled 32*z-13=3^k negative-offset terminal repair."""
from pathlib import Path
import json
from terminal_panel import T,trace,words,rho,kappa,v,require
from terminal_transport import replay

HERE = Path(__file__).resolve().parents[1] / "output"


def main():
    rows=[]
    for k in (5,29,77,101,149,173,221,245,293,317,365,389):
        require(k%72 in (5,29),'coupled exponent class')
        R=(2**(k+3)-4)//9;q=2**(k-2)
        z=(3**k+13)//32;x=27*z-10
        require(32*z-13==3**k and q<R,'coupled source relation')
        original=trace(R-1);donor=trace(q-1)
        require(original[k+8]==x and donor[k+3]==z,'both original head clocks')
        xs=trace(x);zs=trace(z);deadline=len(zs)-1
        donor_states=set(donor)|{2}
        meet=next(t for t,y in enumerate(xs) if y in donor_states)
        forward=next(t for t,y in enumerate(xs) if rho(y)<R)
        direct=next(t for t,y in enumerate(xs) if kappa(y+1)%2==0 and kappa(y+1)<R)
        e=v(z,2);s=e//3;d=z//2**(3*s);A=3**(3+2*s)
        us=replay(x,'EOO'*s);ls=replay(z,'E'*(3*s))
        require(us[-1]==A*d-10 and ls[-1]==d,'negative-cycle macro')
        require(2**(5+3*s)*d-13==3**k,'power constraint transported')
        require(3*s<=deadline,'first-hit clip')
        root_candidates=[]
        for j in range(s):
            aj=3**(3+2*j);dj=z//2**(3*j)
            require(dj%8==0,'full negative-cycle phase')
            n=(aj*dj-10)//2;rootQ=(n+1)//4
            require(4*rootQ==n+1 and rootQ%27==26,
                    'root three-extra guard is absent at this phase')
            m0=(8*n-5)//9;qm0=kappa(m0+1)
            require(9*m0==8*n-5 and replay(m0,'OOE')[-1]==n,
                    're-derived two-extra candidate literal entry')
            require(qm0==(4*aj*dj)//9-4 and qm0>=12*z-4>R,
                    'proper-height donor does not pay original rank')
            root_candidates.append({'negative_cycle_index':j,
                    'root_Q_mod27':rootQ%27,'canonical_price_exceeds_original':True})
        residual=e-3*s
        if d//2**residual>1:
            if residual==0:
                u=T(us[-1]);l=T(d);aa=A;bb=-(29+A)//2
                ww='O';vv='O'
            elif residual==1:
                u=replay(us[-1],'EE')[-1];l=replay(d,'EO')[-1]
                aa=A//3;bb=-(5+aa)//2;ww='EE';vv='EO'
            else:
                u=replay(us[-1],'EOE')[-1];l=replay(d,'EEO')[-1]
                aa=A;bb=-(7+A)//2;ww='EOE';vv='EEO'
            require(u==aa*l+bb,'complete three-residual-phase identity')
            exit_data={'residual_v2':residual,'upper_word':ww,'lower_word':vv,
                       'A':aa,'B':bb,'lower_bits':l.bit_length()}
        else:
            # Stop at the FIRST hit: EO on d=2 or EEO on d=4 would
            # improperly spend an extra terminal-cycle step.
            u=replay(us[-1],('','E','EO')[residual])[-1]
            l=replay(d,'E'*residual)[-1]
            require(l==1 and u==(A-10,A-5,3*A-7)[residual],
                    'first-hit terminal clip')
            # For this power-constrained curve, mod9 implies 5+e=2 mod6.
            require((5+e)%6==2 and residual==0 and s%2==1,
                    'only phase0 can be a pure-even terminal on the curve')
            exit_data={'residual_v2':residual,'terminal_driver':1,
                       'upper_terminal':u}
        rows.append({'k':k,'original_rank_bits':R.bit_length(),
                     'active_companion_bits':q.bit_length(),
                     'companion_deadline_from_curve':deadline,
                     'terminal_source':str(xs[deadline]) if deadline<len(xs) else 'already hit1',
                     'first_forward_clock':forward,'first_direct_clock':direct,
                     'first_fixed_companion_merger_clock':meet,
                     'checked_clause_residual_at_deadline':min(forward,direct,meet)>deadline,
                     'even_valuation':e,'negative_cycle_repeats':s,
                     'negative_cycle_exit':exit_data,
                     'root_candidate_checks':root_candidates})
    (HERE/'power_curve.json').write_text(json.dumps({'rows':rows,
        'scope':'Finite calibrations plus exact identities; no universal terminal closure.'},indent=2)+'\n')
    print('Coupled curve cases:',len(rows))
    print('Checked-clause residual exponents:',[r['k'] for r in rows if r['checked_clause_residual_at_deadline']])
    print('Negative-cycle exits:',[(r['k'],r['negative_cycle_repeats'],r['negative_cycle_exit']) for r in rows])


if __name__=='__main__':main()
