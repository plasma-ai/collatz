"""Exact price, formal-word and literal old-head controls.

Finite parity realizers are checked on one positive integer each. They are
never asserted to be infinite H1 integer orbits. General quantifiers are in
the written proofs; these finite checks use no saved success output.
"""
from itertools import combinations
from math import gcd, comb

from common import (require, fmpq, fmpq_poly, fmpz_mat, source, contacts,
                    contact, image, v2)
from boundary import data, orbit
from cross_section import Z, determinant


def affine(word, p=3, eta=1):
    odd = intercept = 0
    for t, bit in enumerate(word):
        if bit:
            intercept = p*intercept+eta*2**t
            odd += 1
    return odd, len(word), intercept


def realizer(word, p=3, eta=1):
    odd, length, intercept = affine(word, p, eta)
    modulus = 2**length
    start = (-intercept*pow(p, -odd, modulus)) % modulus or modulus
    x = start
    for bit in word:
        require(x > 0 and x % 2 == bit, 'one positive integer realizes the entire finite parity word')
        x = (p*x+eta)//2 if bit else x//2
    require(2**length*x == p**odd*start+intercept, 'complete parity-word affine identity')
    return start


def margin(a, b, C):
    g = gcd(a, b)
    return v2(a*C+b)-v2(g)-((abs(a)+abs(b))//g).bit_length()


def ceilings():
    constants = list(range(1, 65))+[4095, 65535]+[
        int(r['start'])+1 for r in data('selected_boundaries.json')['wide']]
    for C in constants:
        bound = (C-1).bit_length()-1
        for V in range(1, 4*C.bit_length()+10):
            a, b = divmod(2**V, C)
            if margin(a, b, C) == bound:
                break
        else:
            require(False, 'explicit sharp ceiling construction found within the declared finite range')
        require(a*C+b == 2**V and margin(a, b, C) == bound, 'sharp unrestricted actual price witness')
        for precision in (1, 20, 72, 100, 134, 177, 500):
            scale = 2**max(0, precision-V)
            require((scale*(a*C+b)) % 2**precision == 0 and
                    margin(scale*a, scale*b, C) == bound, 'precision and nonzero scaling do not change primitive price')
    C = 7328629106985377705949
    a, b = 12171850900340626686479, 1620085811759747758093
    require(a*C+b == 2**146 and gcd(a, b) == 1 and margin(a, b, C) == 72,
            'explicit counterexample to a bounded-search unrestricted-price claim')


def truncations(start, count=400):
    cs, _, _, _ = orbit(start, count)
    F = fmpq_poly([])
    x, even, maximum, deepest = start, 0, -10**9, 0
    for k in range(1, count+1):
        while x % 2 == 0:
            even += 1
            x //= 2
        x = (3*x+1)//2
        F += Z**(k-1)*cs[k-1]
        a, b = image((fmpq_poly([1]), F), k)
        value = a*(start+1)+b
        require(value == 2**(k+even)*(x+1), 'complete truncation original-value identity')
        g = gcd(a, b)
        remainder = g
        while remainder % 3 == 0:
            remainder //= 3
        odd = (x+1)//2**v2(x+1)
        require(remainder == 1 and odd % g == 0, 'truncation image gcd is a power of three dividing the odd endpoint')
        height = (a+b)//g
        nu = v2(value)
        ratio = (start+1+F(fmpq(2, 3)))/(1+F(fmpq(2, 3)))/(odd//g)
        require(ratio == fmpq(2**nu, height), 'exact truncation real-side price ratio')
        m = nu-height.bit_length()
        require(fmpq(2)**m < ratio <= fmpq(2)**(m+1) and fmpq(2)**m < start+1,
                'exact logarithm-free truncation margin interval')
        maximum, deepest = max(maximum, m), max(deepest, v2(x+1))
    return maximum, deepest


def formal_words():
    word = []
    anchors = []
    for i in range(1, 13):
        depth, time = 4*i+8, len(word)
        word += [1]*depth+[0]
        for j in range(i):
            bit = (j+i*i).bit_count() % 2
            word += [1]+[0]*(1+bit)
        gap = len(word)-time-depth
        Q = 3*(depth+4)-2*gap
        require(6*i+34 <= Q <= 8*i+34 <= 5*depth and 3*(depth+3) > 2*gap,
                'formal H1 clearances include every shallow anchor')
        anchors.append((time, depth))
    scores = [3*d-2*t for t, d in anchors]
    require(all(b < a for a, b in zip(scores, scores[1:])), 'deep-anchor future scores strictly decrease')
    assets = data('block_phases.json')
    require(word[:400] == assets['designed_parity'] and
            realizer(word[:400]) == int(assets['source_realizer']), 'complete fixed 400-step control source')
    for start, expected in zip((62, 4094, 65534, int(assets['source_realizer'])),
                               ((4, 5), (10, 10), (14, 14), (12, 43))):
        require(truncations(start) == expected, 'all 400 truncations and exact finite maxima')
    for ell in (1, 2, 10, 50, 200):
        odd, length, intercept = affine([1, 0]*ell)
        require(intercept+2**length-3**odd == 2*(4**ell-3**ell), 'exact two-term repeated-block toll')
    for ell in (4, 6, 8, 10, 12):
        tolls = set()
        for chosen in combinations(range(ell), ell//2):
            stretch = []
            for j in range(ell):
                stretch += [1]+[0]*(1+int(j in chosen))
            odd, length, intercept = affine(stretch)
            require(odd == ell and length == 2*ell+ell//2 and intercept not in tolls,
                    'distinct full affine tolls at identical odd count and length')
            tolls.add(intercept)
        require(len(tolls) == comb(ell, ell//2), 'entire finite arbitrary-gap toll family')
    O = E = 0
    previous = fmpq(0)
    for i in range(1, 25):
        d = i+8
        gap = 7*(d+1)//5
        Q = 3*(d+1)-2*gap
        require(0 < Q <= 5*d and 3-2*(d+gap) < 0, 'divergent-real formal H1 clearance')
        O += d
        term = fmpq(2**(E+O)*(2**gap-1), 3**O)
        require(term > previous, 'positive real deposits increase on this formal control')
        previous = term
        E += gap


def head_controls():
    records = data('block_phases.json')['head_controls']
    require(len(records) == 24, 'complete signed, ternary and quinary old-head control domain')
    for rec in records:
        p, eta, r, d = (rec[k] for k in ('multiplier', 'offset', 'r', 'depth'))
        word = [0, 1]+[0]*r+[1]*d+[0, 1]
        start = realizer(word, p, eta)
        n, N = d+1, d+2
        F = source(start, N, p, eta)[0]
        M, L = 2*(2**r-1), 2**(r+1)
        require(start == int(rec['start']) and F == eta*(1+M*Z+L*Z**(d+1)),
                'literal source with every old-head coefficient')
        bs = contacts(F, n, N)
        require(gcd(*(int(U[0][0]) for U in bs)) == 1 and
                fmpz_mat([image(U, n, p) for U in bs]).rank() == 2,
                'unit leading ideal and full rank-two evaluated image')
        U = 1-L*Z**(d+1), eta*(1+M*Z)
        V = Z, eta*(Z+M*Z**2)
        for out in (U, V):
            contact(out, F, n, N)
        require(determinant(U, V) == -eta*L*Z**(d+2)*(1+M*Z), 'explicit independent nonzero cross at the positive clock')
        require(sum(abs(int(x)) for P in U for x in P) == 2**(r+2) == int(rec['witness_norm']) and
                M+2 == int(rec['universal_primitive_q0_nonzero_norm_lower']), 'head upper witness and exact universal lower bound')
        for Q, R in bs:
            require(R[0] == eta*Q[0] and R[1] == eta*(M*Q[0]+Q[1]), 'two complete rows imply the head-cost bound')
        D, inflation = p*Z-2, 10**50+1
        inflated = tuple((1+inflation*D)*U[i]+D**2*V[i] for i in range(2))
        for i in range(2):
            quotient, remainder = divmod(inflated[i]-(1+inflation*D)*U[i], D**2)
            require(not remainder and quotient == V[i], 'inflated relation cancels to the original reduced pair')


def run():
    ceilings()
    formal_words()
    head_controls()
