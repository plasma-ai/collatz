"""A native periodic-tail certificate and its unit conductor obstruction."""
from .neutral_blocks import *
import sys
sys.dont_write_bytecode = True
from ..cofactor_tests import embedding
from .. import core

def main():
    source = '11100'
    target = '1010101'
    d = 235
    ys = list(map(int, phases(w_(target), d)))
    if not ys == [875, 1430, 715, 1190, 595, 1010, 505]:
        raise RuntimeError('ys == [875, 1430, 715, 1190, 595, 1010, 505]')
    if not (1750 not in ys and (3 * 505 + d) // 2 == 875):
        raise RuntimeError('1750 not in ys and (3 * 505 + d) // 2 == 875')
    if not native(w_(target), d):
        raise RuntimeError('native(w_(target), d)')
    emb = embedding(source, target)
    if emb:
        i, j = emb['start']
        rotated = source[i:] + source[:i]
        W, Dp, N, zs = cert(w_(rotated), d, emb['n'], [(c, w_(u)) for c, u in emb['slots']])
        if not s_(W) == emb['word']:
            raise RuntimeError("s_(W) == emb['word']")
        if not zs[0] == ys[j]:
            raise RuntimeError('zs[0] == ys[j]')
        emb.update(D_prime=Dp, N=str(N), maximum=str(max(zs)))
    family = []
    previous = None
    for h in range(3, 21):
        w = [1] + [0, 1] * (h - 1)
        A, S, Q = data(w)
        D = Q - A
        if not D == 2 ** (2 * h - 1) - 3 ** h:
            raise RuntimeError('D == 2 ** (2 * h - 1) - 3 ** h')
        if not S == 2 * Q - A:
            raise RuntimeError('S == 2 * Q - A')
        if not gcd(S, D) == 1:
            raise RuntimeError('gcd(S, D) == 1')
        if not phases(w)[0] == 2 + F(A, D):
            raise RuntimeError('phases(w)[0] == 2 + F(A, D)')
        if not D >= 5:
            raise RuntimeError('D >= 5')
        if previous is not None:
            if not D > previous:
                raise RuntimeError('D > previous')
        previous = D
        family.append(dict(h=h, D=D, S=S, conductor=D))
    result = dict(source=source, d=d, seed=1750, tail=1, target=target, cycle=ys, embedding=emb, cost=core.splice_cost(source, d, ys), family=family)
    core.foundations()
    return result
