"""Exact native projection and multiscale kernel checks."""
from fractions import Fraction

def require(p,m):
    if not p: raise ArithmeticError(m)

def run():
    rows=[]

    states=[(0,0)]
    scale=2**64
    for L in range(1,13):
        M0=8**(L-1)
        states=[(z+((-v-e)%8)*M0,
                 (9*v+9**L*((-v-e)%8)+e)//8)
                for z,v in states for e in (0,1)]
        M=8**L
        zs=sorted(z for z,v in states)
        require(len(set(zs))==2**L,'distinct cylinders')
        require(zs[0]==0 and zs[-1]==M-1,'constant atoms')
        # At every lower scale, the projected residues are exactly the prefix set.
        for k in range(L+1):
            require(len({z % 8**k for z in zs})==2**k,'projected cardinality')
        if L<4: continue
        D=2**(L-1)
        for Y in (7,zs[1]):
            ds=[min(abs(z-Y),M-abs(z-Y)) for z in zs[1:-1]]
            delta=min(ds)
            if delta==0:
                rows.append({'L':L,'Y':Y,'delta':0,'separation_applies':False})
                continue
            k=0
            while 8**(k+1)<=delta: k+=1
            U=sum(min(scale,(scale*D*D+d*d-1)//(d*d)) for d in ds)
            B=Fraction(32*4**L,31*32**k)
            require(Fraction(U,scale)<=B,'finite tail bound including rounding')
            for j in range(k,L):
                count=sum(8**j<=d<8**(j+1) for d in ds)
                require(count<=2**(j+2),'annular count')
            rows.append({'L':L,'Y':Y,'delta':delta,'k':k,
                         'bound':[B.numerator,B.denominator],
                         'dyadic_upper':[U,scale],
                         'separation_applies':True,'bound_below_one':B<1})
    return rows
