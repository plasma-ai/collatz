"""Complete fixed-floor inverse covers followed by native replay.

Unlike an unrestricted source query, these certify only prefixes with
every pre-edge odd integer at least x/R.  Candidate generation never
accepts a nonnative transition. Uses a retained 64-bit-source C replayer
with an exact large-integer fallback; all hits are replayed here as well.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]/'output'/'construction'
from fractions import Fraction
import argparse
import json
import re
import subprocess
import sys
import time

from .windows_checks import compile_replays, OUT as REPLAY_OUT
from .floor_windows import chain, cover_cell, bound, require

HERE=OUT


def B(n):
    K=n.bit_length()
    A=0
    while A<K and n!=1:
        v=3*n+1
        a=(v&-v).bit_length()-1
        n=v>>a
        A+=a
    return n


def count_caps(h,J):
    out=[h+1]
    for _ in range(J-1):
        out.append((3**out[-1]-2).bit_length())
    return out


def L(z):
    t,p=1,3
    while p<z+2:
        t,p=t+1,3*p
    return t


def windows(z,U,h,J,R):
    lo,hi=max(3,(1<<h)+1),min(z,U,(1<<(h+1))-1)
    if hi<lo:
        return
    caps=count_caps(h,J)
    Tmax=sum(caps)
    require(R*Tmax<3*(1<<h),'large-height domain')
    Tlo=(J-1)*L(lo)+L(z)
    if L(z)>caps[-1]:
        return
    for T in range(Tlo,Tmax+1):
        G=bound(h,T,R)
        D=3**T
        Amin=max(J*(h+1),T,(D*lo//z).bit_length())
        Amax=(D*(hi*G.denominator+G.numerator)//(z*G.denominator)).bit_length()-1
        for A in range(Amin,Amax+1):
            a,b=cover_cell(z,h,T,A,R,U)
            if a<=b:
                yield dict(h=h,T=T,A=A,lo=a,hi=b,candidates=(b-a)//2+1)


def query(z,U,J,R,tag,plan=False):
    require(1<z<2**64 and U<=z,'replayer source/target interface')
    start=time.monotonic()
    small_h=[]
    ws=[]
    for h in range(1,U.bit_length()):
        if R*sum(count_caps(h,J))>=3*(1<<h):
            small_h.append(h)
        else:
            ws.extend(windows(z,U,h,J,R))
    row=dict(z=z,U=U,J=J,R=R,rows=len(ws),
             entries=sum(r['candidates'] for r in ws),small_heights=small_h)
    if plan:
        return row
    small_hits=[]
    small_tested=0
    for h in small_h:
        for x in range(max(3,(1<<h)+1),min(U,(1<<(h+1))-1)+1,2):
            n=x
            small_tested+=1
            for _ in range(J):
                n=B(n)
                if n<x:
                    break
            else:
                if n==z:
                    rr=chain(x,J)
                    if len(rr)==J and max(r['R'] for r in rr)<=R:
                        small_hits.append(x)
    path=HERE/(tag+'.txt')
    path.write_text(''.join(f"{r['lo']} {r['hi']} {r['T']} {r['A']}\n" for r in ws))
    proc=subprocess.run([str(REPLAY_OUT/'many'),str(z),str(path),str(J)],
                        text=True,capture_output=True,check=True)
    (HERE/(tag+'_replay.txt')).write_text(proc.stdout+proc.stderr)
    lines=proc.stdout.splitlines()
    require(bool(lines) and lines[-1].startswith('DONE '),'replay completed')
    report=lines[-1].split()
    require(int(report[report.index('rows')+1])==len(ws),'all rows replayed')
    require(int(report[report.index('tested')+1])==row['entries'],'all entries replayed')
    raw_hits=sorted(set(int(x) for x in re.findall(r'^HIT (\d+)',proc.stdout,re.M)))
    hits=[]
    for x in raw_hits:
        rr=chain(x,J)
        require(len(rr)==J and rr[-1]['n']==z and all(r['n']>=x for r in rr),
                'native hit reconstruction')
        if max(r['R'] for r in rr)<=R:
            hits.append(x)
    row.update(small_tested=small_tested,raw_hits=raw_hits,
               hits=sorted(set(hits+small_hits)),seconds=time.monotonic()-start,
               replay_final=proc.stdout.splitlines()[-1])
    return row


def self_test():
    # Every native unpaid chain in this range with a specified floor must
    # occur in its exact T,A row; direct small-height cases are separate.
    rows=0
    for x in range(3,4096,2):
        rr=chain(x,4)
        for r in rr:
            if r['n']<x:
                continue
            for R in (1,2,4,16):
                if r['R']>R:
                    continue
                h=x.bit_length()-1
                if R*sum(count_caps(h,r['j']))>=3*(1<<h):
                    continue
                ws=list(windows(r['n'],x,h,r['j'],R))
                require(any(w['lo']<=x<=w['hi'] and w['T']==r['T'] and
                            w['A']==r['A'] for w in ws),(x,r,R))
                rows+=1
    print('SELF TEST',rows,flush=True)


def checks(quick=False):
    self_test()
    if quick:
        print('Reduced coverage: twelve full fixed-floor queries omitted.',flush=True)
        return
    compile_replays()
    data=json.loads((Path(__file__).resolve().parents[1]/'assets'/'floor_queries.json').read_text())
    require(len(data)==12,'twelve fixed-floor query inputs')
    heads=(2600012049341427823,3466682732455237097)
    require({(r['z'],r['U'],r['J'],r['R']) for r in data}==
            {(z,z,J,16) for z in heads for J in range(1,7)},
            'complete stated head, length, floor and cutoff domain')
    for spec in data:
        tag=f"floor_{spec['R']}_J{spec['J']}_{spec['z']}"
        row=query(spec['z'],spec['U'],spec['J'],spec['R'],tag)
        for key in ('entries','small_tested','hits'):
            require(row[key]==spec[key],('exact fixed-floor query',key,spec,row))
        print(json.dumps(row),flush=True)
