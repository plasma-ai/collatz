"""Exact finite arithmetic; every obligation remains active under python -O."""
from checks import require
from pathlib import Path
from fractions import Fraction as F
from math import comb, gcd, log
import json
from flint import fmpz_mat
from windows import window
from filters import data

def dot(a, b):
    return sum((x * y for x, y in zip(a, b)))

def point(a, p, q):
    out = F(0)
    for x in reversed(a):
        out = out * F(q, p) + x
    return out

def strip(a, p, q):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    order = 0
    while point(a, p, q) == 0:
        require(len(a) > 1, 'len(a) > 1')
        out = [0] * (len(a) - 1)
        rem = a[:]
        for j in range(len(a) - 1, 0, -1):
            require(rem[j] % p == 0, 'rem[j] % p == 0')
            out[j - 1] = rem[j] // p
            rem[j - 1] += q * out[j - 1]
        require(rem[0] == 0, 'rem[0] == 0')
        require((p - q) * sum(map(abs, out)) <= sum(map(abs, a)), '(p - q) * sum(map(abs, out)) <= sum(map(abs, a))')
        a = out
        order += 1
    return (order, a)

def jet(N, j, p, q):
    return [comb(N - i, j) * p ** (N - i - j) * q ** i if N - i >= j else 0 for i in range(N + 1)]

def congruence(B, functional, modulus):
    values = [dot([int(B[i, j]) for j in range(B.ncols())], functional) for i in range(B.nrows())]
    index = modulus // gcd(modulus, *values)
    col = fmpz_mat([[v] for v in values] + [[-modulus]])
    h, u = col.hnf(transform=True)
    inds = [i for i in range(h.nrows()) if h[i, 0] == 0]
    coeff = fmpz_mat([[int(u[i, j]) for j in range(B.nrows())] for i in inds])
    require(coeff.nrows() == B.nrows(), 'coeff.nrows() == B.nrows()')
    require(abs(int(coeff.det())) == index, 'abs(int(coeff.det())) == index')
    new = (coeff * B).lll()
    for i in range(new.nrows()):
        require(dot([int(new[i, j]) for j in range(new.ncols())], functional) % modulus == 0, 'dot([int(new[i, j]) for j in range(new.ncols())], functional) % modulus == 0')
    return (new, index)

def rank_mod(rows, prime):
    a = [[x % prime for x in r] for r in rows]
    rank = 0
    for col in range(len(a[0])):
        pivot = next((j for j in range(rank, len(a)) if a[j][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = (a[pivot], a[rank])
        c = pow(a[rank][col], -1, prime)
        a[rank] = [x * c % prime for x in a[rank]]
        for j in range(len(a)):
            if j != rank and a[j][col]:
                c = a[j][col]
                a[j] = [(x - c * y) % prime for x, y in zip(a[j], a[rank])]
        rank += 1
        if rank == len(a):
            break
    return rank

def threshold(N, j, p, q, H):
    t = 0
    while p ** (t + j + 1) * (p - q) ** j <= H * q ** (N + 1):
        t += 1
    return t
