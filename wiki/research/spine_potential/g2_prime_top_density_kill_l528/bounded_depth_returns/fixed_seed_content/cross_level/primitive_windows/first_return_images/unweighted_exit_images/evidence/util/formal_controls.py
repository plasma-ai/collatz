"""Exact first tests for the future-minimum repair; formal, not integer DIV.

Also tests the X2 cancellation inference, the BR2 entropy correction, and
finite ordinary-integer realizability of the countertape's prefixes.
Run from the repository root; writes only the supplied JSON path.
"""
from fractions import Fraction as F
from math import log2, sqrt
from pathlib import Path
import json
import sys


def coverage(qmax):
    intervals = []
    for q in range(qmax + 1):
        f = F(9, 8) ** q
        for m in range(qmax + 2):
            lo, hi = max(F(1), F(9, 8) * 2**m / f), min(F(2), F(5, 4) * 2**m / f)
            if lo <= hi:
                intervals.append((lo, hi, q, m))
    reach = F(1)
    used = []
    for lo, hi, q, m in sorted(intervals):
        if lo > reach:
            break
        if hi > reach:
            reach = hi
            used.append([str(lo), str(hi), q, m])
    return reach == 2, used


def stage(h, qmax):
    for n in range(h, h + qmax + 1):
        e = h + 2*n
        base = h + 3*n + 1
        k = (3**e).bit_length() - 1 - base
        if not (k > 0):
            raise AssertionError('Failed obligation: k > 0')
        r = F(3**e, 2**(base+k))
        if F(9, 8) <= r <= F(5, 4):
            b = 1 + F(9, 2) * F(9, 8)**n / 2**k - F(5, 2**k)
            if not (0 < b < 2):
                raise AssertionError('Failed obligation: 0 < b < 2')
            return n, k, r, b
    raise AssertionError("Coverage failed")


def pair(word):
    a, b = 1, 0
    for t, ch in enumerate(word):
        if ch == 'E':
            a, b = 3*a, 3*b
        else:
            b += 2**t
    return a, b


