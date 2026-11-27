# evidence: full
"""Reconstruct complete positive images, evaluated heads and scoped controls.

The full domain consists of all small floor-sum/HNF tests, five exact
image optimizations, nine unit-source endpoint scans, 22 evaluated-head
cases, three complete ordinary boundary identities, four complete graded
kernels, three cycle root lines, and the elementary source controls.
All arithmetic is exact (Python integers and python-flint). The in-tree
module_images and earlier contact helpers supply the complete contacts.
Allow two GiB and several minutes. No finite test proves a cofinal H1
estimate or independently verifies the author proofs.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/positive_optimization/evidence/main.py
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
ROOT=next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT))
sys.path.insert(0,str(HERE/'util'))
sys.set_int_max_str_digits(0)
from tools import Checker, evidence_parser
import image_context as C
import tail_image as P
import positive_minimum as X
import controlled_sources as U
import evaluated_image_residual as R
import graded_image_kernel as K
import unit_controls as V


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checker=Checker();out=HERE/'output';out.mkdir(exist_ok=True)
    cases=json.loads((HERE/'assets/cases.json').read_text())
    def run(label,function,*args):
        print('CHECK',label,flush=True)
        with redirect_stdout(StringIO()):
            answer=function(*args)
        (out/(label+'.json')).write_text(json.dumps(answer,indent=2)+'\n')
        return answer
    try:
        run('small_exact_minima',X.self_test)
        # Full rank-one minima, including the axis and mixed-sign exclusions.
        for row,wanted in [([12,18],(4,6)),([0,40],(0,8)),([24,0],(8,0)),
                           ([12,-18],None),([0,0],None)]:
            E=P.fmpz_mat([row]);Z=P.fmpz_mat([[1]])
            ans=X.minimum_at(Z,E,Z,0,0,100,[])
            P.check((ans is None)==(wanted is None),'rank-zero/one positive existence')
            if wanted is not None:
                P.check(ans['vector']==wanted and ans['height']==sum(wanted),
                        'complete odd content and positive minimum in rank one')
        checker.check('exact signed floor sums, all small HNF minima and low ranks',True)
        run('elementary_source_controls',C.elementary)
        checker.check('shortest-direction counterexample, raw content, nonroot Pade and real-tail controls',True)

        linear,_=P.linear_source(P.BITS+100)
        integer,_=P.H.orbit_data(27,P.BITS+100)
        source={'linear':linear,'C28':integer}
        for item in cases['optimizer']:
            got=run(f"opt_{item['name']}_{item['n']}",X.run,item['name'],source[item['name']],
                    item['n'],item['N'],item['levels'])
            P.check(got['t']==item['t'] and got['guaranteed']==item['guaranteed'],
                    'exact declared optimum with full original lift')
        checker.check('five complete original-image optima with full versus single-level scope',True)

        literal,_=U.source(P.BITS+100,False)
        source['literal_unit']=literal
        for seed in (16,48):
            coeff,stages=U.source(P.BITS+100,True,seed)
            source['controlled'+str(seed)]=coeff
            P.check(P.residue(coeff,P.BITS)==seed,'one fixed ordinary controller seed')
            P.check([(k,P.valuation(c)) for k,c in enumerate(coeff) if c]
                    ==[(k,P.valuation(c)) for k,c in enumerate(literal) if c],
                    'identical full support and binary coefficient orders')
            old=0
            for k,c in enumerate(coeff):
                numerator=(seed if k==0 else 3*old)+c
                P.check(numerator>0 and numerator%2==0,'all positive integral quotient coefficients')
                old=numerator//2
            P.check(stages[0]['h']==(111 if seed==16 else 77),'literal even branch is explicitly violated')
        run('whole_future_pd_timing',V.timing)
        for n,N,l,c16,c48 in cases['unit_cuts']:
            for name,expected in [('literal_unit',l),('controlled16',c16),('controlled48',c48)]:
                got=run(f'units_{name}_{n}',X.run,name,source[name],n,N,None)
                P.check(got['guaranteed']==expected,'all-level source control optimum')
                if name=='controlled48':
                    P.check(got['content_v2']==0,'height obstruction without binary content')
        checker.check('single-integer controllers, all depth timings and exact unit-sensitive comparisons',True)

        for name,n,N,parameters in cases['residual']:
            got=run(f'residual_{name}',R.run,name,source[name],n,N,
                    [(L,t) for L,t,_ in parameters])
            P.check(len(got)==len(parameters),'complete declared evaluated-head domain')
            P.check([a['guaranteed'] for a in got]==[a[2] for a in parameters],
                    'exact evaluated-head certificates with original contact lifts')
        for name,seed,n,N in [('C28',28,25,40),('controlled16',16,54,100),('controlled48',48,54,100)]:
            run('boundary_'+name,R.boundary,source[name],seed,n,N)
        checker.check('full evaluated residuals, complete congruence preimages and ordinary boundary identities',True)

        for name,n,N,t,ib,fb,same in cases['kernels']:
            got=run(f'kernel_{name}_{n}',K.run,name,source[name],n,N,t)
            P.check((got['transported_index_bits'],got['free_lower_grade_index_bits'],got['free_restart_equal'])
                    ==(ib,fb,same),'complete graded-kernel and free-restart distinction')
        checker.check('full integer image kernels with all transported tail constraints',True)

        for name,x,m,sign,seed in [('3plus',1,3,1,2),('3minus',5,3,-1,4),('5plus',1,5,1,4)]:
            # Source implementation shared with the maintained literal-source owner.
            from sources import cycle_source
            coeff,_=cycle_source(x,m,sign,80)
            B,E,alpha=P.prepare(coeff,8,14,m)
            P.check(all(a*seed+b==0 for a,b in P.rows(E)),'entire original cycle image is its root line')
            P.check(X.odd_image(E) is None,'cycle image rank below two')
            Z=P.fmpz_mat([[int(i==j) for j in range(B.nrows())] for i in range(B.nrows())])
            P.check(X.minimum_at(B,E,Z,8,14,14,coeff,m) is None,
                    'no positive nonzero cycle image after full content saturation')
        checker.check('signed and quinary cycles preserved by the whole image construction',True)
    except Exception as exc:
        checker.check('complete declared finite domain',False,str(exc))
        return checker.finish()
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
