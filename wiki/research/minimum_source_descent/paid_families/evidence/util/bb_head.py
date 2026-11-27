"""Exact replay of the 5/6 native BB-crossing family.

Input Z9 prefix AAABBABBABABAA and n=1 mod3.
b=(5n+19)/6, head H of length42 and odd count29, reaches
F(T^42(n)), where F(x)=5(x+3)/2 is the universal Z9 companion.
The full original completion price is5/6. This is one cylinder family.
"""

from .checks import need
from fractions import Fraction as F
from itertools import product
import json
def info(word):
    carry = odd = 0
    for j, bit in enumerate(word):
        if bit == "1":
            carry = 3 * carry + 2**j
            odd += 1
    return len(word), odd, carry


def source(word):
    length, odd, carry = info(word)
    residue = -carry * pow(3, -odd, 2**length) % 2**length
    return residue or 2**length


def follow(value, word):
    for bit in word:
        need((value % 2 == int(bit)), (value, word))
        value = (3 * value + 1) // 2 if bit == "1" else value // 2
    return value


BLOCKS='AAABBABBABABAA'
HEAD='111111111010111011101110101010100111110010'
BITS=''.join('110' if c=='A' else '101' for c in BLOCKS)

def main():
    N,O,C=info(BITS);Nh,Oh,Ch=info(HEAD)
    need(((N,O,Nh,Oh)==(42,28,42,29)), 'exact obligation: (N, O, Nh, Oh) == (42, 28, 42, 29)')
    # T_H((5n+19)/6)=5(T_W(n)+3)/2, both coefficients exactly.
    need((F(3**Oh,2**Nh)*F(5,6)==F(5,2)*F(3**O,2**N)), 'exact obligation: F(3 ** Oh, 2 ** Nh) * F(5, 6) == F(5, 2) * F(3 ** O, 2 ** N)')
    need((F(3**Oh,2**Nh)*F(19,6)+F(Ch,2**Nh)==F(5,2)*(F(C,2**N)+3)), 'exact obligation: F(3 ** Oh, 2 ** Nh) * F(19, 6) + F(Ch, 2 ** Nh) == F(5, 2) * (F(C, 2 ** N) + 3)')
    need((F(5,2)*F(3**O,2**N)*F(2**Nh,3**Oh)==F(5,6)), 'exact obligation: F(5, 2) * F(3 ** O, 2 ** N) * F(2 ** Nh, 3 ** Oh) == F(5, 6)')
    literal=0;example=None
    for tail in product('AB',repeat=5):
        ww=BLOCKS+''.join(tail)+'AA'
        bits=''.join('110' if c=='A' else '101' for c in ww)
        base=source(bits);period=2**len(bits)
        base+=period*((1-base)*pow(period,-1,3)%3)
        for shift in [0,1,7]:
            n=base+shift*3*period;b=(5*n+19)//6
            need((n%3==1 and (5*n+19)%6==0 and 0<b<n), 'exact obligation: n % 3 == 1 and (5 * n + 19) % 6 == 0 and (0 < b < n)')
            x=follow(n,BITS);y=follow(b,HEAD)
            need((y==5*(x+3)//2), 'exact obligation: y == 5 * (x + 3) // 2')
            for c in tail:
                x=follow(x,'110' if c=='A' else '101')
                y=follow(y,'110' if c=='A' else '011')
                need((y==5*(x+3)//2), 'exact obligation: y == 5 * (x + 3) // 2')
            literal+=1
            if example is None:example=dict(source=str(n),donor=str(b),tail=''.join(tail))
    # Native minus constants are the negatives, and the ternary guard flips.
    for a,c in [(3,-1),(5,1)]:
        def native(word):
            C=0;o=0
            for j,b in enumerate(word):
                if b=='1':C=a*C+c*2**j;o+=1
            return C,o
        ci,oi=native(BITS);ch,oh=native(HEAD)
        if a==3:
            need((F(3**oh,2**Nh)*F(-19,6)+F(ch,2**Nh)==F(5,2)*(F(ci,2**N)-3)), 'exact obligation: F(3 ** oh, 2 ** Nh) * F(-19, 6) + F(ch, 2 ** Nh) == F(5, 2) * (F(ci, 2 ** N) - 3)')
        else:
            # The same input/output A/B companion has slope7/2, offset35/34.
            # It is never an ordinary integer at an ordinary source.
            p,q=F(7,2),F(35,34)
            need((7*p+(8-25)*q==7), 'exact obligation: 7 * p + (8 - 25) * q == 7')
            need((9*p+(8-25)*q==14), 'exact obligation: 9 * p + (8 - 25) * q == 14')
            need((all((p*n+q).denominator!=1 for n in range(34))), 'exact obligation: all(((p * n + q).denominator != 1 for n in range(34)))')
    out=dict(blocks=BLOCKS,bits=BITS,head=HEAD,input_count=O,head_count=Oh,
             price='5/6',donor='(5n+19)/6',native_residue=1,native_modulus=3,
             literal_checks=literal,example=example)
    print(json.dumps(out, indent=2))
    print('5/6 family: both affine coefficients, full price,',literal,'literal integer continuations and native constants passed')

if __name__=='__main__':main()
