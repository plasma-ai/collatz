"""Exact finite evidence helpers; domains and limitations are on the owning page."""
from fractions import Fraction
from fractions import Fraction as F
from pathlib import Path
import itertools
import random
import runpy


def need(condition, message):
    if not condition:
        raise ValueError(message)

def T(n, sign=1):
    return (3 * n + sign) // 2 if n % 2 else n // 2

def first_one(n):
    values, word = ([n], '')
    while n != 1:
        word += str(n % 2)
        n = T(n)
        values.append(n)
        need(len(word) < 10000, 'Exact obligation: len(word) < 10000')
    return (values, word)

def advance(n, length):
    values, word = ([n], '')
    for _ in range(length):
        word += str(n % 2)
        n = T(n)
        values.append(n)
    return (values, word)

def run_checks():
    signatures=[]
    for n in range(1,28):
        values,word=first_one(n)
        need(values[-1]==1 and len(values)==len(word)+1,'complete first-one history')
        signatures.append(2*word.count('1')-len(word))
    need(signatures[-1]==12 and max(signatures[:-1])==0,'all-depth signature obstruction')
    nx,wn=first_one(23547)
    my,wm=advance(256,len(wn))
    need((nx[-1],my[-1],len(wn),wn.count('1'),wm.count('1'))==(1,1,40,16,16),'complete equal-weight merger')
    kn=[i for i,b in enumerate(wn) if b=='1']
    km=[i for i,b in enumerate(wm) if b=='1']
    shifts=[b-a for a,b in zip(kn,km)]
    need(shifts==[8,9,9,10,10,11,11,11,12,12,13,11,7,4,5,2],'ordered edit witness')
    delta=sum((F(2**b-2**a,3**(i+1)) for i,(a,b) in enumerate(zip(kn,km))),F(0))
    need(delta==23291==23547-256,'whole-original price')
    vals,word=advance(13,4)
    need(word=='1001' and vals[-1]==8,'unit-shift original')
    m=F(13)-F(2-1,3)-F(4-8,9)
    need(m==F(118,9),'nonintegral unit-shift replacement')
    need([T(z,-1) for z in (5,7,10)]==[7,10,5],'signed control cycle')
    return len(signatures)
