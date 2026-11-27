"""Exact finite controls for paired block valuations and GE_bin.

Run with uv run --no-sync python on this main.py from the repository root.
Quick mode has identical full coverage. Python exact integers and Fractions,
about one second. No infinite positive-integer exclusion is inferred from
the finite cylinder census; the symbolic construction is in the owning proof.
"""
import itertools
from fractions import Fraction

from tools import Checker, evidence_parser

WORDS = ('1101110','1110110')

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def affine(word):
    a,c,q = 1,0,1
    for bit in word:
        if bit == '1':
            a,c = 3*a,3*c+q
        q *= 2
    return a,c,q

def replay(n, word):
    for bit in word:
        require(n > 1 and n % 2 == int(bit), 'literal full-word positive parity')
        n = (3*n+1)//2 if n % 2 else n//2
    return n

def valuation(n):
    require(n > 0, 'valuation has positive nonzero argument')
    return (n & -n).bit_length()-1

def cylinders():
    require(affine(WORDS[0]) == (243,287,128), 'first exact block')
    require(affine(WORDS[1]) == (243,251,128), 'second exact block')
    count = 0
    least = None
    for k in range(1,13):
        residues = set()
        for bits in itertools.product((0,1),repeat=k):
            word = ''.join(WORDS[b] for b in bits)
            a,c,q = affine(word)
            r = (-c*pow(a,-1,q)) % q
            require(0 < r < q and a == 243**k and q == 128**k, 'canonical residue')
            require(replay(r,word) == (a*r+c)//q, 'entire finite cylinder')
            require(r not in residues, 'distinct parity words have distinct residues')
            residues.add(r)
            root = Fraction(-c,a-q)
            aa,cc,qq = affine(word*2)
            require(root < 0 and (aa-qq)*root+cc == 0, 'negative periodic rational root')
            count += 1
        require(len(residues) == 2**k, 'complete finite coverage')
        least = min(residues)
    require(least == 4303799675737232407719, 'twelve-block minimum only')
    return count

def reset(c, other, r):
    modulus = 115*243
    constant = 128*other+115*c
    s = (constant*pow(2**(r+7),-1,modulus)) % modulus
    if not s % 2:
        s += modulus
    while True:
        n,rem = divmod(2**(r+7)*s-constant,modulus)
        require(rem == 0, 'exact positive lift congruence')
        if n > 1 and n % 3 == 1:
            break
        s += 2*modulus
    y = (243*n+c)//128
    require(128*y == 243*n+c and 115*y+other == 2**r*s, 'coupled centre identities')
    require([valuation(115*n+c),valuation(115*n+other)] == [9,2], 'source pair')
    require([valuation(115*y+c),valuation(115*y+other)] == [2,r], 'target pair')
    word = WORDS[1] if c == 251 else WORDS[0]
    next_word = WORDS[1] if other == 251 else WORDS[0]
    require(replay(n,word) == y and replay(y,next_word) > y, 'composed switching guards')
    require(y > n and y % 3 == 1, 'positive unit switching endpoints')
    def features(m):
        a,b = valuation(115*m+251),valuation(115*m+287)
        return a,b,max(a,b),min(a,b),m.bit_length(),1
    return n,y,[a-b for a,b in zip(features(n),features(y))]

def resets():
    dual = []
    count = 0
    for r in (7,9,10,20,40,80):
        for c,other in ((251,287),(287,251)):
            n,y,row = reset(c,other,r)
            if r == 10:
                dual.append((n,y,row))
            count += 1
    require([(n,y) for n,y,row in dual] == [(178855,339547),(463963,880807)],
            'two exact dual edges')
    total = [sum(row[j] for n,y,row in dual) for j in range(6)]
    require(total == [-1,-1,-2,0,-2,0], 'nonpositive dual and positive required margin two')
    return count

def ap_controls():
    count = 0
    for k in range(1,13):
        a,c,q = affine(WORDS[0]*(k+1))
        r = (-c*pow(a,-1,q)) % q
        r += q*next(t for t in range(3) if (r+q*t) % 3 == 1)
        size = 6**(8*(k+1))
        aa,cc,qq = affine(WORDS[0]*k)
        for z in (size,size+1,2*size-1):
            n = 3*q*z+r
            y = replay(n,WORDS[0]*k)
            require(y == 3*128*243**k*z+(aa*r+cc)//qq, 'AP endpoint identity')
            require(n % 3 == y % 3 == 1, 'AP unit endpoints')
            require((115*n+287)*243**k == (115*y+287)*128**k, 'own-centre payment identity')
            require(replay(y,WORDS[0]) > y, 'remaining block')
            count += 1
    return count

def main():
    evidence_parser(__doc__).parse_args()
    cc = Checker()
    cc.check('8190 positive finite cylinders and negative periodic roots', cylinders() == 8190)
    cc.check('twelve literal resets and the complete two-edge dual', resets() == 12)
    cc.check('36 correlated AP and valuation controls', ap_controls() == 36)
    return cc.finish()

if __name__ == '__main__':
    raise SystemExit(main())
