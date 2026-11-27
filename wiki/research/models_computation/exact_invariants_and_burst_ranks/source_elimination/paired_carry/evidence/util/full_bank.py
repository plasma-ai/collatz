"""Exact bounded inverse-bank test at original source clocks.

Affine objects mean (A*2**N+B)/D at one specified ordinary exponent N.
No numerical giant source is constructed. Every returned donor is native,
positive, and priced against the unchanged original (512*2**N-1129)/729.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd

from .common import need

def red(A,B,D):
    g=gcd(gcd(abs(A),abs(B)),D)
    return A//g,B//g,D//g


def test(t, source_depth=16, inverse_depth=16):
    N=527+243*2**3940*t
    original=(512,-1129,729)

    @lru_cache(None)
    def power(modulus): return pow(2,N,modulus)

    def residue(row,m):
        a,b,d=row
        rr=(a*power(m*d)+b)%(m*d)
        need(rr%d==0,'actual affine integrality')
        return rr//d

    def forward(row):
        a,b,d=row
        if residue(row,2): return red(3*a,3*b+d,2*d),'O'
        return red(a,b,2*d),'E'

    def priced(row):
        a,b,d=row
        slope=F(a,d)-F(512,729)
        offset=F(b,d)+F(1129,729)
        # All exponents tested have N>527. This is a uniform exact certificate.
        positive=F(a,d)*2**527+F(b,d)>0
        need(positive,'every tested predecessor is positive')
        comparison=slope*2**527+offset
        if slope>0:
            need(comparison>0,'strict upper price certified for all N>=527')
            return False
        if slope<0:
            need(comparison<0,'strict lower price certified for all N>=527')
            return True
        return offset<0

    source=original
    source_word=''
    rows=[]
    best=None
    for cut in range(source_depth+1):
        if priced(source):
            best={'cut':cut,'source_word':source_word,'head_word':'',
                  'head':list(source),'physical_descent':True}
            break
        states={source:''}
        visited={source}
        candidate=None
        width=[]
        min_ratio=F(source[0],source[2])/F(512,729)
        for dep in range(1,inverse_depth+1):
            nxt={}
            for (a,b,d),word in states.items():
                options=[(red(2*a,2*b,d),'E'+word)]
                if residue((a,b,d),3)==2:
                    options.append((red(2*a,2*b-d,3*d),'O'+word))
                for row,ww in options:
                    min_ratio=min(min_ratio,F(row[0],row[2])/F(512,729))
                    if priced(row):
                        candidate={'cut':cut,'source_word':source_word,
                                   'head_word':ww,'head':list(row),
                                   'leading_price_ratio':str(F(row[0],row[2])/F(512,729))}
                        # Replay the complete head word symbolically and natively.
                        p=row
                        for letter in ww:
                            p,actual=forward(p)
                            need(letter==actual,'actual inverse word replay')
                        need(p==source,'full affine merger identity')
                        break
                    if row not in visited:
                        visited.add(row); nxt[row]=ww
                if candidate: break
            width.append(len(nxt))
            if candidate: break
            states=nxt
        rows.append({'cut':cut,'widths':width,'minimum_leading_price_ratio':str(min_ratio),
                     'closure':candidate})
        if candidate:
            best=candidate
            break
        source,letter=forward(source)
        source_word+=letter
    return {'t':str(t),'source_depth':source_depth,'inverse_depth':inverse_depth,
            'original_mod9':residue(original,9),'cuts':rows,'closure':best,
            'finite_only':True}
