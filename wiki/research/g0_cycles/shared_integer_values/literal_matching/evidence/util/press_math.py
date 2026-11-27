"""Exact integer witnesses for periodic potentials and block offsets."""
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
from bit_transport import cap, rational_cycle

def phi(n):
    result, p = (n, 2)
    while p * p <= n:
        if n % p == 0:
            result -= result // p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        result -= result // n
    return result

def periodic_obstruction(M):
    q, b = (M, 0)
    while q % 2 == 0:
        q //= 2
        b += 1
    q0 = q
    while q0 % 3 == 0:
        q0 //= 3
    u = phi(q0)
    K = 1 + u * max(0, (b - 1 + u - 1) // u)
    v = phi(q)
    E = K + v * ((K + v - 1) // v)
    word = [1] * (K - 1) + [E - K + 1]
    C, D = (3 ** K - 2 ** K, (1 << E) - 3 ** K)
    if not (K >= b and D > 0 and (gcd(D, M) == 1) and ((C + D) % M == 0)):
        raise AssertionError('Failed obligation: K >= b and D > 0 and (gcd(D, M) == 1) and ((C + D) % M == 0)')
    values = rational_cycle(word)
    residue = [x.numerator * pow(x.denominator, -1, M) % M for x in values]
    if not residue[0] == M - 1:
        raise AssertionError('Failed obligation: residue[0] == M - 1')
    witnesses = []
    for i, e in enumerate(word):
        mod = M << e + 1
        x = values[i]
        n = x.numerator * pow(x.denominator, -1, mod) % mod
        while n < 5 or n % 3 == 0 or (3 * n + 1) // (1 << e) < 5:
            n += mod
        z = 3 * n + 1
        if not z & -z == 1 << e:
            raise AssertionError('Failed obligation: z & -z == 1 << e')
        m = z >> e
        if not (n % M == residue[i] and m % M == residue[(i + 1) % K]):
            raise AssertionError('Failed obligation: n % M == residue[i] and m % M == residue[(i + 1) % K]')
        if not (n % 3 and m % 3 and m % 2):
            raise AssertionError('Failed obligation: n % 3 and m % 3 and m % 2')
        witnesses.append([n, m, e])
    n, m = (12 * M - 1, 18 * M - 1)
    if not (3 * n + 1 == 2 * m and n % M == m % M == M - 1 and n % 3 and m % 3):
        raise AssertionError('Failed obligation: 3 * n + 1 == 2 * m and n % M == m % M == M - 1 and n % 3 and m % 3')
    return dict(M=M, word=word, C=str(C), D=str(D), rational_start=str(values[0]), residue=residue, one_edge=[n, m, 1], cycle_edges=witnesses)

def block(k, e):
    K = k + 1
    seed = (1 << K) - 1
    if seed % 3 == 0:
        return None
    values = [3 ** i * (1 << K - i) - 1 for i in range(K)]
    n = values[-1]
    z = 3 * n + 1
    target, R = (z >> e, z % (1 << e))
    if target < 5 or not target % 2 or (not target % 3) or (R == 0) or R % 18:
        return None
    for a, b in zip(values, values[1:]):
        if not 3 * a + 1 == 2 * b:
            raise AssertionError('Failed obligation: 3 * a + 1 == 2 * b')
    E = k + e
    C, D = (3 ** K - 2 ** K, (1 << E) - 3 ** K)
    offset_num = C - (R << k)
    if not target << E == 3 ** K * seed + offset_num:
        raise AssertionError('Failed obligation: target << E == 3 ** K * seed + offset_num')
    word = [1] * k + [e]
    if not cap(word):
        raise AssertionError('Failed obligation: cap(word)')
    return dict(k=k, seed=seed, last=n, target=target, e=e, R=R, K=K, E=E, D=str(D), offset=str(Fraction(offset_num, 1 << E)), positive_offset=offset_num > 0, word=word)

def main():
    periodic = [periodic_obstruction(M) for M in [2, 4, 6, 8, 9, 18, 32, 54, 72, 162, 100]]
    if not (3 * 35 + 1 == 2 * 53 and 3 * 1493 + 1 == 128 * 35):
        raise AssertionError('Failed obligation: 3 * 35 + 1 == 2 * 53 and 3 * 1493 + 1 == 128 * 35')
    if not all((n % 18 == 17 for n in [35, 53, 1493])):
        raise AssertionError('Failed obligation: all((n % 18 == 17 for n in [35, 53, 1493]))')
    first, first_positive_gap = (None, None)
    for k in range(1, 129):
        for e in range(5, (3 ** (k + 1)).bit_length() + 1):
            row = block(k, e)
            if row is not None and row['positive_offset']:
                if first is None:
                    first = row
                if int(row['D']) > 0 and first_positive_gap is None:
                    first_positive_gap = row
        if first_positive_gap is not None:
            break
    if not (first is not None and first_positive_gap is not None):
        raise AssertionError('Failed obligation: first is not None and first_positive_gap is not None')
    out = dict(periodic_potential=periodic, shortest_in_search=first, positive_gap_block=first_positive_gap)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(dict(periods=[r['M'] for r in periodic], shortest_in_search=first, positive_gap_block=first_positive_gap), indent=2))
if __name__ == '__main__':
    main()
