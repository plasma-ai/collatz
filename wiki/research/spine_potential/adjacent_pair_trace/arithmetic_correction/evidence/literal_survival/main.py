"""Complete 115/57 census, height model, and original-weight removal test.

From repository root: uv run --no-sync python -O <this file>.
Full mode compiles assets/census.c with cc supporting __uint128_t, then
recounts all starts in (2^27,2^28] through time 259. Every odd step has
an overflow guard. The retained 115 rows are compared to the full output.
Quick mode only replays those rows, explicitly omitting completeness.
Both modes compute exact reference fractions and the N=16 removal gap.
Dependencies: standard library, tools harness; full also needs cc.
Runtime is dominated by the full integer census (normally seconds to a
minute). Disposable compiler products go to ignored output/ only.
No result about arbitrary starts or horizons is inferred from this test.
"""
from fractions import Fraction as F
from pathlib import Path
import shutil
import subprocess
import sys
from tools import Checker, evidence_parser
from util.model import pi_bounds
from util.removal import stopped_energy

HERE=Path(__file__).resolve().parent


def require(ok,message):
    if not ok:
        raise RuntimeError(message)


def main():
    args=evidence_parser('Verify literal-survival finite tests.').parse_args()
    check=Checker()
    retained=(HERE/'assets/survivors231.txt').read_text()
    if args.quick:
        print('QUICK: retained rows replayed; complete annular census omitted.')
    else:
        compiler=shutil.which('cc')
        require(compiler is not None,'full census requires cc with __uint128_t')
        output=HERE/'output';output.mkdir(exist_ok=True)
        executable=output/'census'
        subprocess.run([compiler,'-O3','-std=c11',str(HERE/'assets/census.c'),'-o',str(executable)],check=True)
        fresh=subprocess.run([str(executable)],check=True,text=True,capture_output=True).stdout
        check.check('complete annular census agrees with every retained row',fresh==retained)
    rows=[]
    for line in retained.splitlines():
        fields=line.split()
        if fields[0]=='T':
            require(fields==['T','115','57'],'retained totals')
            continue
        require(fields[0]=='S' and len(fields)==4,'retained row schema')
        m,x231,flag=map(int,fields[1:])
        require(2**27<m<=2**28,'original annular start')
        x=m;alive=True;at231=None
        for t in range(1,260):
            x=(3*x+1)//2 if x&1 else x//2
            alive=alive and x>=m
            if t==231:
                require(alive and x==x231,'retained height and alive status')
                at231=x
        require(int(alive)==flag,'retained terminal flag')
        rows.append((m,at231,flag))
    require(len(rows)==115 and len({m for m,_,_ in rows})==115,'distinct retained starts')
    check.check('all retained original trajectories replayed',sum(flag for _,_,flag in rows)==57)
    bounds=[pi_bounds(x,m,28) for m,x,_ in rows]
    lo=F(sum(b[0] for b in bounds),2**28);hi=F(sum(b[1] for b in bounds),2**28)
    check.check('exact height-conditioned reference mass',lo==hi==F(1645913899,33554432))
    check.check('constant three passes this particular window',(57-lo)**2<=9*lo)
    energies,removals=stopped_energy(16,60)
    credit=sum(removals[:29],F(0))
    check.check('original-weight removal gap',
                energies[29]==F(241,32) and energies[30]==F(363,32)
                and credit==F(81,32) and energies[30]-energies[29]-credit==F(41,32))
    check.check('exact cycle energy controls',
                F(1,4)*(1-F(2,3))**2==F(1,36)
                and F(1,8)*(F(3,7)-F(2,5))**2==F(1,9800))
    return check.finish()


if __name__=='__main__':
    sys.exit(main())
