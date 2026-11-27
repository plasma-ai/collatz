"""Complete first-crossing search within a fixed odd budget; caps return incomplete."""

from fractions import Fraction
from util.common import require, shortcut, valuation


def search(j,v,excess,node_cap=2000000):
    h=2**j*v-1
    root=3**j*v-1
    return search_root(root,h,j,j,excess,node_cap)

def search_root(root,h,a,b,excess,node_cap=2000000):
    """Actual T^a(H)=root with b odd letters; H+1 is the source variable.

    Root's complementary affine constant c0 is <=1. After q inverse odd
    and d inverse even letters, c<=2^d, including fractional/negative c.
    """
    qmax=b+excess
    if root<h:
        return {'found':True,'complete':False,'visited':0,'dmax':0,
                'partner':root,'q':0,'d':0,'word':'','blocks':[]}
    require(h>1,'nontrivial positive original height')
    # Until the FIRST inverse crossing below H, every odd inverse has
    # multiplier at least gamma=(2H-1)/(3H), and E has multiplier two.
    # Thus 2^d < H/(root*gamma^qmax). This bound is always available.
    gamma=Fraction(2*h-1,3*h)
    limit=Fraction(h,root)/gamma**qmax
    max_two=(limit.numerator-1)//limit.denominator
    beta=Fraction(2)**(b-a)*Fraction(2,3)**excess
    denom=beta*(h+1)-1
    if denom>0:
        affine_limit=Fraction(h)/denom
        max_two=min(max_two,(affine_limit.numerator-1)//affine_limit.denominator)
    if max_two<1:
        return {'found':False,'complete':True,'visited':0,'dmax':-1}
    dmax=max_two.bit_length()-1
    powers3=[3**r for r in range(qmax+1)]
    visited=0
    pending=[(root,0,0,())]
    while pending:
        n,q,d,blocks=pending.pop()
        visited+=1
        if visited>node_cap:
            return {'found':False,'complete':False,'visited':visited,
                    'dmax':dmax,'remaining':len(pending)+1}
        remaining=qmax-q
        # Even inverses cannot improve on applying every remaining O.
        if 2**remaining*(n+1)>=powers3[remaining]*(h+1):
            continue
        run=min(valuation(n+1,3),remaining)
        nn=n
        for r in range(run+1):
            if nn<h:
                require(nn>0,'positive source')
                inverse=blocks+((r,False),)
                inverse_word=''.join('1'*rr+('0' if even else '')
                                     for rr,even in inverse)
                word=inverse_word[::-1]
                z=nn
                for letter in word:
                    require(z%2==int(letter),'literal forward word')
                    z=shortcut(z)
                require(z==root,'literal root')
                return {'found':True,'complete':False,'visited':visited,
                        'dmax':dmax,'partner':nn,'q':q+r,'d':d,
                        'word':word,'blocks':inverse}
            if d<dmax:
                pending.append((2*nn,q+r,d+1,blocks+((r,True),)))
            nn=(2*nn-1)//3
    return {'found':False,'complete':True,'visited':visited,'dmax':dmax}
