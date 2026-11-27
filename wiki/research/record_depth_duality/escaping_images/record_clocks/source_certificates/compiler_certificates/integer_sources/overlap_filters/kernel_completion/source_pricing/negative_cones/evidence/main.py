"""Exact author evidence for Newton source budgets, the cubic trap,
negative-source reduction and the finite lifetime claim through order 20.
From the repository root: uv run --no-sync python <this path>. Dependencies:
repository Python environment, python-flint and a C++17 clang++ or g++.
Python integers/Fraction and rigorously bounded signed 128-bit C++ arithmetic.
Full mode regenerates the complete source cover through order 20 (roughly
one minute, one thread, below 4 GiB). --quick stops the source cover at order
8 and does not establish the full finite-order claim. No universal termination
or all-order induction is asserted. Products go only to ignored output/.
"""
from pathlib import Path
import json
import shutil
import subprocess
from tools import Checker, evidence_parser
from util import checks

HERE=Path(__file__).resolve().parent

def source_cover(limit):
    compiler=shutil.which('clang++') or shutil.which('g++')
    checks.require(compiler is not None,'a C++17 compiler is required')
    out=HERE/'output';out.mkdir(exist_ok=True)
    binary=out/'source_cover'
    subprocess.run([compiler,'-std=c++17','-O3','-DNDEBUG',str(HERE/'util/source_cover.cpp'),'-o',str(binary)],check=True,capture_output=True,text=True)
    result=subprocess.run([str(binary),'4',str(limit)],check=True,capture_output=True,text=True)
    rows=[json.loads(s) for s in result.stdout.splitlines()]
    checks.require([r['k'] for r in rows]==list(range(4,limit+1)),'complete requested order range')
    for row in rows:
        k=row['k'];N=row['N'];G=int(row['bound'])
        checks.require(N==2*k+1 and G==(8**(k+1)*(2**k-9)-1)//9)
        checks.require(not row['counterexample'])
        got=[]
        for item in row['survivors']:
            g=int(item['g']);e,gs=checks.native(g,N,1)
            checks.require(0<g<=G and len(e)==N)
            f=[b-a for a,b in zip(gs,gs[1:])]
            value=checks.differences(f)[k][0]
            checks.require(value==int(item['difference']) and value>=0)
            got.append((g,value))
        if k<=8:
            expected=[]
            for e in checks.product(range(2),repeat=N):
                gs=checks.source(e)
                if gs[0]<=G:
                    f=[b-a for a,b in zip(gs,gs[1:])]
                    expected.append((gs[0],checks.differences(f)[k][0]))
            checks.require(sorted(got)==sorted(expected),'independent whole-word CRT cover')
    (out/'source_cover.json').write_text(json.dumps(rows,indent=2)+'\n')
    return rows

def main():
    args=evidence_parser(__doc__).parse_args()
    checker=Checker()
    jobs=[('Newton source polynomial and native controls',checks.polynomial_source),
          ('mass-eight first escape and cubic repair',checks.variation),
          ('strict mixed cubic differences',checks.strict_cubic),
          ('complete negative lifts through order eleven',checks.negative_cones),
          ('fourth-order cone does not force Gram contraction',checks.innovation),
          ('complete source cover through order '+str(8 if args.quick else 20),lambda:source_cover(8 if args.quick else 20))]
    if args.quick:print('QUICK: finite source cover stops at order 8, not 20.')
    for name,run in jobs:
        try:run()
        except Exception as exc:checker.check(name,False,str(exc))
        else:checker.check(name,True)
    return checker.finish()

if __name__=='__main__':raise SystemExit(main())
