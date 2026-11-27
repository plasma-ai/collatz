# evidence: manual
"""Exact supporting probes for the valuation/order research argument.

Default verifies SD by complete seed closure at every H through 31; quick
stops at H=18. Every high output is compared to its own least reaching seed.
Also replay the width, multiplier-five and prefix-gain witnesses. Default
checks every one-normal-two word of full length at most 256 at every height
in its proof-derived failure range; quick omits this bounded-word probe.
Python integers and guarded unsigned 128-bit C arithmetic; a C compiler is
required. Runs sequentially, normally minutes, using at most 0.4 GiB bitmap
memory. Caps and overflow fail without a conclusion. No cached outputs read.
Run from repository root: uv run --no-sync python -O <this path> [--quick].
"""
from fractions import Fraction
import json
from math import gcd
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory
from tools import Checker, evidence_parser

def val(x):
    if not x: raise RuntimeError('zero valuation')
    return (abs(x)&-abs(x)).bit_length()-1

def witnesses(checker, here):
    data=json.loads((here/'assets/diagnostic_witnesses.json').read_text())
    rows=[data['no_order_control']]+data['multiplier_five']
    for r in rows:
        n,p,v=r['n'],r['p'],r['v']
        y=(n-p*v)>>val(n-p*v)
        for expected in r['path']:
            if y!=expected: raise RuntimeError('incorrect seed witness path')
            q=p*y+n; e=val(q); s=q>>e
            y=s
        checker.check(f"exact witness p={p}, n={n}",
                      expected==r['Y'] and e==r['ell']>r['H'] and s==r['s'] and s>v and p*s>=n)
    r=data['prefix_gain']; z=r['seed']; G=Fraction(0); mu=Fraction(1)
    for a in r['letters']:
        q=3*z-r['n']
        if val(q)!=a: raise RuntimeError('gain witness exponent')
        z=q//(1<<a); g=Fraction(3,1<<a); G=g*(G+1); mu*=g
    checker.check('unconditioned prefix-gain ceiling is false',
                  z==r['endpoint'] and G==Fraction(*r['G']) and mu==Fraction(*r['mu']) and G>Fraction(*r['threshold']) and val(3*z-r['n'])==2)
    checker.check('local transition remains', 3*213+1==(1<<7)*5 and 3*35+1==2*53 and 213-8*35==-67 and 53-8*5==13)
    for H in range(3,100,2):
        n=(1<<H)-1; s=n+6; y=((1<<(H+1))-1)*n//3+(1<<(H+2))
        if not gcd(y,n)==1 or 3*y+n!=(1<<(H+1))*s:
            raise RuntimeError('local full-denominator family')
    checker.check('finite checks of the local full-denominator formula', True)

def main():
    args=evidence_parser(__doc__).parse_args(); checker=Checker()
    here=Path(__file__).resolve().parent; output=here/'output'; output.mkdir(exist_ok=True)
    witnesses(checker,here)
    if args.quick: print('Reduced coverage: SD through H=18; sparse-word test omitted',flush=True)
    with TemporaryDirectory(dir=output) as folder:
        binary=Path(folder)/'return_scan'
        subprocess.run(['cc','-O2',str(here/'assets/return_scan.c'),'-o',str(binary)],check=True)
        for H in range(1,(18 if args.quick else 31)+1):
            n=(1<<H)-1
            while n%3==0:n//=3
            bits=min(33,max(20,H+2))
            result=subprocess.run([str(binary),str(n),str(bits),str(H)],capture_output=True,text=True,check=True)
            checker.check(f'complete SD closure H={H}', f'd={n} Lambda=' in result.stdout and 'seed_bound=0' not in result.stdout)
            print(result.stdout,end='',flush=True)
    if not args.quick:
        runpy.run_path(str(here/'util/sparse_words.py'))
        checker.check('all bounded-length one-two cylinders',True)
    return checker.finish()

if __name__=='__main__': sys.exit(main())
