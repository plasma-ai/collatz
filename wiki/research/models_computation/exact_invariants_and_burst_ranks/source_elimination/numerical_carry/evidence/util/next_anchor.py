"""Replay the later-source-cut test without changing the original price."""
from fractions import Fraction as F
from .common import write_result
from .compressed_minimum import Solver, need

def run():
    rows=[]
    for d in [4,8,12,16]:
        solver=Solver(7429+2**2048)
        # Change only the comparison anchor; retain the original n's price.
        solver.N+=1
        row=solver.run(d)
        a,b,den=row['minimum_shifted_affine']
        paid=solver.cmp((a,b,den),(256,-400,729))<0
        need((F(2*a,den),F(b,den))==(F(2),F(0)),'exact minimum is the direct power entrance')
        rows.append({'d':d,'minimum_q_plus_one_in_2N':[str(F(2*a,den)),str(F(b,den))],
                     'paid':paid,'inverse_prefix':row['inverse_prefix'].replace('N-','N+1-'),
                     'inverse_tail':row['inverse_tail'],'states':row['states']})
    result={'source':'S_N --EO--> (3^(N+1)-1)/4 <--EE-- S_(N+1)',
            'scope':'all donor words reaching the comparison anchor S_(N+1) within the stated E budget; not every incoming word at the common source cut',
            'rows':rows}
    write_result('next_anchor', result)
    return result
