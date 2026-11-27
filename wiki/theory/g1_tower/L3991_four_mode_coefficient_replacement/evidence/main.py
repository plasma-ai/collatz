"""Rebuild complete four-mode replacement certificates and scope controls.

Run from the repository root with uv run --no-sync python and this path.
Default: all 245 singular windows d=3..24,b=1..33, literal head recurrences,
integer Smith checks, rational inverse checks, shifted boundary certificates,
complete polynomials and the dyadic Schur obstruction; about four minutes.
--quick uses d<=10,b<=12 and small boundary windows, retaining both grammar
controls and the non-Hankel Schur witness. No cached success output is read.
"""
import json
import math
import random
import sys
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpz_mat
from tools import evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(HERE / 'util'))
from proof_checks import checker, require
from inverse_modular import matrix, run, smith_values, smith_values_unscaled
from inverse_bound import h4, vq, run as rational_inverse
from literal_checks import paired_heads, mode, dp
from dyadic_states import initial, at, decimate, shift, hankel
from minors import W, vp, heads, detval, eta0, headlower


def certify(d,b,extra=32):
    row=run(d,b,extra)
    require(row['complete'], 'all weighted Smith valuations determined')
    row['valuation']=sum(row['pivots'])-22*d*(d-1)
    row['tau']=row['valuation']-eta0(d,b)
    row['margin']=10*b-3-row['defect']
    require(row['margin']>0,'sufficient coefficientwise replacement margin')
    if d>=3:
        require(row['defect']<=row['tau']-6*b-10,'Cramer bound')
        row['simple_window']=row['tau']<16*b+7
    return row


def main():
    args=evidence_parser(__doc__).parse_args()
    output=HERE/'output';output.mkdir(exist_ok=True)
    rng=random.Random(3991)
    smith_checks=0
    for n in range(1,9):
        for _ in range(10):
            a=[[rng.randint(-1000,1000)*3**rng.randrange(12) for _ in range(n)] for _ in range(n)]
            normal=fmpz_mat(n,n,[x for row in a for x in row]).snf()
            expected=sorted(vp(int(normal[i,i]),3) for i in range(n))
            fast,done=smith_values(a,100);slow,done2=smith_values_unscaled(a,100)
            require(done and done2 and fast==slow==expected,'integer Smith cross-check')
            smith_checks+=1
    alpha=dp.gd.heads(20)
    h=[alpha[k]*fmpq(3)**(16*k*k+37*k)/fmpq(2)**(40*math.comb(k,2))/(fmpq(7,5)*fmpq(2)**(77*k+6)) for k in range(21)]
    for k in range(1,21):
        delta=fmpq(3)**(32*k+21)/fmpq(2)**(40*k+37)
        require(h[k]==h4(k)+delta*h[k-1],'complete rational head recurrence')
        require(vq(h[k]-h4(k))==32*k+21,'exact omitted constant valuation')
        slope=fmpq(27)*fmpq(3)**(16*k*k+37*k)/fmpq(2)**(40*math.comb(k,2))/(fmpq(7,5)*fmpq(2)**(77*k+6))
        require(vq(slope)==16*k*k+37*k+3 and vq(slope)>=32*k+24,'original variable coefficient bound')
        w=3-(k-1).bit_count()%2
        explicit=7*2**(42+30*k)-17*2**(19+20*k)*3**(13+6*k)+7*2**(18+10*k)*3**(14+16*k)*w-17*3**(24+22*k)*w
        require(7*fmpq(2)**(42+30*k)*h4(k)==explicit,'integer four-mode height identity')
    windows=[(d,b) for d in range(3,11 if args.quick else 25) for b in range(1,13 if args.quick else 34) if W(b-1,d-2)==0]
    P=1536;literal=heads(max(b+2*d-2 for d,b in windows),P)
    records=[]
    for d,b in windows:
        row=certify(d,b)
        full=detval([[literal[b+i+j] for j in range(d)] for i in range(d)],3,P)
        require(full is not None and full==row['valuation'],'complete literal head matches four-mode certificate')
        records.append(row)
    if not args.quick:
        require(len(records)==245 and sum(z['simple_window'] for z in records)==148,'exact singular window coverage')
    rational_pairs=[(3,1),(8,17)] if args.quick else [(3,1),(8,17),(16,17),(24,33),(32,3),(48,65)]
    for d,b in rational_pairs:
        require(certify(d,b)['defect']==rational_inverse(d,b)['defect'],'exact rational inverse cross-check')
    boundaries=[(16,17),(24,33)] if args.quick else [(16,17),(24,33),(48,65),(64,129),(96,129),(41,177),(24,34),(48,66),(128,1),(127,1),(129,1),(130,1),(66,3)]
    boundary_records=[certify(d,b) for d,b in boundaries]
    controls=[]
    for e in [0,1]:
        complete=paired_heads(14,512,lambda _:e)
        for d,b in [(5,1),(6,3)]:
            trunc=fmpq_mat(d,d,[mode(b+i+j,e) for i in range(d) for j in range(d)])
            full=detval([[complete[b+i+j] for j in range(d)] for i in range(d)],3,512)
            require(trunc.det()==0 and full is not None,'constant pair-defect truncation failure')
            require(full==({(5,1):294,(6,3):740}[(d,b)]-2*e),'exact constant-defect valuation')
            controls.append(dict(defect=e,d=d,b=b,full=full))
    require(paired_heads(14,512,lambda k:k.bit_count()%2)==heads(14,512),'paired word and literal TM identity')
    for d in range(3,16):
        for b in [1,3,17]:
            values=[22*(b+i+j)+24+headlower(b,[k for k in range(d) if k!=i],[k for k in range(d) if k!=j]) for i in range(d) for j in range(d)]
            require(min(values)==eta0(d,b)+6*b+10,'cofactor minimization')
    polynomials=[]
    for d,b in [(6,5)] if args.quick else [(6,5),(10,8)]:
        row=certify(d,b);rec=dp.gd.run(d,b,-40,32)
        require(rec['k3']==-53*d*(b+d-1)+row['valuation'],'complete polynomial coefficient face')
        co=list(map(int,rec['primitive_coefficients']))
        require(vp(co[0],3)==0 and all(vp(c,3)>=1 for c in co[1:]),'unique constant minimum after full gcd')
        polynomials.append(rec)
    for b in [1,2,5,17]:
        state=initial(b)
        for k in range(21):
            require(at(state,k)==h4(b+k),'six-mode representation')
            for r in [0,1]:require(at(decimate(state,r),k)==at(state,2*k+r),'exact dyadic state')
        for n in [2,3,4]:
            E,O,SE=hankel(decimate(state,0),n),hankel(decimate(state,1),n),hankel(shift(decimate(state,0)),n)
            whole=hankel(state,2*n)
            require(all(E[i,j]==whole[2*i,2*j] and O[i,j]==whole[2*i,2*j+1] and SE[i,j]==whole[2*i+1,2*j+1] for i in range(n) for j in range(n)),'dyadic block identity')
    state=initial(1);E=hankel(decimate(state,0),3);O=hankel(decimate(state,1),3);SE=hankel(shift(decimate(state,0)),3)
    complement=SE-O*E.inv()*O
    difference=complement[0,2]-complement[1,1]
    require(difference!=0 and vq(difference)==89,'Schur complement is not Hankel')
    (output/'result.json').write_text(json.dumps(dict(smith_checks=smith_checks,windows=records,boundaries=boundary_records,controls=controls,polynomials=polynomials,schur_difference=str(difference)),indent=2)+'\n')
    return checker.finish()


if __name__=='__main__':raise SystemExit(main())
