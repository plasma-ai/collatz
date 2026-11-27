"""The five-map control of guarded shadow quantization, exact rationals."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


HERE = Path(__file__).resolve().parents[1]
M = {2:F(25,8),3:F(125,16)}
W = [(F(105,218),F(1,2),2,8), (F(21,109),F(1,5),3,4),
     (F(107,109),F(1),2,16)]


from .checks import require as need


def classify(eta):
    q = eta.numerator//eta.denominator
    f = eta-q
    for lo,hi,d,r in W:
        if lo <= f < hi:
            return d,16*q+r
    return None


def transition_test(units=32):
    count = 0
    for q in range(units):
        for lo,hi,d,r in W:
            p = M[d]
            left,right = p*(q+lo),p*(q+hi)
            for qq in range(left.numerator//left.denominator,
                            right.numerator//right.denominator+1):
                for lo2,hi2,_,_ in W:
                    l = max(q+lo,(qq+lo2)/p)
                    h = min(q+hi,(qq+hi2)/p)
                    if l >= h:
                        continue
                    eta = (l+h)/2
                    c,cc = classify(eta),classify(p*eta)
                    need(c is not None and cc is not None,"window intersection")
                    delta = p*c[1]-(F(25,4) if d==3 else 0)-cc[1]
                    need(delta == 0,"quinary exact reconstruction")
                    count += 1
    return count


def prefix_test():
    words,positions = 0,0
    for k in range(1,9):
        for blocks in product((2,3),repeat=k):
            bits = [bit for d in blocks for bit in [1]*d+[0]]
            A,B = 1,0
            for t,bit in enumerate(bits):
                if bit:
                    A *= 5
                    B = 5*B+2**t
            n = (-B*pow(A,-1,2**len(bits))) % (2**len(bits))
            need(n > 0,"positive finite realizer")
            x = n
            zs = []
            for d in blocks:
                zs.append(17*x+7)
                for bit in [1]*d+[0]:
                    need(x % 2 == bit,"actual quinary parity")
                    x = (5*x+1)//2 if bit else x//2
            theta = F(100,109)
            shadows = []
            for d in reversed(blocks):
                theta = (theta+(F(25,4) if d==3 else 0))/M[d]
                shadows.append(theta)
            shadows.reverse()
            L = zs[0]-shadows[0]
            mu = F(1)
            for z,d,th in zip(zs,blocks,shadows):
                need(z-mu*L == th,"quinary shadow")
                need(classify(mu*L/16) == (d,z),"quinary windows")
                positions += 1
                mu *= M[d]
            words += 1
    return words,positions
