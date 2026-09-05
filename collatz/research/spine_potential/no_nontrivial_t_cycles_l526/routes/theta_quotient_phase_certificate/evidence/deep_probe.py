#!/usr/bin/env python3
"""Bounded sparse-dual search at the exact (7,5) linear-form exemplar."""
import bisect, csv, cmath, heapq, importlib.util, json, math
from pathlib import Path

P=44_835_377_399; W=203_490; JMAX=200_000; KEEP=32
ROOT=Path.cwd()
src=ROOT/'collatz/research/spine_potential/no_nontrivial_t_cycles_l526/leads/certificate_admission_price/evidence/main.py'
sp=importlib.util.spec_from_file_location('cap',src); cap=importlib.util.module_from_spec(sp); sp.loader.exec_module(cap)
cell=cap.census(7,5); S=sorted({x%P for x in cell['pins'].values()})
assert len(S)==31_939 and not any(1<=x<=W for x in S)

conv=cap.convergents(); pr,qr=conv[5]; p,q=conv[7]
aa=pow(qr,-1,pr); bb=(qr*aa-1)//pr
G=pow(2,aa,P)*pow(3,-bb,P)%P; delta=qr*p-pr*q
beta=pow(3,-1,P)*pow((pow(G,delta,P)-1)%P,-1,P)%P
zfile=ROOT/'collatz/research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/orbit_probe/z_states.tsv'
with zfile.open() as f: Z=[int(r['z']) for r in csv.DictReader(f,delimiter='\t')]
assert len(Z)==46 and Z==list(range(-22,24))
a=[beta*pow(G,z,P)%P for z in Z]

heap=[]
for j in range(1,JMAX+1):
    sq=0
    for x in a:
        r=j*x%P; r=min(r,P-r); sq+=r*r
    row=(-sq,j)
    if len(heap)<KEEP: heapq.heappush(heap,row)
    elif sq < -heap[0][0]: heapq.heapreplace(heap,row)
short=sorted([(-x,j) for x,j in heap])

def circ_dist(x,y):
    d=abs(x-y); return min(d,P-d)

rows=[]
for sq,j in short[:8]:
    T=sorted(j*c%P for c in range(1,W+1)); mind=P
    for s in S:
        x=j*s%P; k=bisect.bisect_left(T,x)
        for y in (T[k%len(T)],T[(k-1)%len(T)]): mind=min(mind,circ_dist(x,y))
    omega=2j*math.pi/P
    fs=sum(cmath.exp(omega*j*s) for s in S)
    fc=sum(cmath.exp(omega*j*c) for c in range(1,W+1))
    mean=(fs*fc.conjugate()).real/(len(S)*W)
    rows.append({'j':j,'dual_sq_numerator':sq,'dual_norm_sq':sq/(P*P),
                 'min_phase_numerator':mind,
                 'max_cosine':math.cos(2*math.pi*mind/P),'mean_cosine':mean})

out={'arithmetic':'exact integers for dual norms/min gaps; double character summaries',
     'j_range':[1,JMAX],'dimension':len(a),'source_residues':len(S),'window':W,
     'generator_G':G,'beta':beta,'endpoint_delta':delta,
     'shortest_32': [{'j':j,'sq_numerator':sq} for sq,j in short],
     'eight_uniform_phase_tests':rows}
print(json.dumps(out,indent=2,sort_keys=True))
raise SystemExit(0)
