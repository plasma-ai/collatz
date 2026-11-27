"""Exact evidence for mechanical limits and ordinary integer-cofactor returns.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/ordinary_cofactor/evidence/main.py

Default checks all three least-rank controls, full lower-cell coprimality,
the ordinary period <=41 reduction, norm/window/rotation/inversion witnesses,
817 complete integer boxes, monotone propagation and all sign/multiplier
controls. Exact Python/SymPy integers and fractions, plus guarded uint64 C++
graph enumeration. Requires the prepared repository environment and a C++17
compiler. Allow ten minutes and two GiB. No network or private input.
Finite evidence does not establish a period-uniform ordinary exclusion.
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checker = Checker()
    out = HERE/'output'
    out.mkdir(exist_ok=True)
    compiler = shutil.which('clang++') or shutil.which('g++')
    if not checker.check('C++ compiler available',compiler is not None):
        return checker.finish()

    def run(name, argv):
        with (out/(name+'.log')).open('w') as log:
            result = subprocess.run(argv,stdout=log,stderr=subprocess.STDOUT,check=False)
        good = checker.check(name,result.returncode == 0)
        if not good:
            print((out/(name+'.log')).read_text()[-8000:])
        return good

    binary = out/'graph'
    if not run('compile_graph',[compiler,'-O2','-std=c++17',str(HERE/'util/graph.cpp'),'-o',str(binary)]):
        return checker.finish()
    sources = json.loads((HERE/'assets/least_sources.json').read_text())
    for row in sources:
        K = row['K']
        with (out/f'graph_{K}.jsonl').open('w') as result, (out/f'graph_{K}.log').open('w') as log:
            done = subprocess.run([str(binary),str(row['b']),str(row['M']),str(K)],
                                  stdout=result,stderr=log,check=False)
        if not checker.check(f'complete odd graph K={K}',done.returncode == 0):
            return checker.finish()
    for name in ['least','interfaces','norms','norm_mode','far','unit_carry','monotone','modular']:
        if not run(name,[sys.executable,'-O',str(HERE/'util'/(name+'.py'))]):
            return checker.finish()
        print('Completed',name,flush=True)
    direct = json.loads((out/'unit_carry.json').read_text())
    checker.check('complete direct census',
                  (direct['cells'],direct['starts'],direct['ordinary_hits']) == (817,232962,0))
    propagated = json.loads((out/'monotone.json').read_text())
    checker.check('complete monotone census',len(propagated['rows']) == 817 and
                  all(r['outcome'] == 'empty' for r in propagated['rows']))
    norms = json.loads((out/'norms.json').read_text())
    checker.check('three exact large norms',[r['norm'] for r in norms] ==
                  [4858993698605,3812082390571532747,13892548093622103083166717726069993917])
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
