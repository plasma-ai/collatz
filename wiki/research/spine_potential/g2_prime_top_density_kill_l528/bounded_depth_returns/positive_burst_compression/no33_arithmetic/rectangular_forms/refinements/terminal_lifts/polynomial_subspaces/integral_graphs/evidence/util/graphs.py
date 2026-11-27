"""Replay free-coordinate lifting, specialization prices, and odd characters."""
from fractions import Fraction

import flint

from util.kernel import P, budget, coefficient_rows, exponents, free_columns, relations, require, specialize


def full_graph(d):
    n, L = d['n'], d['L']
    ee = exponents(d['bits'], n)
    rows = coefficient_rows(d)
    piv, free = free_columns(n, ee)
    B0 = flint.fmpz_mat([[int(ee[i-k+2*n-1] == 0) for k in piv] for i in range(1, n+1)])
    require(B0.det() == 1, 'unit constant pivot')
    inv = B0.inv()
    require(all(inv[i,j].q == 1 for i in range(n) for j in range(n)), 'integral inverse')
    inv = flint.fmpz_mat([[int(inv[i,j]) for j in range(n)] for i in range(n)])
    H = max(abs(int(a)) for row in rows for k in free for a in row[k])
    for row in rows:
        known = [[0]*(L+1) for _ in range(n)]
        for t in range(L+1):
            rhs = []
            for i in range(1, n+1):
                a = sum(int(row[k][t-ee[i-k+2*n-1]]) for k in free
                        if 0 <= t-ee[i-k+2*n-1] <= L)
                a += sum(known[j][t-ee[i-k+2*n-1]] for j, k in enumerate(piv)
                         if 1 <= ee[i-k+2*n-1] <= t)
                rhs.append(-a)
            value = inv*flint.fmpz_mat([[a] for a in rhs])
            for j in range(n):
                known[j][t] = int(value[j,0])
        require(all(P(known[j]) == row[k] for j, k in enumerate(piv)), 'formal graph reconstruction')
    relations(n, ee, rows)
    lift = 128*(n+1)*2**(3*n)*8**L
    whole = max(abs(int(a)) for row in rows for p in row for a in p)
    require(whole <= lift*H, 'full coefficient price')
    price = (L+1)*9**L*lift*H
    specs = [specialize(row, L) for row in rows]
    require(max(abs(a) for row in specs for a in row) <= price <= budget(n), 'full specialization price')
    heads = [[int(row[k][0]) for k in free] for row in rows]
    rank = int(flint.nmod_mat(heads, 2).rank())
    if 'constant_rank' in d:
        require(rank == d['constant_rank'], 'retained constant rank')
        require(free == d['free_columns'], 'free columns')
        if rank == n+1:
            require(flint.fmpz_mat(heads).det() % 2 != 0, 'odd determinant')
    else:
        require(flint.fmpz_mat(specs).rank() == n+1, 'full evaluated span')
    return dict(n=n, L=L, free_bits=H.bit_length(), price_bits=price.bit_length(), odd_rank=rank)


def terminal(d):
    rec = d['record']
    n, L, c = rec['n'], rec['L'], rec['c']
    M = 18*n
    word = d['word']
    c0 = n-(n+1)//2+1
    h0 = 1-c0
    expected = c0+int(word[M+h0-1:M+h0+1] == [1,0])
    require(c == expected and n >= 6 and n % 3 == 0, 'adjacent terminal support')
    bits = word[M+1-2*n:M+n]
    ee = exponents(bits, n)
    cols = d['cols']
    require(cols == list(range(c,2*n+1)), 'terminal column coverage')
    row = [P(d['R'][j*(L+1):(j+1)*(L+1)]) for j in range(len(cols))]
    relations(n, ee, [row], cols)
    require(int(row[n][0]) % 2 == 1, 'specified odd free constant')
    H = max(abs(int(a)) for p in row[n:] for a in p)
    require(max(abs(int(a)) for p in row for a in p) <= 64*8**L*H, 'terminal coefficient price')
    price = 576*72**L*H
    spec = specialize(row, L)
    require(spec[n] % 2 == 1 and max(map(abs,spec)) <= price < budget(n), 'terminal specialization price')
    return dict(n=n, L=L, free_bits=H.bit_length(), price_bits=price.bit_length())


def constants():
    F = Fraction
    upper = F(2,5)+F(4,25)+F(1,125)/(1-F(1,160))
    lower = F(5,16)+F(25,256)+F(125,32768)/(1-F(5,1024))
    require(upper+lower < F(63,64), 'uniform analytic majorant')
    require(9**4 < 2**13 and 27**5 < 2**24, 'exact exponential comparisons')
    for n in (10,11,20,50):
        require(128*(n+1)*(2*n*n+1)*2**(3*n)*72**(2*n*n)*2**(6*n*n) < budget(n),
                'full selector limiting price')
    for n in (6,9,12,18,30):
        require(576*72**(5*n*n//2)*2**(7*n*n//2) < budget(n), 'terminal selector limiting price')
    for multiplier, sign, cycle in [(3,-1,[5,7,10]),(5,1,[1,3,8,4,2])]:
        for a,b in zip(cycle, cycle[1:]+cycle[:1]):
            require((a//2 if a%2 == 0 else (multiplier*a+sign)//2) == b, 'native control cycle')
    require(2**524 < 5**330, 'negative multiplier-five complete margin')
