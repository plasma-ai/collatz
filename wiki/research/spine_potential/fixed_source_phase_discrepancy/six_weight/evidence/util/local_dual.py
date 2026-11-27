"""First test of removing suffix availability from the source-slot dual."""
from fractions import Fraction as Q
from .phase import win
from .capacity import benefit
from .matching import setup



def run(n):
    fixed,cells,actual,slots,eligible=setup(n)
    rows=[];common=3**n;L=2**(n-1)
    for h,j,A,Rint in win(n+1):
        D=2**(n+1);den=A*6**h
        base=sum(benefit(*w,A,D) for w in fixed)
        total=base;witness=[]
        for jj,key,source in slots:
            best=0;choice=None
            for o in (jj,jj+1):
                if o>=n-2:continue
                q=3**o
                delta=L*3**(n-jj-1) if o==jj+1 else 0
                numerator=(key+delta)*q
                denominator=2**n*common
                lower=(numerator+denominator-1)//denominator
                bit=max(0,q.bit_length()-n)
                lower=max(lower,(max(2,bit)*q+2**(n+1)-1)//2**(n+1),1)
                for parity in (0,1):
                    r=lower+(parity-lower)%2
                    if o and r%3==0:r+=2
                    if r>q:continue
                    value=benefit(r,q,o,A,D)
                    if value>best:best=value;choice=(r,q,o)
            total+=best
            if best:witness.append([source,jj,key,*choice,best])
        row=dict(n=n,h=h,ratio=str(Q(total,den)),passes=2*total<den,
                 source_majorants=witness)
        rows.append(row)
    return rows
