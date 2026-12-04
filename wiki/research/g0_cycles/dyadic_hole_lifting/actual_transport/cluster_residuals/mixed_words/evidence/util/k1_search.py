"""Exact K1 search: B0=(2^d z_B - z_A)/(2^d-1) == T_u(phi_w) with AMP-forced d.
Initial words start at label 0 in block phase 0 (BOD); exponent sums bounded by nu+d,
nu=-v2(target). Heights: d must lie within 1.01 of (B-A)*alpha-F_AB (HW) and d>0."""
from tools import Checker
_CHECKER = Checker(quiet=True)

def require(condition, message):
    if not _CHECKER.check(str(message), bool(condition)):
        raise ArithmeticError(str(message))
from fractions import Fraction as Q
from itertools import product
import math, json, sys
from vw_tree import admissible
alpha = math.log2(3)

def height_ok(n,F,d):
    value=Q(3)**(100*n)
    return Q(2)**(100*(F+d)-101)<value<Q(2)**(100*(F+d)+101)

def adm0(word):
    cnt = {}
    for i, e in enumerate(word):
        if e not in (1, 3):
            return False
        if e == 3:
            b = i // 4
            if cnt.get(b):
                return False
            cnt[b] = 1
    return True

def T(word, y):
    for e in word:
        y = (3 * y + 1) / Q(2) ** e
    return y

def v2(q):
    n, d = (q.numerator, q.denominator)
    if n == 0:
        return 10 ** 9
    a = 0
    while n % 2 == 0:
        n //= 2
        a += 1
    while d % 2 == 0:
        d //= 2
        a -= 1
    return a

def phi(w):
    r = len(w)
    F = sum(w)
    n = sum((3 ** (r - 1 - j) * 2 ** sum(w[:j]) for j in range(r)))
    return Q(n, 2 ** F) / (1 - Q(3 ** r, 2 ** F))

def initial_words(maxS):
    out = []
    stack = [[]]
    while stack:
        w = stack.pop()
        out.append(w)
        for e in (1, 3):
            u = w + [e]
            if sum(u) <= maxS and adm0(u):
                stack.append(u)
    return out

def search(targets, d_set, maxS):
    """targets: dict value->label. Return matches."""
    hits = []
    words = initial_words(maxS)
    seen = set()
    for W in words:
        z = [Q(0)]
        S = [0]
        for e in W:
            z.append((3 * z[-1] + 1) / Q(2) ** e)
            S.append(S[-1] + e)
        n = len(W)
        B = n
        for A in range(n):
            for i, j in ((A, B), (B, A)):
                F_ij = S[j] - S[i]
                x = (j - i) * alpha - F_ij
                for d in d_set:
                    if height_ok(j-i,F_ij,d) and d>0:
                        D = 2 ** d
                        B0 = (D * z[j] - z[i]) / (D - 1)
                        if B0 in targets:
                            hits.append(dict(word=''.join(map(str, W)), A=i, B=j, d=d, B0=str(B0), target=targets[B0]))
    return hits

def main():
    which = sys.argv[1]
    res = {}
    if which == 'R1':
        targets = {}
        for L in range(1, 8):
            for g in product((1, 3), repeat=L):
                if sum(g) <= 7:
                    targets[T(list(g), Q(-1, 4))] = '3' + ''.join(map(str, g))
        res = dict(family='w=11,m=2,d=4,G<=7', targets=len(targets), hits=search(targets, [4], 7 + 2 + 4))
    if which == 'R3':
        targets = {}
        for w in ([1, 1, 1, 3], [1, 1, 3, 1], [1, 3, 1, 1], [3, 1, 1, 1]):
            ph = phi(w)
            per = w * 10
            for L in range(len(w), 26):
                for k in range(0, 4):
                    for tail in product((1, 3), repeat=k):
                        u = per[:L] + list(tail)
                        if tail and tail[0] == per[L]:
                            continue
                        if not admissible(u):
                            continue
                        b = T(u, ph)
                        if -v2(b) <= 1:
                            targets[b] = ''.join(map(str, w)) + ':' + ''.join(map(str, u))
        res = dict(family='w in rot(1113),d=8,nu<=1', targets=len(targets), target_values=sorted(set(map(str, targets)))[:20], hits=search(targets, [8], 1 + 8))
    if which == 'R2':
        Gmax = int(sys.argv[2])
        targets = {}
        for L in range(1, Gmax + 1):
            for g in product((1, 3), repeat=L):
                if sum(g) <= Gmax:
                    targets[T(list(g), Q(-1, 4))] = '3' + ''.join(map(str, g))
        res = dict(family=f'w=111,m=2,d=18,G<={Gmax}', targets=len(targets), hits=search(targets, [18], Gmax + 2 + 18))
    print(json.dumps({k: v if k != 'hits' else v[:10] for k, v in res.items()}, indent=1))
    print('nhits', len(res['hits']))
    json.dump(res, open(f'k1_{which}.json', 'w'), indent=1)
if __name__ == '__main__':
    main()
