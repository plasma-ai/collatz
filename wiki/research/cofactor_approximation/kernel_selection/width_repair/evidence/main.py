"""Exact finite width-repair, source-content, recovery and guard checks.
Run: uv run --no-sync python wiki/research/cofactor_approximation/kernel_selection/width_repair/evidence/main.py
Python integers, Fraction and python-flint; normally under one minute, 4 GiB.
Checks construction identities, retained inputs and explicit controls. LLL
norms are upper bounds; finite recovery imposes its recurrence equation.
No check claims an infinite binary-source exclusion or verifies a full proof.
"""
from pathlib import Path
from fractions import Fraction
import contextlib
import importlib.util
import io
import json
import sys

from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
import width_tools
import source_content
import block_languages
import shift_closure

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    c=Checker()
    output=HERE/'output'
    output.mkdir(exist_ok=True)
    with contextlib.redirect_stdout(io.StringIO()):
        defects=width_tools.check_defects()
        families=width_tools.families()
        extraction=width_tools.ternary_extract()
        residuals=width_tools.residual_tests()
        source_content.main()
        block_languages.main()
        shifted=shift_closure.check_pairs()
        (output/'shift_pairs.json').write_text(json.dumps(shifted,indent=2)+'\n')
        spec=importlib.util.spec_from_file_location('recovery',HERE/'util/recovery.py')
        module=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        # Check the retained source polynomials directly, independently of
        # which valid lattice-reduced kernel a fresh discovery may return.
        saved=json.loads((HERE/'assets/source_content.json').read_text())
        b=[106]; eps=[]
        for _ in range(250):
            e=(-4*b[-1])%3
            eps.append(e); b.append((4*b[-1]+e)//3)
        for row in saved['ternary_traps']:
            f=[0]*(row['degree_f']+1)
            for i,x in row['polynomial']:
                f[i]=x
            actual=source_content.clear_certificate(eps,row['m'],f,row['j0'],b,p=4,q=3)
            c.check('retained primitive columns',actual['columns']==row['columns'])
    c.check('first-defect construction',bool(defects))
    c.check('63 adversarial kernels',sum(len(row['widths']) for row in families)==63)
    c.check('nine extracted representatives',len(extraction)==9 and all(row['missing_directions_upper']==1 and row['w_outside_rowspace'] for row in extraction))
    c.check('15 first-discrepancy tests',len(residuals)==15)
    c.check('four retained shifted pairs and exact boundary terms',len(shifted)==4)
    c.check('moving-cutoff span counterexample',module.span_counter['initial_height']==14 and module.span_counter['final_short_span_rank']==0)
    blocks=json.loads((output/'block_languages.json').read_text())
    c.check('1020 literal block fixtures',sum(row['literal_fixtures'] for row in blocks)==1020)
    c.check('native positive cycles',sum(len(row['native_3x_minus_1_cycles']) for row in blocks)==3)
    # Check the displayed counterexample itself, without a discovery basis.
    f=[0]*42
    for i,x in ((1,-3),(10,1),(11,1),(20,1),(21,-1),(25,-1),(28,-1),(32,-1),(38,1),(39,-1),(40,-1),(41,1)):
        f[i]=x
    M0=width_tools.matrix(eps,20,41)
    M1=width_tools.matrix(eps,20,60)
    c.check('displayed norm-fourteen polynomial',sum(map(abs,f))==14 and all(sum(int(M0[j,i])*f[i] for i in range(42))==0 for j in range(19)))
    rho=Fraction(4,3)
    c.check('exact changing cutoffs',14 < Fraction(3**20,1)/(108*rho**41+2) and Fraction(3**20,1)/(108*rho**60+2)<2)
    c.check('all sixty-one final columns nonzero',all(any(M1[j,i] for j in range(19)) for i in range(61)))
    # Confirm that each retained quotient representative really annihilates
    # the corresponding short span, without imposing a source recurrence.
    saved_width=json.loads((HERE/'assets/width_fixtures.json').read_text())
    eb=[]; bb=1
    for _ in range(180):
        digit=(-4*bb)%3
        eb.append(digit); bb=(4*bb+digit)//3
    for row in saved_width['extract']:
        M,K=width_tools.kernel(eb,row['m'],row['d'])
        z=row['extracted_vector']
        short=[g for g in K if sum(map(abs,g))<Fraction(row['fixed_budget'])]
        c.check('retained representative annihilates short span',all(sum(x*y for x,y in zip(g,z))==0 for g in short) and width_tools.flint.fmpz_mat(M.tolist()+[z]).rank()>M.rank())
    return c.finish()

if __name__=='__main__':
    raise SystemExit(main())
