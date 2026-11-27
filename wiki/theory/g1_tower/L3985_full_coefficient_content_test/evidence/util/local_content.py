"""Exact modular replay of the complete-prefix content test.

This is a finite prime sample, not an all-prime or all-order bound.
All heads are rebuilt from the literal parity word.
"""
from proof_checks import require, checker
import json
from pathlib import Path

def primes_up_to(bound):
    sieve = bytearray(b'\x01') * (bound + 1)
    sieve[:2] = b'\x00\x00'
    for k in range(2, int(bound ** 0.5) + 1):
        if sieve[k]:
            sieve[k * k:bound + 1:k] = b'\x00' * ((bound - k * k) // k + 1)
    return [k for k in range(5, bound + 1) if sieve[k]]

def heads(last, p):
    t, odd, deposit, twopow = (0, 0, 0, 1)

    def step(bit):
        nonlocal t, odd, deposit, twopow
        if bit:
            deposit = (3 * deposit + twopow) % p
            odd += 1
        twopow = 2 * twopow % p
        t += 1
    for bit in (1, 1, 1, 0):
        step(bit)
    out = [(deposit + twopow) % p]
    for j in range(2 * last):
        for _ in range(7 + 5 * j + (j.bit_count() & 1)):
            step(1)
        step(0)
        for _ in range(5 + j):
            for bit in (1, 1, 0, 1, 0):
                step(bit)
        if j % 2:
            k = (j + 1) // 2
            require(t == 20 * k * k + 57 * k + 4, 't == 20 * k * k + 57 * k + 4')
            require(odd - 3 == 16 * k * k + 37 * k, 'odd - 3 == 16 * k * k + 37 * k')
            out.append((deposit + twopow) * pow(pow(3, odd - 3, p), -1, p) % p)
    return out

def rank(matrix, p):
    a = [[x % p for x in row] for row in matrix]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = (a[pivot], a[r])
        inv = pow(a[r][j], -1, p)
        a[r] = [x * inv % p for x in a[r]]
        for i in range(r + 1, len(a)):
            c = a[i][j]
            if c:
                a[i] = [(x - c * y) % p for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r

def determinant(matrix, p):
    a = [[x % p for x in row] for row in matrix]
    det = 1
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = (a[pivot], a[j])
            det = -det
        c = a[j][j]
        det = det * c % p
        inv = pow(c, -1, p)
        for i in range(j + 1, len(a)):
            f = a[i][j] * inv % p
            for k in range(j + 1, len(a)):
                a[i][k] = (a[i][k] - f * a[j][k]) % p
    return det % p

def test(N, start, p, order):
    lam = pow(3, 32, p) * pow(pow(2, 40, p), -1, p) % p
    alpha = heads(start + 2 * N - 2, p)
    rows = [[pow(lam, c * j, p) for j in range(N)] for c in range(order)]
    for i in range(order, N):
        c = i % order
        rows.append([pow(lam, c * j, p) * (alpha[start + i + j] - alpha[start + c + j]) % p for j in range(N)])
    r = rank(rows, p)
    nonzero_at = next(((x, determinant([[pow(lam, i * j, p) * (27 * x + alpha[start + i + j]) % p for j in range(N)] for i in range(N)], p)) for x in range(min(p, order + 1)) if determinant([[pow(lam, i * j, p) * (27 * x + alpha[start + i + j]) % p for j in range(N)] for i in range(N)], p)), None)
    if r == N:
        require(nonzero_at is not None or p <= order, 'nonzero_at is not None or p <= order')
    return dict(N=N, start=start, prime=p, order=order, top_rank=r, nonzero_at=nonzero_at)
