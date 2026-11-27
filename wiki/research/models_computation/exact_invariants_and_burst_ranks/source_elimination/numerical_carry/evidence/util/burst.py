"""Symbolic original-bank calibration without expanding a giant exponent."""
from fractions import Fraction as F

count=0
def need(p,msg):
    global count
    count+=1
    if not p: raise RuntimeError(msg)

def residues(a,b,N,m):
    den=a.denominator*b.denominator
    aa=int(a*den);bb=int(b*den)
    value=(aa*pow(2,N,m*den)+bb)%(m*den)
    need(value%den==0,'integral affine endpoint')
    return value//den

def apply(row,w,N):
    a,b=row
    for x in w:
        need(residues(a,b,N,2)==(x=='O'),'native symbolic letter')
        if x=='O':a,b=3*a/2,(3*b+1)/2
        else:a,b=a/2,b/2
    return a,b

def test(t):
    N=527+243*2**3940*t
    n=(F(512,729),F(-1129,729))
    q=(F(4096,6561),F(-12677,6561))
    c=(F(1024,6561),F(-1529,6561))
    original_mod9=residues(*n,N,9)
    need(original_mod9==(8-t)%9,'original ternary guard')
    native_q=(4096*pow(2,N,6561)-12677)%6561==0
    if not native_q:
        return {'t':str(t),'N_bits':N.bit_length(),'original_mod9':original_mod9,
                'OOE_donor_integral':False,'failure':'whole 3^8 divisor fails before native replay'}
    need(apply(q,'OOE',N)==n,'known exact whole-original payer')
    gap=n[0]-q[0],n[1]-q[1]
    need(gap[0]>0 and gap[0]*2**527+gap[1]>0,'strict original price uniformly N>=527')
    need(q==(4*c[0],4*c[1]-1),'b=2 original bank coordinate')
    need(residues(*c,N,2)==1,'maximal donor O run exactly 2')
    Y=apply(q,'OO',N)
    need(Y==(2*n[0],2*n[1]),'donor burst exit is 2n')
    U='OOOOEOOOEE'
    Z=apply(Y,'E'+U,N)
    need(Z==(F(3,2),F(-1)),'tail reaches next long native odd run')
    # O^(N-1)(3*2^(N-1)-1)=3^N-1, with all letters native.
    # G=E U O^(N-1): s=N+10, v=N+6, B=2258*3^N-2^(N+10).
    # In (D), both sides reduce to 1529*3^N, not zero.
    need(2258-3**6==1529,'nonzero numerical defect coefficient')
    need(3**8*c[0]==1024 and 3**8*c[1]==-1529,'full donor divisor identity')
    return {'t':str(t),'N_bits':N.bit_length(),'original_mod9':original_mod9,
            'OOE_donor_integral':True,'b':2,'c_mod81':residues(*c,N,81),
            'q_coefficients':[str(x) for x in q],
            'c_coefficients':[str(x) for x in c],
            'source_clock':'N+9','donor_clock':'N+12',
            'donor_tail':'E OOOOEOOOEE O^(N-1)',
            'tail_length':'N+10','tail_odd_count':'N+6',
            'ordinary_tail_carry':'2258*3^N-2^(N+10)',
            'numerical_defect':'1529*3^N'}
