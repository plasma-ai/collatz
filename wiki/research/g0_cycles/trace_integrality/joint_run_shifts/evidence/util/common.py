"""Exact word arithmetic and the disposable output location."""
from fractions import Fraction as F
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parents[1] / "output"
HERE.mkdir(parents=True, exist_ok=True)
Y = sp.Symbol("Y")

def rho(word, m=3):
    value=0; power=1
    for a in word:
        value=m*value+power
        power*=2**a
    return value

def states(word, b=1, m=3):
    word=list(word)
    D=2**sum(word)-m**len(word)
    return [F(b*rho(word[i:]+word[:i],m),D) for i in range(len(word))]

def prefixes(word):
    out=[];s=0
    for a in word:
        out.append(s);s+=a
    return out

def polynomial(word):
    return sp.Poly(sum(2**s*Y**(len(word)-1-i)
                       for i,s in enumerate(prefixes(word))),Y,domain=sp.QQ)

def period(word):
    return next(d for d in range(1,len(word)+1)
                if len(word)%d==0 and all(word[i]==word[i%d] for i in range(len(word))))
