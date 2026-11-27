"""Exact finite record-minimum construction and two attempted induction tests."""
from pathlib import Path
from fractions import Fraction
import json

ROOT=Path(__file__).resolve().parent.parent / "output"
N=16384

def need(p,msg):
    if not p: raise RuntimeError(msg)

def T(n): return (3*n+1)//2 if n&1 else n//2

def height(n):
    d=((n+1)&-(n+1)).bit_length()-1
    return (1<<d)*((n+1)>>d)**9

# S[n] is found through previously decided smaller first-exit records.
S=[0]*(N+1); odds=[0]*(N+1); steps=[0]*(N+1)
for n in range(1,N+1):
    if n&1:
        S[n]=(3*n+1)//2; odds[n]=steps[n]=1
    else:
        u=n//2; p=0; length=1
        while 0<u<n:
            p+=odds[u]; length+=steps[u]; u=S[u]
        if u>n: S[n]=u; odds[n]=p; steps[n]=length
        else: S[n]=0

# R uses complete source labels under min, rather than exponentially weighted energy.
R=[0]+[height(n) for n in range(1,N+1)]
origin=list(range(N+1))
for n in range(1,N+1):
    z=S[n]
    if z<=N and z>n and R[n]<R[z]: R[z]=R[n]; origin[z]=origin[n]

# Direct finite interval replay verifies the definition, including all proper-prefix guards.
for n in range(1,513):
    x=n; seen=set(); p=0; t=0
    while x<=n and x not in seen:
        seen.add(x); p+=x&1; t+=1; x=T(x)
    expected=x if x>n else 0
    need(S[n]==expected,'finite record edge mismatch')
    if expected: need((odds[n],steps[n])==(p,t),'full clock mismatch')

# Independent source enumeration, stopped immediately on leaving the finite window.
R2=[0]+[height(n) for n in range(1,N+1)]
for y in range(1,513):
    x=y; top=y; seen=set()
    while x<=N and x not in seen:
        seen.add(x)
        if x>=top:
            top=x; R2[x]=min(R2[x],height(y))
        x=T(x)
# Check exactly the endpoint domain whose every possible source was enumerated.
need(R[:513]==R2[:513],'record-min source labels differ')

# A no-decrease record path can still terminate: omit cemetery at your peril.
plateau=[]; n=31
while n and n<=N:
    plateau.append(dict(n=n,minimum=R[n],origin=origin[n],next=S[n]))
    n=S[n]
need(plateau[-1]['next']==0,'31 record path must terminate in the finite interval')
need(all(r['minimum']==32 for r in plateau),'31 strict-rank-drop counterexample')

# All-odd source bursts defeat a bounded number of record steps before rank drop.
# This finite panel only tests the witnesses; the unrestricted statement needs a proof.
bursts=[]
for D in range(2,9):
    y=(1<<D)-1; n=y; row=[]
    for i in range(D+1):
        if n>N: break
        row.append([n,R[n],origin[n]])
        n=T(n)
    bursts.append(dict(D=D,rows=row))

# A local prefix payment cannot pay the original source in this explicit AP lift.
transport=json.loads((ROOT/'first_tests.json').read_text())['cylinder_transport']
for row in transport:
    n,k,g,z,y=(row[k] for k in ('n','k','g','z','y'))
    x=y; path=[y]
    for bit in '10'*k+'1'+'0'*(g-1):
        need(x%2==int(bit),'AP path parity'); x=T(x); path.append(x)
    need(x==n and min(map(height,path))==height(n),'AP original-budget minimum')

# Geometric births: exact dyadic profile on a new small finite comparison window.
M=1024
energy=[Fraction(0) for _ in range(M+1)]
for n in range(1,M+1):
    energy[n]+=Fraction(1,1<<n)
    z=S[n]
    if n<z<=M:
        energy[z]+=Fraction(3**(2*odds[n]),1<<(2*steps[n]))*energy[n]
# Keep the scalar energy distinct from R and from proper height J.
need(energy[8]==Fraction(2977,4096),'scalar versus min recurrence calibration')

def inverse2_log_lower(z):
    # R >= floor(log_2 z) is an experiment, never an infinite conclusion.
    return z.bit_length()-1
viol=[(z,R[z]) for z in range(3,N+1) if R[z]<inverse2_log_lower(z)]
report=dict(bound=N,independent_edge_checks=512,independent_source_checks=512,
            source31_record_plateau=plateau,odd_burst_panel=bursts,
            logarithmic_candidate_violations=viol,
            finite_scalar_max=max((str(energy[z]),z) for z in [8]),
            low_rank_record_maxima={str(B):max(z for z in range(1,N+1) if R[z]<=B)
                                    for B in (2,4,8,16,32,64,128,256,512,1024)})
(ROOT/'record_minimum.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='odd_burst_panel'},indent=2))
