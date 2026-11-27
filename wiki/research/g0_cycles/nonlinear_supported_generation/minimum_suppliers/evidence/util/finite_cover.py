"""Complete bounded universal affine cover, using a necessary 2-adic filter.

The input alphabet contains 21 and 221. In a finite universal cover, H sends
their fixed points -7 and 37/5 to odd 2-adic integers: a negative valuation
cannot recover, and an even value becomes negative after one target letter.
Hence v2(lambda)>=-2 and H(1) is odd 2-adically. These conditions imply
H(x) is odd for every x in 1+8 Z_2, including all input block fixed points.
For an edge to another filtered state the output word is therefore uniquely
determined, for each proposed length, by following H(C_u/D_u) in Q_2.
This avoids enumerating target compositions. All box states, not a capped
closure from a seed, are included. The 5-residue is the unique payment root
and propagates automatically; no initial root is excluded.
"""

from storage import output_path
import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
import time


def carry(w):
    c, a = (0, 0)
    for e in w:
        c = 3 * c + 2**a
        a += e
    return c


def det(w):
    return 2 ** sum(w) - 3 ** len(w)


def valuation2(n):
    if not n:
        raise RuntimeError('Requirement failed: n')
    return (abs(n) & -abs(n)).bit_length() - 1


def compositions(n, a):
    if n == 1:
        if a > 0:
            yield (a,)
        return
    for first in range(1, a - n + 2):
        for tail in compositions(n - 1, a - first):
            yield ((first,) + tail)


