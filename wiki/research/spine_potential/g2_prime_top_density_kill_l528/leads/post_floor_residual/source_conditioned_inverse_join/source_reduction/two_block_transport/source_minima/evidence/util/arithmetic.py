"""Literal positive parity words, source residues and rational construction devices."""
from fractions import Fraction as F
from itertools import product


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def source(blocks):
    mod, carry, mult = 1, 0, 1
    for bit in blocks:
        carry = 9 * carry + (5 if bit == "0" else 7) * mod
        mod *= 8
        mult *= 9
    r = -carry * pow(mult, -1, mod) % mod
    return r or mod


def block(x):
    d = {3: 5, 1: 7, 6: 10}.get(x % 8)
    return None if d is None else (9*x+d)//8


def T(x):
    return (3*x+1)//2 if x%2 else x//2


def replay(x, word):
    for b in word:
        require(x>0 and x%2==int(b), "literal forward guard")
        x=T(x)
    return x


def word_info(word):
    carry=odd=0
    for i,b in enumerate(word):
        if b=="1":
            carry=3*carry+2**i
            odd+=1
    return len(word),odd,carry


def rational_to_integer(x):
    word=''; states=[]
    while x.denominator!=1:
        require(x.denominator%2==1,'odd rational denominator')
        bit=x.numerator%2;word+=str(bit)
        x=(3*x+1)/2 if bit else x/2
        states.append(str(x))
        require(len(word)<1000,'finite rational odd-count descent')
    return dict(endpoint=int(x),word=word,M=len(word),P=word.count('1'))


def basepoint(W,tail=-5):
    u=''.join('110' if c=='0' else '101' for c in W)
    N,O,C=word_info(u)
    return F(tail*2**N-C,3**O),N,O,C
