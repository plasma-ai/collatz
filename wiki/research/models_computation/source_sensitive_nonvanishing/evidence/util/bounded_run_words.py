"""Test the fully paid repetition lemma and its bounded-run supplier repair."""
from checks import require
from fractions import Fraction as F
from itertools import product
import math
import random

from fixtures import least_t0, chain, native_ok, pred, history, Rstar, V0, EPS_WORD

p, q, R = 243, 128, 115
checks = 0

def need(test, label):
    global checks
    checks += 1
    require(test, label)

def repeats(t, ds):
    ts, actual = chain(t, len(ds))
    need(actual == ds and native_ok(t, ds), 'one native source supplies every compared endpoint')
    eps = [9-d for d in ds]
    ys = [R*u-9 for u in ts]
    witnesses = 0
    for j in range(len(eps)):
        for h in range(1, len(eps)-j+1):
            n = h
            while j+n < len(eps) and eps[j+n] == eps[j+n-h]:
                n += 1
            H = sum(eps[j+k] * q**k * p**(h-1-k) for k in range(h))
            D = (p**h-q**h)*ys[j] + R*H
            need(D > 0 and D % q**n == 0, 'same-source periodic numerator is nonzero and highly divisible')
            need(q**n <= D < p**h*(ys[j]+1), 'whole periodic coefficient price')
            need(q**(n+j) < p**(h+j)*(ys[0]+1), 'prefix transported with unchanged source')
            if n > h:
                witnesses += 1
    return witnesses

def main():
    repeat_count = 0
    for B in range(1, 9):
        for digits in product((8, 9), repeat=B):
            ds = list(digits)
            repeat_count += repeats(least_t0(ds), ds)
    fixture_repeats = [repeats(1510035, [9,9,8]), repeats(V0, [9-int(c) for c in EPS_WORD])]

    # Exact probability estimate: use a random binary input b and replace each
    # input bit with 01 or 10. For every n>=64, forbid a collision between
    # length-n output windows starting at 0<=i<j<=floor(15n/2).
    # Every one-pair event has probability at most 2^(2-floor(n/2)).
    # There are <32 n^2 pairs. Summing the deliberately coarse bounds gives:
    N = 64
    m = N//2
    tail_bound = F(8*m*m + 20*m + 29, 2**(m-8))
    need(tail_bound == F(8861, 16777216) and tail_bound < 1,
         'a positive-measure all-scale bounded-run noncollision class')

    # Exhaustive finite verification of the probability bound, including odd
    # offsets and overlapping occurrences. This tests the proposed local
    # combinatorial lemma, not just samples from the eventual construction.
    probability_cases = 0
    for n in range(4, 13):
        for i in range(2):
            for shift in range(1, 8):
                j = i + shift
                bits = (j+n+1)//2
                matches = 0
                for source in product((0,1), repeat=bits):
                    word = ''.join('01' if b == 0 else '10' for b in source)
                    matches += word[i:i+n] == word[j:j+n]
                need(F(matches, 2**bits) <= F(1, 2**(n//2-2)),
                     'even/odd and overlapping collision probability bound')
                probability_cases += 1

    rng = random.Random(10907)
    bits = [rng.randrange(2) for _ in range(4096)]
    word = ''.join('01' if b == 0 else '10' for b in bits)
    need('000' not in word and '111' not in word, 'all output runs have length at most two')
    noncollision_windows = 0
    for n in range(64, 961):
        stop = 15*n//2
        need(stop+n <= len(word), 'entire tested window interval exists')
        mask = (1 << n)-1
        value = int(word[:n], 2)
        seen = {value}
        for j in range(1, stop+1):
            value = ((value << 1) | int(word[j+n-1])) & mask
            need(value not in seen, 'finite bounded-run word has no early equal windows')
            seen.add(value)
        noncollision_windows += stop+1

    # A finite realization is retained at exactly one positive ordinary source.
    # Horner accumulation avoids a large sum of separately exponentiated terms.
    eps = [int(ch) for ch in word]
    ds = [9-e for e in eps]
    C = 0
    for j, d in enumerate(ds):
        C = p*C + d*(1 << (7*j))
    modulus = 1 << (7*len(ds))
    t = (C * pow(pow(p, len(ds), modulus), -1, modulus)) % modulus or modulus
    ts, actual = chain(t, len(ds))
    need(actual == ds and native_ok(t, ds), 'all 8192 letters realized by this one finite native source')
    s = t
    old = []
    while True:
        u, d = pred(s)
        if u is None:
            break
        old.append(d)
        s = u
    full = list(reversed(old)) + ds
    need(history(ts[-1]) == (len(full), sum(a!=b for a,b in zip(full,full[1:])), s),
         'finite stress includes complete inverse history')
    out = dict(checks=checks, periodic_test_words=510, repetition_witnesses=repeat_count,
               fixture_repetitions=fixture_repeats, probability_cases=probability_cases,
               infinite_word_tail_bound=str(tail_bound), finite_seed=10907,
               finite_output_length=len(word), tested_n=[64,960],
               finite_distinct_windows=noncollision_windows, source_bits=t.bit_length(),
               source_hex=hex(t), root_hex=hex(s), earlier_root_steps=len(old),
               depth=len(full), switches=sum(a!=b for a,b in zip(full,full[1:])),
               exact_clock=Rstar(ts[-1]),
               infinite_ordinary_source_supplied=False,
               source_conditioned_repetition_theorem_refuted=False)

    return out