def make_engine(lam0, prime, amax, tmax, ib, jb, s, r, mb, amin=1):
    if not (amax > amin >= 1 and tmax >= 1 and (prime in (1, 5, 7))):
        raise RuntimeError(
            'Requirement failed: amax > amin >= 1 and tmax >= 1 and (prime in (1, 5, 7))'
        )
    if not s >= 2 * amin:
        raise RuntimeError('Requirement failed: s >= 2 * amin')
    L = 2**s * 3**r * prime
    blocks = [
        (2,) * a + (1,) * t for a in range(amin, amax + 1) for t in range(1, tmax + 1)
    ]
    params = [(len(u), sum(u), carry(u), det(u)) for u in blocks]
    w0, w1 = ((2,) * amin + (1,), (2,) * (amin + 1) + (1,))
    q0, q1 = (Q(carry(w0), det(w0)), Q(carry(w1), det(w1)))
    difference = q1 - q0
    if (
        not valuation2(difference.numerator) - valuation2(difference.denominator)
        == 2 * amin + 1
    ):
        raise RuntimeError(
            'Requirement failed: valuation2(difference.numerator) - valuation2(difference.denominator) == 2 * amin + 1'
        )
    modulus = 2 ** (2 * amin + 1)
    center = q0.numerator * pow(q0.denominator, -1, modulus) % modulus
    lambdas = {}
    states = []
    for i, j in product(range(-ib, ib + 1), range(-jb, jb + 1)):
        lam = lam0 * Q(3) ** i * Q(2) ** j
        scaled = lam * L
        if scaled.denominator != 1:
            continue
        lamL = int(scaled)
        if valuation2(lamL) - s < -2 * amin:
            continue
        if prime > 1:
            if not lamL % prime:
                raise RuntimeError('Requirement failed: lamL % prime')
        lambdas[i, j] = lamL
        residue = (2**s - lamL * center) % 2 ** (s + 1)
        first = -mb * L + (residue + mb * L) % 2 ** (s + 1)
        states.extend(((i, j, M) for M in range(first, mb * L + 1, 2 ** (s + 1))))

    def nexts(st, bi, witness=False):
        i, j, M = st
        n, A, cu, du = params[bi]
        lamL = lambdas[i, j]
        numerator = lamL * cu + M * du
        if not numerator % 2**s == 0:
            raise RuntimeError('Requirement failed: numerator % 2 ** s == 0')
        yn, yd = (numerator // 2**s, L // 2**s * du)
        if not (yn % 2 and yd % 2):
            raise RuntimeError('Requirement failed: yn % 2 and yd % 2')
        Av, Cv = (0, 0)
        out, word = ([], [])
        for nv in range(1, n + 2):
            z = 3 * yn + yd
            if z == 0:
                break
            e = valuation2(z)
            if not e >= 1:
                raise RuntimeError('Requirement failed: e >= 1')
            yn = z // 2**e
            Cv = 3 * Cv + 2**Av
            Av += e
            word.append(e)
            if nv < n - 1:
                continue
            k, h = (nv - n, Av - A)
            i2, j2 = (i + k, j - h)
            if abs(h) > 1 or (i2, j2) not in lambdas:
                continue
            lk = lamL * 3**k if k >= 0 else Q(lamL, 3)
            term = lk * cu
            if isinstance(term, Q):
                if term.denominator != 1:
                    continue
                term = int(term)
            num = 3**nv * M - term + L * Cv
            if num % 2**Av:
                continue
            M2 = num // 2**Av
            if abs(M2) > mb * L or (M2 + lambdas[i2, j2] * center - 2**s) % 2 ** (
                s + 1
            ):
                continue
            st2 = (i2, j2, M2)
            if prime > 1:
                root = -M * pow(lamL, -1, prime) % prime
                root2 = -M2 * pow(lambdas[i2, j2], -1, prime) % prime
                if not root2 == (3**n * root + cu) * pow(2**A, -1, prime) % prime:
                    raise RuntimeError(
                        'Requirement failed: root2 == (3 ** n * root + cu) * pow(2 ** A, -1, prime) % prime'
                    )
            out.append((st2, tuple(word)) if witness else st2)
        return out

    def brute(st, bi):
        i, j, M = st
        n, A, cu, _ = params[bi]
        result = set()
        for k, h in product((-1, 0, 1), repeat=2):
            i2, j2 = (i + k, j - h)
            nv, Av = (n + k, A + h)
            if (i2, j2) not in lambdas or nv < 1 or Av < nv:
                continue
            for v in compositions(nv, Av):
                num = Q(3) ** nv * M - lambdas[i, j] * Q(3) ** k * cu + L * carry(v)
                M2 = num / 2**Av
                if M2.denominator != 1 or abs(M2) > mb * L:
                    continue
                M2 = int(M2)
                if (M2 + lambdas[i2, j2] * center - 2**s) % 2 ** (s + 1):
                    continue
                result.add(((i2, j2, M2), v))
        return result

    return (L, blocks, lambdas, states, nexts, brute)


def run(args):
    start = time.monotonic()
    L, blocks, lambdas, states, nexts, brute = make_engine(
        Q(args.lam),
        args.prime,
        args.amax,
        args.tmax,
        args.ib,
        args.jb,
        args.s,
        args.r,
        args.mb,
        getattr(args, 'amin', 1),
    )
    if args.check:
        sample = states[:: max(1, len(states) // 200)]
        for st in sample:
            for bi in range(len(blocks)):
                if not set(nexts(st, bi, True)) == brute(st, bi):
                    raise RuntimeError(
                        'Requirement failed: set(nexts(st, bi, True)) == brute(st, bi)'
                    )
        print('brute comparison passed', len(sample), flush=True)
    alive = set(states)
    counts = [len(alive)]
    E = {}
    for st in states:
        row = []
        for bi in range(len(blocks)):
            outs = nexts(st, bi)
            if not outs:
                break
            row.append(outs)
        if len(row) == len(blocks):
            E[st] = row
    alive = set(E)
    counts.append(len(alive))
    while alive:
        kept = {
            st
            for st in alive
            if all((any((t in alive for t in outs)) for outs in E[st]))
        }
        if kept == alive:
            break
        alive = kept
        counts.append(len(alive))
    result = dict(
        parameters=vars(args),
        box_complete=True,
        filtered_states=len(states),
        elimination_counts=counts,
        survivors=len(alive),
        seconds=time.monotonic() - start,
    )
    if args.prime > 1:
        result['initial_roots'] = dict(
            Counter(
                (
                    -M * pow(lambdas[i, j], -1, args.prime) % args.prime
                    for i, j, M in states
                )
            )
        )
    result['sample'] = [
        [str(Q(lambdas[i, j], L)), str(Q(M, L))] for i, j, M in sorted(alive)[:20]
    ]
    if args.output:
        result['states'] = [[i, j, M] for i, j, M in sorted(alive)]
        Path(args.output).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'states'}), flush=True)
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--lam', default='11/18')
    p.add_argument('--prime', type=int, default=1)
    p.add_argument('--amax', type=int, default=4)
    p.add_argument('--amin', type=int, default=1)
    p.add_argument('--tmax', type=int, default=2)
    p.add_argument('--ib', type=int, default=2)
    p.add_argument('--jb', type=int, default=3)
    p.add_argument('--s', type=int, default=8)
    p.add_argument('--r', type=int, default=4)
    p.add_argument('--mb', type=int, default=8)
    p.add_argument('--check', action='store_true')
    p.add_argument('--output')
    run(p.parse_args())
