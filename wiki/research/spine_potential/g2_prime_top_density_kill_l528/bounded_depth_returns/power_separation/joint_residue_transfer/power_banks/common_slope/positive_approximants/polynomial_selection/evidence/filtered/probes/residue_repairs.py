"""First tests of past/future CRT and finite residue automata; exact arithmetic."""

from paths import OUTPUT

from itertools import product
from pathlib import Path
import json
import math
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from filtration import fixture, EVID
from util.boundary import require


def residue(code, a, b, M):
    mod = b ** len(code)
    return -M * sum(e * b**j * pow(a, -j - 1, mod) for j, e in enumerate(code)) % mod


def crt(r, m, s, n):
    require(math.gcd(m, n) == 1, 'coprime CRT')
    return r + m * ((s - r) * pow(m, -1, n) % n)


def past_future():
    out = []
    for name in ('Thue_Morse', 'lcg_1'):
        code, N = fixture(name, [[2, 3], [3, 2]])
        a, b, M = 243, 128, 115
        for n in (1, 8, 16, 24, 48):
            for m in (8, 16, 32):
                # The guarded normalized sequence starts at the original root
                # for these 23/32 fixtures. Retain its original N symbolically.
                # y0=(805*3^N+2187)/792, exact from the fixed source identity.
                P = a**n
                Q = b**m
                past = M * sum(code[j] * a ** (n - 1 - j) * b**j for j in range(n))
                rp = past * pow(b, -n, P) % P
                rf = residue(code[n : n + m], a, b, M)
                combined = crt(rp, P, rf, Q)
                # Compute the actual state mod P*Q without materializing 3^N.
                target = P * Q
                modulus = 792 * b**n * target
                raw = (805 * pow(3, N, modulus) + 2187) % modulus
                require(raw % 792 == 0, 'exact original normalization division')
                y0mod = raw // 792
                numerator = (a**n * y0mod + past) % (b**n * target)
                require(numerator % b**n == 0, 'exact actual cut division')
                actual = numerator // b**n
                require(
                    actual % P == rp and actual % Q == rf,
                    'actual original cut residues',
                )
                require(actual == combined, 'CRT is exactly the existing state residue')
                out.append(
                    dict(
                        name=name,
                        original_N=N,
                        n=n,
                        m=m,
                        past_modulus=P,
                        future_modulus=Q,
                        index=P * Q,
                        residue=combined,
                        extra_index=1,
                    )
                )
    print(
        'past/future',
        len(out),
        'all indices exactly a^n b^m, extra factor 1',
        flush=True,
    )
    return out


def residue_automata():
    out = []
    for a, b, M, coset in ((3, 2, 1, 0), (5, 4, 1, 0), (243, 128, 115, 106)):
        for h in range(1, 9):
            words = list(product((0, 1), repeat=h))
            modulus = M * b**h
            states = {
                w: crt(residue(w, a, b, M), b**h, coset, M)
                if M > 1
                else residue(w, a, b, M)
                for w in words
            }
            require(
                len(set(states.values())) == 2**h,
                'one distinct residue per binary word',
            )
            edges = []
            for w in words:
                y = states[w]
                base, rem = divmod(a * y + M * w[0], b)
                require(rem == 0, 'allowed first step')
                for bit in (0, 1):
                    v = w[1:] + (bit,)
                    delta = states[v] - base
                    require(delta % (M * b ** (h - 1)) == 0, 'overlap consistency')
                    lift = (delta // (M * b ** (h - 1)) * pow(a, -1, b)) % b
                    ylift = y + modulus * lift
                    if ylift == 0:
                        ylift += modulus * b
                    require(
                        ylift > 0
                        and (a * ylift + M * w[0]) // b % modulus == states[v],
                        'actual positive integer realizes every graph edge',
                    )
                    edges.append((w, v, lift))
            indeg = {w: 0 for w in words}
            for u, v, k in edges:
                indeg[v] += 1
            require(all(n == 2 for n in indeg.values()), 'full binary de Bruijn graph')
            require(
                any(u == v for u, v, k in edges), 'cycles survive at every tested depth'
            )
            out.append(
                dict(
                    a=a,
                    b=b,
                    M=M,
                    coset=coset,
                    h=h,
                    vertices=len(words),
                    edges=len(edges),
                    all_edges_positive=True,
                    de_bruijn=True,
                )
            )
    print(
        'residue automata',
        len(out),
        'all full de Bruijn graphs; no finite residue emptiness',
        flush=True,
    )
    return out


if __name__ == '__main__':
    result = {'past_future': past_future(), 'automata': residue_automata()}
    (OUTPUT / 'residue_repairs.json').write_text(json.dumps(result, indent=1) + '\n')
    print('ALL REPAIR CHECKS PASS', flush=True)
