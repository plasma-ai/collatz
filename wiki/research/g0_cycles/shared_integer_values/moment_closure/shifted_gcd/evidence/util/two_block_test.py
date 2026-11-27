"""Exact base range and tail inequalities for the two-block proof.

Word: 1^(a-1), A+1, 1^(b-1), B+1. This test covers every K<=35
in 3^K<2^E<4^K, with H=gcd(A,B)>=2, including repeats.
The uniform tail consumes the same qualified L328 premise as the cyclic argument.
"""
from .support import require
from math import gcd
import json

def main():
    count = 0
    equal = []
    size_fail = []
    maxratio = (0, 1)
    for K in range(2, 36):
        for a in range(1, K):
            b = K - a
            for S in range(2, K):
                E = K + S
                D = 2 ** E - 3 ** K
                if D <= 0:
                    continue
                for A in range(1, S):
                    B = S - A
                    H = gcd(A, B)
                    if H < 2:
                        continue
                    M = 2 ** H - 1
                    tA = (2 ** A - 1) // M
                    tB = (2 ** B - 1) // M
                    U = 3 ** b * tA + 2 ** (b + A) * tB
                    V = 3 ** a * tB + 2 ** (a + B) * tA
                    tau = gcd(U, V)
                    require(D % tau == 0, 'two_block_test: D % tau == 0')
                    require(2 ** (a + B) * U - 3 ** b * V == D * tB, 'two_block_test: 2 ** (a + B) * U - 3 ** b * V == D * tB')
                    require(2 ** (b + A) * V - 3 ** a * U == D * tA, 'two_block_test: 2 ** (b + A) * V - 3 ** a * U == D * tA')
                    qhat = D // tau
                    require(qhat >= 2 ** (H + 1) - 3, 'two_block_test: qhat >= 2 ** (H + 1) - 3')
                    require((M * tau) ** 13 * 2 ** (5 * K) < (2 ** (E + 1)) ** 13, 'two_block_test: (M * tau) ** 13 * 2 ** (5 * K) < (2 ** (E + 1)) ** 13')
                    count += 1
                    if qhat == 2 ** (H + 1) - 3:
                        equal.append(dict(a=a, b=b, A=A, B=B, H=H, qhat=qhat))
                    if M * min(U, V) >= D and len(size_fail) < 5:
                        size_fail.append(dict(a=a, b=b, A=A, B=B, H=H, qhat=qhat, D=D, U=U, V=V))
                    if M * maxratio[1] > maxratio[0] * qhat:
                        maxratio = (M, qhat)
    require(2 ** (5 * 36) > (336 * 36) ** 13, 'two_block_test: 2 ** (5 * 36) > (336 * 36) ** 13')
    require(37 ** 13 < 2 ** 5 * 36 ** 13, 'two_block_test: 37 ** 13 < 2 ** 5 * 36 ** 13')
    require(2084 ** 130 * 320 ** 1729 < 2 ** (50 * 320), 'two_block_test: 2084 ** 130 * 320 ** 1729 < 2 ** (50 * 320)')
    require(321 ** 1729 < 2 ** 50 * 320 ** 1729, 'two_block_test: 321 ** 1729 < 2 ** 50 * 320 ** 1729')
    print(json.dumps(dict(checked=count, equality_cases=equal, simple_minimum_size_failures=size_fail, max_rho=f'{maxratio[0]}/{maxratio[1]}'), indent=2))