def realizer(word):
    a, b, r = 1, 0, 0
    for t, ch in enumerate(word):
        if not ((a * r + b) % 2 ** t == 0):
            raise AssertionError('Failed obligation: (a * r + b) % 2 ** t == 0')
        bit = ((ch == 'C') - ((a*r+b) // 2**t)) % 2
        r += bit*2**t
        if ch == 'E':
            a, b = 3*a, 3*b
        else:
            b += 2**t
    return r + 2**len(word)


def main(out):
    for qmax in range(1, 65):
        covered, intervals = coverage(qmax)
        if covered:
            break
    if not (covered):
        raise AssertionError('Failed obligation: covered')
    # Uniform parameter selection, including much larger depths than the tape.
    parameter_checks = [stage(h, qmax) for h in range(12, 151)]
    words, starts, anchors, blocks = [], [], [], []
    t, y = 0, F(2**16)
    real_values = [y]
    for j in range(40):
        h = 12+j//16
        n, k, r, b = stage(h, qmax)
        word = 'E'*h+'C'+'EEC'*n+'C'*k
        a, e = pair(word)
        if not (F(a, 2 ** len(word)) == r):
            raise AssertionError('Failed obligation: F(a, 2 ** len(word)) == r')
        if not (F(e, 2 ** len(word)) == b):
            raise AssertionError('Failed obligation: F(e, 2 ** len(word)) == b')
        ynext = r*y+b
        if not (y < ynext < F(3, 2) * y):
            raise AssertionError('Failed obligation: y < ynext < F(3, 2) * y')
        if not (2 ** h <= y):
            raise AssertionError('Failed obligation: 2 ** h <= y')
        z = y
        block_values = [y]
        for ch in word:
            z = F(3, 2)*z if ch == 'E' else (z+1)/2
            block_values.append(z)
        if not (z == ynext):
            raise AssertionError('Failed obligation: z == ynext')
        if not (min(block_values[1:-1]) > ynext):
            raise AssertionError('Failed obligation: min(block_values[1:-1]) > ynext')
        starts.append(t)
        anchors.append(t+h+1)
        blocks.append(dict(j=j, h=h, n=n, k=k, length=len(word), r=str(r), b=str(b)))
        words.append(word)
        real_values.extend(block_values[1:])
        t += len(word)
        y = ynext
    tape = ''.join(words)
    depths = [0]*(len(tape)+1)
    for i in range(len(tape)-1, -1, -1):
        depths[i] = depths[i+1]+1 if tape[i] == 'E' else 0
    for a in anchors:
        if not (depths[a] == 2):
            raise AssertionError('Failed obligation: depths[a] == 2')
        if not (all((3 * depths[s] - 2 * (s - a) <= 6 for s in range(a, len(tape))))):
            raise AssertionError('Failed obligation: all((3 * depths[s] - 2 * (s - a) <= 6 for s in range(a, len(tape))))')
    suffix_min, mins = real_values[-1], []
    for i in range(len(tape)-1, -1, -1):
        if real_values[i] <= suffix_min:
            mins.append(i)
            suffix_min = real_values[i]
    if not (sorted(mins) == starts):
        raise AssertionError('Failed obligation: sorted(mins) == starts')
    # Three blocks of a single ordinary integer, without infinite claims.
    prefix = ''.join(words[:3])
    integer_seed = realizer(prefix)
    z = integer_seed
    izs = [z]
    for ch in prefix:
        if not ((z % 2 == 0) == (ch == 'E')):
            raise AssertionError("Failed obligation: (z % 2 == 0) == (ch == 'E')")
        z = 3*z//2 if ch == 'E' else (z+1)//2
        izs.append(z)
    end = 0
    for word in words[:3]:
        begin, end = end, end+len(word)
        if not (izs[begin] < izs[end]):
            raise AssertionError('Failed obligation: izs[begin] < izs[end]')
        if not (2 * izs[end] < 3 * izs[begin]):
            raise AssertionError('Failed obligation: 2 * izs[end] < 3 * izs[begin]')
        if not (min(izs[begin + 1:end]) > izs[end]):
            raise AssertionError('Failed obligation: min(izs[begin + 1:end]) > izs[end]')
    # A separate repair grants the desired intersection, but still cannot
    # force a deficient prefix from word geometry. These aperiodic blocks
    # have depth-two pd future minima and every homogeneous prefix >= 1.
    ballot_blocks = ['EEC'*(j+4)+'EC' for j in range(10)]
    ballot_checks = 0
    for word in ballot_blocks:
        e = 0
        for n, ch in enumerate(word, 1):
            e += ch == 'E'
            if not (3 ** e >= 2 ** n):
                raise AssertionError('Failed obligation: 3 ** e >= 2 ** n')
            ballot_checks += 1
        if not (3 ** e > 2 ** len(word)):
            raise AssertionError('Failed obligation: 3 ** e > 2 ** len(word)')
        if not ('EEE' not in word):
            raise AssertionError("Failed obligation: 'EEE' not in word")
    ballot_prefix = ''.join(ballot_blocks)
    ballot_seed = realizer(ballot_prefix)
    z, lowest = ballot_seed, ballot_seed
    for ch in ballot_prefix:
        if not ((z % 2 == 0) == (ch == 'E')):
            raise AssertionError("Failed obligation: (z % 2 == 0) == (ch == 'E')")
        z = 3*z//2 if ch == 'E' else (z+1)//2
        lowest = min(lowest, z)
    if not (lowest == ballot_seed):
        raise AssertionError('Failed obligation: lowest == ballot_seed')
    def quality(v, y):
        val = abs(v[0]*y+v[1])
        if not (val):
            raise AssertionError('Failed obligation: val')
        return F(val & -val, abs(v[0])+abs(v[1]))
    # Generic additive cancellation test, no genuineness asserted.
    v1 = (1, 1)
    v2 = (-1, 2**20-1)
    vs = (0, 2**20)
    if not (quality(vs, 2) > max(quality(v1, 2), quality(v2, 2))):
        raise AssertionError('Failed obligation: quality(vs, 2) > max(quality(v1, 2), quality(v2, 2))')
    # Maximum block entropy with E runs 0,1,2 at the critical E density.
    rho = 1/log2(3)
    mu = rho/(1-rho)
    # p_i proportional to x**i; mean mu.
    x = (mu-1+sqrt((1-mu)**2+4*(2-mu)*mu))/(2*(2-mu))
    ps = [x**r/(1+x+x*x) for r in range(3)]
    entropy = -sum(p*log2(p) for p in ps)/(1+mu)
    p_two_symbol = mu-1
    old_entropy = (-p_two_symbol*log2(p_two_symbol)-(1-p_two_symbol)*log2(1-p_two_symbol))/(1+mu)
    if not (entropy > old_entropy):
        raise AssertionError('Failed obligation: entropy > old_entropy')
    result = dict(coverage_qmax=qmax, coverage_intervals=intervals,
                  parameter_checks=len(parameter_checks), blocks=blocks,
                  tape_length=len(tape), finite_minima=starts,
                  shallow_pd_anchors=anchors, ordinary_prefix_length=len(prefix),
                  ordinary_seed=str(integer_seed), ordinary_seed_bits=integer_seed.bit_length(),
                  intersecting_ballot_prefix=dict(length=len(ballot_prefix),
                      seed=str(ballot_seed), prefix_checks=ballot_checks),
                  br2=dict(critical_rho=rho, mean_E_run=mu,
                           maximizing_block_probabilities=ps,
                           entropy_per_step=entropy, restricted_entropy=old_entropy),
                  cancellation_quality=[str(quality(v,2)) for v in (v1,v2,vs)])
    Path(out).write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('blocks','ordinary_seed','coverage_intervals','finite_minima','shallow_pd_anchors')}, indent=2))


if __name__ == '__main__':
    main(sys.argv[1])
