from tools import Checker
CHECKER = Checker(quiet=True)
def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)
import json, sys
from math import gcd
from functools import reduce

def cycle_data(word):
    K = len(word)
    E = sum(word)
    D = 2 ** E - 3 ** K
    if D <= 0:
        return None
    S = 0
    Ej = 0
    for j, e in enumerate(word):
        S += 3 ** (K - 1 - j) * 2 ** Ej
        Ej += e
    g = gcd(S, D)
    q = D // g
    n = S // g
    ns = []
    for e in word:
        ns.append(n)
        t = 3 * n + q
        require(t % 2 ** e == 0 and (t >> e) % 2 == 1, 't % 2 ** e == 0 and (t >> e) % 2 == 1')
        n = t >> e
    require(n == ns[0], 'n == ns[0]')
    H = reduce(gcd, [e - 1 for e in word])
    G = reduce(gcd, [x + q for x in ns])
    mn = min(ns)
    return dict(K=K, E=E, H=H, q=q, G=G, ratio=G / (2 * q), min_gt1=mn > q, Dbits=D.bit_length(), qbits=q.bit_length())

def primitive(word):
    L = len(word)
    for p in range(1, L):
        if L % p == 0 and word == word[p:] + word[:p]:
            return False
    return True

def schedule_word(P, Q, p, r, mode):
    m = p * r
    w = []
    for j in range(m):
        if mode == 'pair':
            w += (P if j % p == 0 else Q) + (P if j % r == 0 else Q)
        elif mode == 'union':
            w += P if j % p == 0 or j % r == 0 else Q
    return w
