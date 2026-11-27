"""Enumerate the complete declared bands and certify moment failures exactly."""
from fractions import Fraction
from pathlib import Path
import json
import subprocess
UTIL=Path(__file__).resolve().parent
OUT=UTIL.parent/'output'
OUT.mkdir(exist_ok=True)
P=80;S=1<<P
subprocess.run(['cc','-O2','-std=c11',str(UTIL/'late_moment_tokens.c'),'-o',str(OUT/'late_moment_tokens')],check=True)
raw=subprocess.run([str(OUT/'late_moment_tokens')],check=True,capture_output=True,text=True).stdout
(OUT/'late_moment_tokens.out').write_text(raw)

def iroot(a,n):
    if not a:return 0
    x=1<<((a.bit_length()+n-1)//n)
    while True:
        y=((n-1)*x+a//x**(n-1))//n
        if y>=x:
            if not x**n<=a<(x+1)**n:raise RuntimeError('root check')
            return x
        x=y

def coeff(m,t,o,q):
    e=int(14*q);v=0;a=m+1
    while a%3==0:a//=3;v+=1
    num=(3**(e*o))<<(56*v+40*P)
    den=(m+1)**70*2**(e*t)
    r=iroot(num//den,40)
    if not r**40*den<=num<(r+1)**40*den:raise RuntimeError('power enclosure')
    return r,r+1

def win(x):
    h=max(1,x.bit_length()-1);o=0
    for _ in range(h):
        if x&1:x=(3*x+1)//2;o+=1
        else:x//=2
    return x,h,o

rows={21:[],22:[]};counts={}
for row in raw.splitlines():
    a=row.split()
    if a[0]=='COUNT':counts[int(a[1])]=int(a[2]);continue
    H,z,t,o,x,tt,oo,y,keep=map(int,a[1:]);xx=z;t0=o0=0
    for _ in range(6):
        xx,h,j=win(xx);t0+=h;o0+=j
        if xx<=z//2:raise RuntimeError('unlabelled killed path')
    yy,h,j=win(xx)
    if (xx,t0,o0,yy,t0+h,o0+j,int(yy>z//2))!=(x,t,o,y,tt,oo,keep):raise RuntimeError('token replay')
    rows[H].append((z,t,o,tt,oo,keep))
for H in rows:
    if len(rows[H])!=counts[H]:raise RuntimeError('enumeration count')
report=[]
for H,q in ((21,Fraction(2)),(22,Fraction(2)),(22,Fraction(3,2))):
    before=[0,0];after=[0,0]
    for z,t,o,tt,oo,keep in rows[H]:
        lo,hi=coeff(z,t,o,q);before[0]+=lo;before[1]+=hi
        if keep:
            lo,hi=coeff(z,tt,oo,q);after[0]+=lo;after[1]+=hi
    low=after[0]-before[1];high=after[1]-before[0]
    if low<=0:raise RuntimeError('moment nonexpansion not refuted')
    r=dict(H=H,q=str(q),age=6,enumerated_sources=1<<H,survivors=counts[H],denominator=S,
           lower_numerator=low,upper_numerator=high,lower=float(Fraction(low,S)),
           upper=float(Fraction(high,S)),ratio_lower=float(Fraction(after[0],before[1])),
           ratio_upper=float(Fraction(after[1],before[0])))
    brackets={(21,Fraction(2)):('1.3852840658216','1.3852840658218'),
              (22,Fraction(2)):('1.9126365105712','1.9126365105715'),
              (22,Fraction(3,2)):('1.0649619073550','1.0649619073553')}
    lo_text,hi_text=brackets[H,q]
    if not Fraction(lo_text)<=Fraction(after[0],before[1])<=Fraction(after[1],before[0])<=Fraction(hi_text):
        raise RuntimeError('displayed rational enclosure')
    r['decimal_enclosure']=[lo_text,hi_text]
    report.append(r);print(json.dumps(r,sort_keys=True))
# Check the weighted two-window identity symbolically, with outgoing coefficients.
eta=Fraction(21,20);c=Fraction(4,5)
for N in range(33):
    left={i:(1-c*eta**2)*eta**i for i in range(N)}
    right={}
    def add(i,v):right[i]=right.get(i,Fraction())+v
    add(0,1);add(1,eta);add(N,-eta**N);add(N+1,-eta**(N+1))
    for g in range(N):add(g+2,eta**(g+2));add(g,-c*eta**(g+2))
    if any(left.get(i,0)!=right.get(i,0) for i in set(left)|set(right)):raise RuntimeError('weighted boundary')
if not eta**20*Fraction(3,4)**7<1:raise RuntimeError('unpaid 1,2 cycle')
if not 3**7<2**12:raise RuntimeError('lost head exponent margin')
(OUT/'exact_moments.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS exact moments, 33 finite weighted boundaries, native positive cycle, and exponent margin')
