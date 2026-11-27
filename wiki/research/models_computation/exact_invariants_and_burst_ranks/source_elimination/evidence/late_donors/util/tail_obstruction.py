"""Prescribed finite native tails against a bounded power-donor repair.

For each finite tail the binary exponent lift is combined with an arbitrary
finite ordinary-anchor reserve. No one infinite ordinary survivor is inferred.
"""
from fractions import Fraction as F
from pathlib import Path
HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
OUT.mkdir(exist_ok=True)
import json
import sys

sys.path.insert(0,str(HERE.parent.parent/'source_selected/util'))
from check_frontier import lift_target,nmod

N0,P=181549864782,188286357654
A0,DA=2*N0//3+2,2*P//3

def need(ok,message):
    if not ok:raise ArithmeticError(message)

def coeff(word):
    a,c,d=1,0,1
    for bit in word:
        if bit=='1':a,c=3*a,3*c+d
        d*=2
    return a,c,d

def native(x,word):
    for bit in word:
        need(x%2==int(bit),'prescribed actual source parity')
        x=(3*x+1)//2 if bit=='1' else x//2
    return x

def exponent_lift(target,L):
    need(L>=4 and target%16==9,'source 2-adic image')
    j=0
    for k in range(L-4):
        mod=2**(k+5)
        if pow(3,A0+DA*j,mod)!=target%mod:j+=2**k
        need(pow(3,A0+DA*j,mod)==target%mod,'unique binary lift')
    return j,2**(L-4)

gamma0=F(-745,16)
phase_bounds=[]
for word in ('1101110','1110110'):
    gamma=gamma0;prefix=[]
    for bit in word:
        gamma=(3*gamma+1)/2 if bit=='1' else gamma/2
        need(gamma < -1,'entire block shadow stays below power-donor interval')
        prefix.append(str(gamma))
    need(gamma<=gamma0,'negative shadow preserved between blocks')
    phase_bounds.append({'word':word,'prefix_shadows':prefix})

rows=[]
for blocks in (1,4,16,36):
    # Include both generators; the proof also allows any finite binary code.
    word='1111'+''.join(('1101110','1110110')[i%2] for i in range(blocks))
    L=len(word);a,c,mod=coeff(word)
    residue=(-c*pow(a,-1,mod))%mod
    jb,mb=exponent_lift((residue+10)%mod,L)
    for K in (6,16,64):
        jt,mt=lift_target(27+3**K,K+1)
        j=jb+mb*((jt-jb)*pow(mb,-1,mt)%mt)
        N=N0+P*j;A=2*N//3+2
        need(nmod(j,K+1)==27+3**K,'arbitrary early reserve retained')
        need(j%mb==jb,'binary guard retained by CRT')
        need((pow(3,A,mod)-10)%mod==residue,'literal entrance exponent')
        native(residue,word)
        need(A>=4*L+6,'bounded-terminal exact leading separation')
        need(A>=33*L,'all-canonical short-clock height hypothesis')
        need(3**(2*L+4)>13*6**L,'constant-height separation')
        gamma=F(-10)
        for bit in word:
            gamma=(3*gamma+1)/2 if bit=='1' else gamma/2
            need(gamma < -1,'all source prefix shadows')
        rows.append({'blocks':blocks,'terminal_horizon':L,'K':K,
                     'j_binary_residue':jb,'j_binary_modulus':mb,'j':j,
                     'j_modulus':mb*mt,'source_word':word,
                     'misses_j1_guard':j%2**176!=1,
                     'A_height_condition':True})
out={'rows':rows,'phase_bounds':phase_bounds,
     'scope':'all prescribed finite block words lift; within each cylinder no power donor meets in post-entry clocks <=L; no infinite ordinary survivor or all-donor exclusion'}
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'cases':len(rows),'horizons':sorted({r['terminal_horizon'] for r in rows}),
                  'all_miss_new_guard':all(r['misses_j1_guard'] for r in rows),
                  'scope':out['scope']},indent=2))
