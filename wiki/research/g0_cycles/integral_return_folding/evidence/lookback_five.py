# evidence: entry
"""Complete normalized endpoint census at memory four/five and its first tests.

Requires an installed C++17 compiler; installs nothing. Default and --quick
have identical scope. Compiles with signed overflow checks into ignored
output and recomputes the endpoint sets. Allow two minutes and1 GiB.
Bounded species escapes are diagnostics, not nonexistence theorems.
"""
import json
import shutil
import subprocess
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path
from tools import evidence_parser

HERE=Path(__file__).resolve().parent
LIB=run_path(str(HERE/'util/return_certificates.py'))
require=LIB['require']
BITS={'P':(1,1,0),'Q':(1,1,0,1,0),'O':(1,),'Z':(1,0)}


def bits(word):
    return tuple(e for c in word for e in BITS[c])


def emit(mu,state,word):
    d,m=state
    for e in word:
        f=(e+m)%2; dn=d+e-f
        if d>=0:
            v=3**e*m+3**dn*f-mu*e if dn>=0 else 3*m+1-3*mu*e
        else:
            v=3**f*m+f-mu*3**(-dn)*e
        require(v%2==0, 'normalized transition integer')
        d,m=dn,v//2
    return d,m


def affine(mu,state):
    d,m=state
    return F(mu)/F(3)**d, F(m,3**max(d,0))


def replay(report,nonbinary=False):
    words=[BITS['P'], (1,1,1,0,0) if nonbinary else BITS['Q']]
    for row in report['folds']:
        mu=row['mu']; states={tuple(s) for s in row['states']}
        require(mu>0 and mu%2 and mu%3, 'normalized slope class')
        for s in states:
            for word in words:
                t=emit(mu,s,word)
                require(t in states, 'complete listed core closure')
                actual,out=LIB['emit'](affine(mu,s),word)
                require(actual==affine(mu,t), 'independent Fraction transition')
                require(LIB['compose'](actual,LIB['affine'](word))==
                        LIB['compose'](LIB['affine'](out),affine(mu,s)), 'incident affine equation')
        for w in product(words,repeat=report['memory']):
            word=sum(w,())
            require(len({emit(mu,s,word) for s in states})==1, 'every lookback context synchronizes')


def species_test(core,word,contexts):
    seen={(s,'init') for s in core}; stack=sorted(seen)
    while stack:
        state,last=stack.pop()
        moves=[('P',BITS['P']),('Q',BITS['Q'])]
        if last in contexts: moves.append(('R',bits(word)))
        for tag,source in moves:
            t=emit(323,state,source)
            if abs(t[0])>60 or abs(t[1])>10**60:
                return 'escaped box',None
            node=t,tag
            if node not in seen:
                seen.add(node);stack.append(node)
            if len(seen)>1000:
                return 'state cap',None
    return 'closed',sorted({s for s,last in seen})


def main():
    evidence_parser(__doc__).parse_args()
    compiler=shutil.which('clang++') or shutil.which('c++')
    require(compiler is not None, 'C++17 compiler available')
    out=HERE/'output';out.mkdir(exist_ok=True)
    exe=out/'lookback_five'
    subprocess.run([compiler,'-std=c++17','-O3','-fsanitize=signed-integer-overflow',
                    '-fno-sanitize-recover=signed-integer-overflow',str(HERE/'util/lookback_five.cpp'),
                    '-o',str(exe)],check=True)
    reports=[]
    for name,args in [('memory4.json',['4']),('memory5.json',['5']),
                      ('memory5_nonbinary.json',['5','nonbinary'])]:
        result=subprocess.run([str(exe),*args],check=True,text=True,capture_output=True)
        report=json.loads(result.stdout)
        expected=json.loads((HERE/'assets'/name).read_text())
        require(report==expected, 'complete endpoint classification '+name)
        replay(report,len(args)>1)
        reports.append(report)
        print(name, report['raw_candidates'],report['filtered_seeds'],len(report['folds']))
    core=next({tuple(s) for s in row['states']} for row in reports[1]['folds'] if row['mu']==323)
    species=json.loads((HERE/'assets/species323.json').read_text())
    require(len(species)==183, 'complete declared species-test domain')
    for row in species:
        status,states=species_test(core,row['word'],row['contexts'])
        require(status==row['status'], 'bounded species outcome')
        if status=='closed':
            require([list(s) for s in states]==row['states'], 'full closed species graph')
    return LIB['CHECK'].finish()


if __name__=='__main__':
    raise SystemExit(main())
