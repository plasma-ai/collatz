"""Compare independent enumerations and exercise the local lifting arithmetic."""
from math import gcd,prod,factorial,ceil
from pathlib import Path
from ast import literal_eval
from fractions import Fraction
from itertools import combinations
assert __debug__
def compare():
    case={}
    margins=[]
    six=[]
    for row in Path('seven_cert.log').read_text().splitlines():
        z=row.split()
        if z[0]=='case':
            key=int(z[1]),int(z[2])
            case[key]=int(z[5]),[]
        elif z[0]=='size':
            assert int(z[1])==len(case[key][1])+3
            margins.append(int(z[-3]))
            case[key][1].append(int(z[-1]))
        elif z[0]=='six':
            six.append((key,tuple(map(Fraction,z[1:7]))))
    assert len(six)==3 and len(case)==14
    for row in Path('seven_check.log').read_text().splitlines():
        if not row[0].isdigit():continue
        m,a,n,tail=row.split(maxsplit=3)
        k=int(m),-1 if int(a)==3 else 1
        pairs=literal_eval(tail)
        assert all((x+y)%2==0 for x,y in pairs)
        assert case.pop(k)==(int(n),[(x+y)//2 for x,y in pairs])
        assert pairs[-1]==(0,0)
    assert not case and min(margins)>0
    print('Matched 14 runs, minimum slack',min(margins),'in units of 1/3600000000')
    for (m,s),A in six:
        assert A[0]==0 and A[-1]<=Fraction(1,2*m) and sorted(set(A))==list(A)
        print('survivor',m,s,*(str(a) for a in A))
def local():
    # A generator of the dR roots has Rth power of order d, while
    # raising it to d gives a generator in the R roots.
    tested=0
    for R in range(2,81):
        for d in range(2,81):
            for a in range(1,R):
                if gcd(a,R)>1:continue
                j=next(i for i in range(a,d*R,R) if gcd(i,d*R)==1)
                assert j%R==a and gcd(j,d)==1
                tested+=1
    print('primitive lift exponent tests',tested)
    for d in range(2,301):
        for t in range(d):
            assert t*(d-t)<=d*((d+3)//4)
            assert 81**((d+3)//4)<=9**d
    for s in range(4,8):
        B=[2,450]
        for k in range(4,s):B.append((2**s-1)**(k-1)*prod(B))
        M=1575 if s==4 else sum(B[1:])
        print('support',s,'M',M)
if __name__=='__main__':
    compare()
    local()
