"""Prefix-tree content test for the virtual initial state of a mixed H/L match.
Y = phi_w + lam*(x_b - phi_w); x_b's literal word starts with the H word w.
A branch closes when Y's forced word (inside known precision) is BOD-inadmissible
in every block phase; the bound on s_H there is (required precision - 1)."""
from tools import Checker
_CHECKER = Checker(quiet=True)

def require(condition, message):
    if not _CHECKER.check(str(message), bool(condition)):
        raise ArithmeticError(str(message))
from fractions import Fraction as Q
from itertools import product
import math, json, sys
alpha = math.log2(3)

def admissible(word):
    if any((e not in (1, 3) for e in word)):
        return False
    for ph in range(4):
        ok = True
        cnt = {}
        for i, e in enumerate(word):
            if e == 3:
                blk = (i + ph) // 4
                if cnt.get(blk):
                    ok = False
                    break
                cnt[blk] = 1
        if ok:
            return True
    return False

def x_class(u):
    y, k = (1, 1)
    for e in reversed(u):
        k += e
        M = 1 << k
        y = ((1 << e) * y - 1) % M * pow(3, -1, M) % M
    return (y, k)

def mod2(q, P):
    n, d = (q.numerator, q.denominator)
    require(d % 2 == 1, 'd % 2 == 1')
    M = 1 << P
    return n % M * pow(d, -1, M) % M

def forced_word(y, P, cap=200):
    """y known mod 2^P. Return (letters, status, need) where status in
    {'open','bad'}; need = precision needed to force the bad letter."""
    letters = []
    used = 0
    while P > 0 and len(letters) < cap:
        M = 1 << P
        t = (3 * y + 1) % M
        if t == 0:
            if P >= 4:
                return (letters, 'bad', used + 4)
            return (letters, 'open', None)
        e = (t & -t).bit_length() - 1
        if e not in (1, 3):
            return (letters + [e], 'bad', used + min(e + 1, 4))
        letters.append(e)
        if not admissible(letters):
            return (letters, 'bad', used + e + 1)
        used += e
        y = (t >> e) % (1 << P - e)
        P -= e
    return (letters, 'open', None)

def analyse(w, m, up, maxlen):
    r = len(w)
    F = sum(w)
    Pw = Q(3 ** r, 2 ** F)
    p = 2 ** m
    n_w = sum((3 ** (r - 1 - j) * 2 ** sum(w[:j]) for j in range(r)))
    cw = Q(n_w, 2 ** F)
    phi = cw / (1 - Pw)
    lam = (p * Pw - 1) / (p - 1) if up else (p - Pw) / (p - 1)
    v = 0
    num, den = (lam.numerator, lam.denominator)
    while den % 2 == 0:
        den //= 2
        v -= 1
    while num % 2 == 0:
        num //= 2
        v += 1
    leaves = []
    open_ = []
    stack = [list(w)]
    while stack:
        u = stack.pop()
        if not admissible(u):
            continue
        x0, k = x_class(u)
        P = k + v
        if P <= 0:
            stack.extend([u + [1], u + [3]])
            continue
        Y0 = lam * (Q(x0) - phi) + phi
        y = mod2(Y0, P)
        letters, st, need = forced_word(y, P)
        if st == 'bad':
            leaves.append(dict(u=u, F=sum(u), Yword=letters, s_bound=need - 1))
        elif len(u) >= maxlen:
            open_.append(dict(u=u, F=sum(u), Yword=letters))
        else:
            stack.extend([u + [1], u + [3]])
    Lam = (p * Pw - 1) / (Pw - 1) if up else (p - Pw) / (1 - Pw)
    return dict(w=''.join(map(str, w)), m=m, up=up, lam=str(lam), v2lam=v, phi=str(phi), Lambda=float(Lam), leaves=len(leaves), max_s_bound=max((l['s_bound'] for l in leaves), default=None), max_leaf_F=max((l['F'] for l in leaves), default=None), open=len(open_), open_examples=[(''.join(map(str, o['u'])), ''.join(map(str, o['Yword']))) for o in open_[:6]])
if __name__ == '__main__':
    shapes = [(1, 1), (1, 3), (2, 2), (2, 4), (2, 6), (3, 3), (3, 5), (4, 4), (4, 6)]
    maxlen = int(sys.argv[1]) if len(sys.argv) > 1 and __name__ == '__main__' else 18
    out = []
    for r, F in shapes:
        for w in product((1, 3), repeat=r):
            if sum(w) != F or not admissible(list(w)):
                continue
            x = r * alpha - F
            for h in range(math.floor(x - 1.01), math.ceil(x + 1.01) + 1):
                if h == 0 or abs(h - x) >= 1.01:
                    continue
                res = analyse(list(w), abs(h), h > 0, maxlen)
                out.append(res)
                print(json.dumps({k: res[k] for k in res if k != 'open_examples'}), res['open_examples'][:3], flush=True)
    json.dump(out, open(f'vw_tree_{maxlen}.json', 'w'), indent=1)
