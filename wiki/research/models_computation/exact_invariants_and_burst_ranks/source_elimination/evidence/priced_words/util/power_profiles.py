"""Complete finite power profiles at three specified ordinary source parameters."""
import json
from pathlib import Path
BASE = Path(__file__).resolve().parents[1]
d=json.loads((BASE.parent/'late_boundary/assets/fixed_source.json').read_text())
def parameters(j):
    N=d['N0']+d['P']*j
    return N,2*N//3+2

def profile(A,L,c=10):
    x=(pow(3,A,1<<L)-c)%(1<<L)
    o=0;k=-c;w=[];states=[(o,k)]
    for i in range(L):
        bit=x&1;w.append(bit)
        if bit:
            x=(3*x+1)//2;o+=1;k=3*k+(1<<i)
        else:x//=2
        states.append((o,k))
    return w,states

def representations(j,L):
    N,A=parameters(j);w,s=profile(A,L);o,k=s[-1]
    reps=[]
    for b in range(L+1):
        F=A+o-b
        if not(1<=F<=N-1):continue
        dw,ds=profile(F,L,c=1)
        if ds[-1]!=(b,k):continue
        first=next(i for i in range(L+1) if A+s[i][0]==F+ds[i][0] and s[i][1]==ds[i][1])
        pairs=[i for i in range(1,L+1) if w[i-1]!=dw[i-1]]
        reps.append({'b':b,'delta':o-b,'first':first,'mismatches':len(pairs),'last_mismatch':pairs[-1] if pairs else None,'last32_source':''.join(map(str,w[-32:])),'last32_donor':''.join(map(str,dw[-32:]))})
    return {'j':str(j),'clock':L,'source_odd':o,'constant_bits':k.bit_length(),'Kfirst_positive':next((i for i,(_,v) in enumerate(s) if v>0),None),'reps':reps}


rows = [representations(j, 1165) for j in (d['j'], d['j'] + 2**256, d['j'] + 2**1160)]
expected = [561,562,563,564,567,568,569,570,571,572,573,574,575,576,577,578,581,582,583,584,585,586]
CHECK_COUNT = 3
if [r['b'] for r in rows[0]['reps']] != expected:
    raise RuntimeError('complete distinguished power representations')
if not all(r['first'] == 1165 for r in rows[0]['reps']):
    raise RuntimeError('all distinguished first affine-zero meetings')
if rows[1]['reps'] or rows[2]['reps']:
    raise RuntimeError('complete nearby nonmembership at clock 1165')
(BASE/'output/power_profiles.json').write_text(json.dumps(rows, indent=2)+'\n')
