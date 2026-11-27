"""Six-weight integrated endpoint phase: exact first tests, not a proof.

All finite profiles and all comparison signs are exact. Full positive source
fibres are counted; above the base period only the necessary endpoint window
is constructed. At small depths direct ordinary sources independently check it.
"""
from __future__ import annotations

from fractions import Fraction as Q
import numpy as np

BASE=13
NMAX=22
CHUNK=200_000


def advance(z, modulus, length, weight=6):
    zn=np.zeros(length,dtype=np.int64)
    for lo in range(0,length,CHUNK):
        x=np.arange(lo,min(length,lo+CHUNK),dtype=np.int64)
        ep=2*x
        if modulus:
            ep%=modulus
        row=z[ep].copy()
        odd=x%3==2
        op=(2*x[odd]-1)//3
        if modulus:
            op%=modulus
        row[odd]+=weight*z[op]
        zn[lo:lo+len(x)]=row
    return zn


def bigsum(z,x=None):
    ans=0
    for shift in range(0,64,16):
        limb=(z>>shift)&65535
        if x is not None:
            limb=limb*x
        ans+=int(limb.sum())<<shift
    return ans


def win(n):
    for h in range(n+1):
        p=3**h
        if p>2**n:
            j=p.bit_length()-n
            yield h,j,j*p,(j*p-1)//2**n


def hinge(z,A,D):
    radius=(A-1)//D
    x=np.arange(1,radius+1,dtype=np.int64)
    vals=z[1:radius+1]
    return A*bigsum(vals)-D*bigsum(vals,x)


def b2(t):
    u=t-t.numerator//t.denominator
    return u*u-u+Q(1,6)


def word_phases(n):
    words=[(1,1,0)]
    for _ in range(n):
        new=[]
        for r,q,h in words:
            re=(r+(q if r%2 else 0))//2
            ro=(3*(r+(q if r%2==0 else 0))+1)//2
            new.extend(((re,q,h),(ro,3*q,h+1)))
        words=new
    return words


def run():
    tables=[np.ones(1,dtype=np.int64)]
    moment=[]
    for n in range(1,BASE+1):
        tables.append(advance(tables[-1],3**(n-1),3**n))
        q=3**n
        positive=np.concatenate((tables[n][1:],tables[n][:1]))
        x=np.arange(1,q+1,dtype=np.int64)
        P=bigsum(positive)
        An=Q(P,2)-Q(bigsum(positive,x),q)
        S=bigsum(positive[::2])-bigsum(positive[1::2])
        if P!=9**n:
            raise AssertionError('complete-period mass')
        if n>1:
            prev=moment[-1]
            expected=Q(7,2)*Q(prev['A'])+Q(5,4)*prev['S']-3**(n-1)
            if An!=expected:
                raise AssertionError(('ordered first moment update',n,An,expected))
        moment.append(dict(n=n,A=str(An),S=S,P=P))

    rows=[]
    independent=0
    phase_checks=0
    for n in range(1,NMAX+1):
        windows=list(win(n))
        width=max(row[3] for row in windows)+1
        if n<=BASE:
            z=tables[n]
        else:
            z=tables[BASE]; modulus=3**BASE
            for k in range(BASE+1,n+1):
                z=advance(z,modulus,width*2**(n-k))
                modulus=0
        if n<=7:
            # m/2^n <= T^n(m); this source range is complete for x<width.
            direct=[0]*width
            for m in range(1,2**n*(width-1)+1):
                x=m;o=0
                for _ in range(n):
                    if x%2:
                        x=(3*x+1)//2;o+=1
                    else:
                        x//=2
                if x<width:
                    direct[x]+=6**o
            if any(direct[x]!=int(z[x]) for x in range(1,width)):
                raise AssertionError('independent positive-source reconstruction')
            independent+=width-1
        for h,j,A,radius in windows:
            H=hinge(z,A,2**n)
            D=A*6**h
            R=Q(A,2**n)
            bulk=Q(3**n,2)*R*R
            row=dict(n=n,h=h,j=j,R=str(R),H_num=H,denominator=D,
                     passes=2*H < D,ratio=str(Q(H,D)),
                     bulk_ratio=str(bulk/(R*6**h)))
            rows.append(row)
            if n<=9:
                exact=Q(0)
                ordered=Q(0)
                oscillatory=Q(0)
                for r,q,o in word_phases(n):
                    ordered+=6**o*(Q(1,2)-Q(r,q))
                    oscillatory+=6**o*Q(q,2)*(b2(Q(r,q))-b2((R-r)/q))
                exact=bulk+R*ordered+oscillatory
                if exact!=Q(H,2**n):
                    raise AssertionError(('signed phase identity',n,h,exact,Q(H,2**n)))
                row['ordered']=str(R*ordered)
                row['oscillatory']=str(oscillatory)
                phase_checks+=1
    output=dict(rows=rows,moment=moment,independent_endpoints=independent,
                signed_phase_checks=phase_checks)
    if not all(row['passes'] for row in rows):
        raise ValueError('literal six-weight window failure')
    return output
