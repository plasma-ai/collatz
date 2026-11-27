"""Exact shortcut-map blocks for a prescribed complete (K,A) return.

Each table records every parity class, not a trajectory cutoff. The affine
table uses T_1; multiplying by odd c conjugates its residue labeling.
"""
from phase_seeds import decode, require


class BlockDecoder:
    def __init__(self,c,k,a,h=16):
        require(c>0 and c%2==1, 'positive odd forcing')
        self.c,self.k,self.a,self.h=c,k,a,h
        self.tables={}
        for bits in {h,a%h}-{0}:
            mask=(1<<bits)-1
            rows=[]
            for r in range(1<<bits):
                x=r;b=0;j=0
                for i in range(bits):
                    if x%2:
                        x=(3*x+1)//2;b=3*b+(1<<i);j+=1
                    else:x//=2
                require((3**j*r+b)>>bits==x,'unit affine table')
                rows.append((3**j,c*b,j))
            self.tables[bits]=(mask,pow(c,-1,1<<bits),rows)
        self.sequence=[h]*(a//h)+([a%h] if a%h else [])

    def accepts(self,x):
        if x<=0 or x%2==0:return False
        seed=x;nodd=0;remaining=self.a
        for bits in self.sequence:
            mask,inv,rows=self.tables[bits]
            m,b,j=rows[(x*inv)&mask]
            x=(m*x+b)>>bits
            nodd+=j;remaining-=bits
            if nodd>self.k or nodd+remaining<self.k:return False
        return nodd==self.k and x==seed


def crosscheck():
    from phase_seeds import source
    cases=[(1,2,2),(1,1,2,2,2),tuple(map(int,'111111324')),
           tuple(map(int,'112111121212222222222'))]
    tested=0
    for w in cases:
        d,g,c,xs=source(w);k,a=len(w),sum(w)
        bd=BlockDecoder(c,k,a,h=8)
        for x in list(range(1,4000,2))+xs+[c+xs[i]-xs[j] for i in range(k) for j in range(k)]:
            require(bd.accepts(x)==(decode(x,c,3,k,a) is not None),'independent odd/shortcut decoders agree')
            tested+=1
    return tested
