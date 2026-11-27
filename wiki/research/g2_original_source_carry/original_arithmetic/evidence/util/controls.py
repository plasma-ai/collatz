"""Native cycles and the exact constants used by both paid graphs."""
from fractions import Fraction as F
from common import need

def affine(word,a,c):
    A,B=F(1),F(0)
    for bit in word:
        A,B=(a*A/2,(a*B+c)/2) if bit=='1' else (A/2,B/2)
    return A,B

def comp(f,g):
    return f[0]*g[0],f[0]*g[1]+f[1]

def check_controls():
    gains=[]
    for a,c,origins in ((3,-1,(1,5,17)),(5,1,(1,13,17))):
        for n in origins:
            x=n;seen={};bits=''
            while x not in seen:
                need(len(bits)<100,'native cycle cap')
                seen[x]=len(bits);bits+=str(x%2)
                x=(a*x+c)//2 if x%2 else x//2
            w=bits[seen[x]:]
            gains.append(F(a**w.count('1'),2**len(w)))
    need(gains==list(map(F,('3/2','9/8','2187/2048','25/32','125/128','125/128'))), 'six native cycle gains')
    for H,pairs in (((F(5,2),F(15,2)),(('110','110'),('101','011'))),
                    ((F(1,32),F(-783,32)),(('11110111000','11101110001'),('11110110100','11011101010')))):
        for a,c in ((3,1),(3,-1),(5,1)):
            equal=[comp(H,affine(u,a,c))==comp(affine(v,a,c),H) for u,v in pairs]
            need(all(equal) if (a,c)==(3,1) else not all(equal), 'literal graph distinguishes native controls')
    return gains
