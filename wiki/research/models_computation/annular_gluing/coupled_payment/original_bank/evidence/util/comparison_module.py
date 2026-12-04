"""Exact two-row polynomial-module reduction for the comparison dichotomy.

The determinant remains X^N. Distinct leading positions certify predictable
degrees, not short integer heights. Integer coefficient clearing is recorded
only as a construction bound, never as a shortest-vector result.
"""
import json
import math
import runpy
import sys
from fractions import Fraction as Fq
from pathlib import Path
import os
from flint import fmpq_poly

HERE=Path(__file__).resolve().parent
OUT = Path(os.environ["COMPARISON_OUTPUT"])
ASSETS = HERE.parent / "assets"
sys.set_int_max_str_digits(0)
guard=runpy.run_path(str(HERE/'root_guard.py'))
old=runpy.run_path(str(HERE/'native.py'))
P,Q=243,128


def need(x,msg):
    if not x:
        raise AssertionError(msg)


def degree(f):
    return f.degree()


def shape(row):
    da,db=map(degree,row)
    return (max(da,db),int(db>=da))


def integer_row(row):
    den=math.lcm(*(int(c.denominator) for f in row for c in f.coeffs()))
    ab=[[int(c*den) for c in f.coeffs()] for f in row]
    g=math.gcd(*(c for v in ab for c in v))
    return [[c//g for c in v] for v in ab]


def reduce_word(e,y=None):
    N=len(e); d=3*N//4
    XN=fmpq_poly([0]*N+[1])
    F=fmpq_poly(e)
    rows=[[XN,fmpq_poly([])],[F,fmpq_poly([1])]]
    operations=0
    while shape(rows[0])[1]==shape(rows[1])[1]:
        s=[shape(v) for v in rows]
        high=int(s[1][0]>=s[0][0])
        low=1-high
        k=s[high][1]
        shift=s[high][0]-s[low][0]
        factor=rows[high][k][s[high][0]]/rows[low][k][s[low][0]]
        mult=fmpq_poly([0]*shift+[factor])
        before=sum(2*shape(v)[0]+shape(v)[1] for v in rows)
        rows[high]=[rows[high][j]-mult*rows[low][j] for j in range(2)]
        after=sum(2*shape(v)[0]+shape(v)[1] for v in rows)
        need(after<before,'strict row-reduction measure')
        need(rows[0][0]*rows[1][1]-rows[1][0]*rows[0][1]==XN,'determinant X^N')
        operations+=1
    rows.sort(key=lambda v:shape(v)[0])
    degrees=[shape(v)[0] for v in rows]
    need(sum(degrees)==N,'sum of row degrees')
    for A,B in rows:
        residual=B*F-A
        need(all(residual[j]==0 for j in range(N)),'module relation')
    ints=[integer_row(v) for v in rows]
    evals=[]
    for (A,B),r in zip(ints,degrees):
        U=sum(b*Q**j*P**(r-j) for j,b in enumerate(B))
        V=sum(a*Q**j*P**(r-j) for j,a in enumerate(A))
        evals.append((U,V))
    need(evals[0][0]*evals[1][1]-evals[0][1]*evals[1][0]!=0,'evaluated module determinant')
    heights=[sum(map(abs,B)) for A,B in ints]
    row=dict(N=N,d=d,degrees=degrees,operations=operations,heights=heights,
             full_evaluation_rank=2 if degrees[1]<=d else 1)
    if y is None:
        y=old['native_source'](''.join(map(str,e)))
    old['path'](y,e)
    paid=[]
    for index,((U,V),r,H,(A,B)) in enumerate(zip(evals,degrees,heights,ints)):
        if r>d or H==0:
            continue
        D=P*y*U+115*V
        need(D%Q**N==0,'native module dividend')
        if D==0:
            continue
        lower=Fq(Q**N,P**(r+1)*H)
        need(lower<=y+1,'degree-height source bound')
        weighted_price=P*sum(abs(b)*Q**j*P**(r-j) for j,b in enumerate(B))
        weighted_lower=Fq(Q**N,weighted_price)
        need(abs(D)<=weighted_price*(y+1),'weighted coefficient bound')
        need(weighted_lower<=y+1 and weighted_lower>=lower,'weighted source bound')
        bits=lower.numerator.bit_length()-lower.denominator.bit_length()
        if lower<Fq(2)**bits:
            bits-=1
        wbits=weighted_lower.numerator.bit_length()-weighted_lower.denominator.bit_length()
        if weighted_lower<Fq(2)**wbits:
            wbits-=1
        paid.append(dict(index=index,degree=r,H=H,lower=str(lower),lower_floor_log2=bits,
                         weighted_price=weighted_price,weighted_lower=str(weighted_lower),
                         weighted_lower_floor_log2=wbits,
                         in_original_height_box=H<=(N+1)**2))
    row['native_source_bits']=y.bit_length()
    row['paid']=paid
    if row['full_evaluation_rank']==1:
        A,B=ints[0]
        need(degrees[0]+d<N,'collapsed low degree')
        s=next(i for i,b in enumerate(B) if b)
        need(all(a==0 for a in A[:s]),'common X valuation')
        A=A[s:]; B=B[s:]
        A=A or [0]
        row['cancelled_X_power']=s
        row['generator_A']=A
        row['generator_B']=B
        if max(e)==0:
            row['all_zero']=True
        else:
            row['root_certificate']=guard['check_generator'](B,A,e[:N-s])
    return row


def main():
    tests=[]
    tests.append(('zero','0'*40,None))
    tests.append(('alternating','01'*20,None))
    tests.append(('late-flip-alternating',('01'*20)[:-1]+'0',None))
    for p,N in [(10,84),(20,164)]:
        word=''.join(str(int(i%p==0)+int(i%(p+1)==1)) for i in range(N))
        tests.append((f'delayed-{p}',word,None))
        tests.append((f'late-flip-{p}',word[:-1]+str(1-int(word[-1])),None))
    data=json.loads((ASSETS/'height_four.json').read_text())
    tests.append(('height-four-counterword',data['word'],data['source']))
    minima=old['MINIMA']
    for rec in json.loads(minima.read_text()):
        if rec['y_steps']>=4:
            tests.append((f"minimum-{rec['y_steps']}",rec['delta_word'],rec['least_y']))
    out=[]
    for name,word,y in tests:
        row=reduce_word(list(map(int,word)),y)
        row['name']=name
        out.append(row)
        print({k:v for k,v in row.items() if k not in
               ('generator_A','generator_B','root_certificate','paid','heights')},
              'paid',[(p['degree'],p['lower_floor_log2'],p['weighted_lower_floor_log2'])
                      for p in row['paid']],flush=True)
        (OUT/'comparison_module.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    main()
