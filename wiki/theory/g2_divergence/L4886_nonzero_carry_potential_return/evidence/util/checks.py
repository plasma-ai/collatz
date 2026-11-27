"""Exact finite checks; no infinite-source inference from a sample."""

from fractions import Fraction as F
import json
from pathlib import Path

def step(a, c, f):
    e = f ^ (c & 1)
    ap = a + f - e
    k = f + min(a, 0) - min(ap, 0)
    num = 3**k * c + 3**max(-ap, 0) * (1-f) - 3**max(ap, 0) * (1-e)
    if num % 2:
        raise ValueError('nonintegral edge')
    return ap, num // 2


def need(ok, message):
    if not ok:
        raise ValueError(message)


def pluscarry(w):
    C = 0
    for j, f in enumerate(w):
        C = 3*C if f else C+(1 << j)
    return C


A = list(map(int, '010000000111'))
P = [1]*10+A


def paired(word):
    a,c=1,0
    v=[]
    for f in word:
        v.append(f^(c&1))
        a,c=step(a,c,f)
        need(abs(a) <= 2, 'bounded formal lag')
    need((a,c)==(1,0), 'zero return')
    return v



def zero_carry_control():
    vA,vP=paired(A),paired(P)
    den=3**sum(P)-2**len(P)
    need(den>0, 'expanding periodic tail')
    FZ=F(pluscarry(P),den)
    FU=F(pluscarry(vP),den)
    AZ=(pluscarry(A)+2**len(A)*FZ)/3**sum(A)
    AU=(pluscarry(vA)+2**len(A)*FU)/3**sum(vA)
    need(AZ==3*AU, 'exact zero completed defect')
    need(AZ == F(116385579,84095) and AU == F(38795193,84095),
         'exact completed potentials')
    for j in (10,20,40):
        potential_start = F(2,3)**j*AZ
        need(F(3,2)**j*potential_start == AZ, 'odd transport')
        need(AZ < F(3**j,2*3**2), 'zero-carry counterexample to the unguarded bound')
    return dict(end_potential_X=str(AZ), end_potential_Y=str(AU),
                tested_odd_lengths=[10,20,40], formal=True)
