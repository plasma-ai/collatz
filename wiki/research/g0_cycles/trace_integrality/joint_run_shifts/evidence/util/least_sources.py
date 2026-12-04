"""Recompute the bounded forcing scan and the complete K<=14 word cells."""
import json
import shutil
import subprocess
from math import gcd
from pathlib import Path
from common import HERE, states, period, rho
from controls import words
from checks import require
from least_summary import prepare, summarize, readlines, values


def main():
    compiler=shutil.which('clang++') or shutil.which('g++')
    require(compiler is not None,'a C++17 compiler is available')
    executable=HERE/'source_census'
    subprocess.run([compiler,'-std=c++17','-O3',str(Path(__file__).with_name('source_census.cpp')),
                    '-o',str(executable)],check=True)
    def run(args,output):
        print('CHECK census',*args,flush=True)
        with (HERE/output).open('w') as stream:
            subprocess.run([str(executable),*args],stdout=stream,check=True)
    run(['scan','2000','1000000','40'],'forcing_scan.jsonl')
    rows=readlines('forcing_scan.jsonl')
    require([r['b'] for r in rows]==[b for b in range(1,2001,2) if b%3],
            'all and only the 667 specified forcings')
    found=[r for r in rows if 'K' in r]
    require(len(found)==555 and len(rows)-len(found)==112,'forcing scan return counts')
    for r in found:
        b,k,e=r['b'],r['K'],r['word'];xs=states(e,b)
        require(period(e)==k and all(x.denominator==1 and x>0 and int(x)%2 for x in xs),
                'scanned source is primitive positive odd integral')
        require((min(xs),max(xs))==(r['minimum'],r['maximum']),'scanned source extrema')
        require(all(3*xs[i]+b==2**e[i]*xs[(i+1)%k] for i in range(k)),
                'scanned source literal rows')
        for t in range(2,k+1):
            three=3**t;two=1<<three.bit_length()
            require(b*t*two<=1000000*3*(two-three),'global leastness start bound')
        require(r['certified_least'] and not any(r[n] for n in ('L2667','L2669','L2671')),
                'specified grammar audit on each least cycle')
    require(all(r.get('no_nonfixed_through')==40 for r in rows if 'K' not in r),
            'unreturned forcings have only the stated finite exclusion')
    run(['cells','14'],'cells.jsonl')
    cells=readlines('cells.jsonl')
    candidates=prepare(cells)
    require(len(candidates)==73,'candidate count before the missing-density check')
    # A structurally different all-composition check of the small cells.
    for cell in cells:
        k,a=cell['K'],cell['A']
        if k>7:continue
        extrema={}
        for e in words(k,a):
            if period(e)!=k:continue
            xs,D=values(e);d=D//gcd(D,rho(e))
            mm,mn=max(xs),min(xs)
            if d in extrema:
                mm=min(mm,extrema[d][0]);mn=max(mn,extrema[d][1])
            extrema[d]=(mm,mn)
        require(extrema=={r['d']:(r['minmax_numerator'],r['maxmin_numerator'])
                         for r in cell['records']},'independent small-cell extrema')
    run(['outside',str(HERE/'outside_input.txt')],'outside.jsonl')
    summarize(cells)
