"""Exact tests for the bounded-mass supplier and the carry repair.

The infinite avoidance theorem is a counting proof, not inferred from LLL.
LLL outputs are verified relations and upper bounds only. Every ordinary
source test fixes a single positive native source through its whole word.
"""
from checks import require

from fractions import Fraction as F
import math
import random
import time

from flint import fmpz_mat

from fixtures import least_t0, native_ok, pred

P, Q, R = 243, 128, 115


def masses(c):
    positive = sum(x for x in c if x > 0)
    negative = -sum(x for x in c if x < 0)
    return positive, negative, max(positive, negative)


def homogeneous(c):
    n = len(c) - 1
    return sum(a * P**i * Q**(n-i) for i, a in enumerate(c))


def count_bound():
    # For L >= 64, m=floor(L/32), T=8L. Every constant-column
    # nonzero relation with both signed masses <=m has probability <=2^-L
    # for each of the <=2m+1 possible integer column values.
    # Number of positive/negative coefficient vectors <=binom(T+1+m,m)^2.
    # m>=L/64, (T+1+m)/m<514, e<3, 3*514<2^11.
    # Hence P(bad_L)<=L*2^(-5L/16).
    require(3 * 514 < 2 ** 11, 'carries: 3 * 514 < 2 ** 11')
    samples = []
    for L in (64, 128, 512, 4096):
        m, T = L // 32, 8 * L
        number = math.comb(T+1+m, m)**2
        require(number <= 2 ** (22 * m), 'carries: number <= 2 ** (22 * m)')
        require(2 * m + 1 <= L, 'carries: 2 * m + 1 <= L')
        samples.append(dict(L=L, m=m, T=T,
                            count_log2_upper=number.bit_length(),
                            permitted_exponent=22*m))
    # Group L=16k,...,16k+15. Exact geometric tail, from k=256.
    r, k0 = F(1, 32), 256
    tail = 256 * r**k0 * (F(k0+1, 1)/(1-r) + r/(1-r)**2)
    require(tail < F(1, 2 ** 1262), 'carries: tail < F(1, 2 ** 1262)')
    # Avoiding all these events already implies eventual noncollision
    # and aperiodicity. For C=7*4096 no smaller L can meet the LWB budget.
    return dict(samples=samples, L0=4096, all_large_L_tail_less_than="2^-1262",
                forbidden_signed_mass="floor(L/32)", T="8L",
                LWB_counterexample_C=7*4096)


def source(word):
    ds = [9-e for e in word]
    t = least_t0(ds)
    require(native_ok(t, ds), 'carries: native_ok(t, ds)')
    ts = [t]
    for d in ds:
        num = P*ts[-1]-d
        require(num % Q == 0, 'carries: num % Q == 0')
        ts.append(num//Q)
    ys = [R*v-9 for v in ts]
    require(all((y > 0 for y in ys)), 'carries: all((y > 0 for y in ys))')
    require(all((Q * ys[j + 1] == P * ys[j] + R * word[j] for j in range(len(word)))), 'carries: all((Q * ys[j + 1] == P * ys[j] + R * word[j] for j in range(len(word))))')
    root, history = t, []
    while True:
        old, d = pred(root)
        if old is None:
            break
        history.append(d)
        root = old
    older = list(reversed(history))
    require(native_ok(root, older + ds), 'complete inverse root and every native macro')
    return t, ys, root, older


def pair_obstruction():
    rng = random.Random(10902)
    word = [0]*8+[1]+[rng.randrange(2) for _ in range(15)]
    t, ys, root, older = source(word)
    c0, c1 = [-P, Q, 0], [0, -P, Q]
    require(sum((c * y for c, y in zip(c0, ys))) == 0, 'carries: sum((c * y for c, y in zip(c0, ys))) == 0')
    require(sum((c * y for c, y in zip(c1, ys))) == 0, 'carries: sum((c * y for c, y in zip(c1, ys))) == 0')
    e0 = [sum(c0[i]*word[i+j] for i in range(3)) for j in range(len(word)-2)]
    e1 = [sum(c1[i]*word[i+j] for i in range(3)) for j in range(len(word)-2)]
    require(all((a == b == 0 for a, b in zip(e0[:6], e1[:6]))), 'carries: all((a == b == 0 for a, b in zip(e0[:6], e1[:6])))')
    require(next((i for i, a in enumerate(e0) if a)) == 7, 'carries: next((i for i, a in enumerate(e0) if a)) == 7')
    require(next((i for i, a in enumerate(e1) if a)) == 6, 'carries: next((i for i, a in enumerate(e1) if a)) == 6')
    require(e0[7] == e1[6] == Q, 'carries: e0[7] == e1[6] == Q')
    require(masses(c0)[2] == masses(c1)[2] == P, 'carries: masses(c0)[2] == masses(c1)[2] == P')
    # If a*c0+b*c1 !=0, its first nonzero coefficient is -243a
    # (or -243b if a=0). This is a universal proof for the whole span,
    # including primitive integer points, by Gauss's lemma.
    tested = 0
    for a in range(-12,13):
        for b in range(-12,13):
            if a == b == 0:
                continue
            c = [a*x+b*y for x,y in zip(c0,c1)]
            g = math.gcd(*c)
            c = [x//g for x in c]
            require(masses(c)[2] >= P, 'carries: masses(c)[2] >= P')
            require(homogeneous(c) == 0, 'carries: homogeneous(c) == 0')
            tested += 1
    return dict(word="".join(map(str,word)), t0=str(t), y0=str(ys[0]),
                inverse_root=str(root), older_digits=older,
                c0=c0, c1=c1, zero_window_length=6,
                first_jump_positions=[7,6], first_jumps=[128,128],
                primitive_combinations_checked=tested,
                universal_nonzero_primitive_mass_lower=243)


def zero_lattice(B, seed):
    rng = random.Random(seed)
    word = [rng.randrange(2) for _ in range(B)]
    t, ys, root, older = source(word)
    n = len(ys)
    K = 2**100
    rows = []
    for i in range(n):
        row = [int(i==j) for j in range(n)]+[K*ys[i]]
        rows.append(row)
    begin = time.monotonic()
    reduced = fmpz_mat(rows).lll()
    relations = []
    for i in range(reduced.nrows()):
        c = [int(reduced[i,j]) for j in range(n)]
        evaluation = sum(a*y for a,y in zip(c,ys))
        require(int(reduced[i, n]) == K * evaluation, 'carries: int(reduced[i, n]) == K * evaluation')
        if evaluation:
            continue
        require(math.gcd(*c) == 1, 'carries: math.gcd(*c) == 1')
        pos, neg, m = masses(c)
        sourceful = homogeneous(c) != 0
        relations.append(dict(c=c, positive=pos, negative=neg, mass=m,
                              sourceful=sourceful))
    rank = fmpz_mat([z['c'] for z in relations]).rank()
    require(rank == B, 'carries: rank == B')
    mass255 = [z for z in relations if z['mass'] <=255]
    nonideal = [z for z in relations if z['sourceful']]
    return dict(B=B, seed=seed, word="".join(map(str,word)),
                t0=str(t), y0=str(ys[0]), inverse_root=str(root),
                older_digits=older, kernel_rank=rank,
                mass255_count=len(mass255),
                mass255_sourceful_count=sum(z['sourceful'] for z in mass255),
                min_mass=min(z['mass'] for z in relations),
                sourceful_min_mass_LLL=min((z['mass'] for z in nonideal), default=None),
                sourceful_rows=nonideal,
                seconds=round(time.monotonic()-begin,3))


def return_rigidity():
    # q*k_next=p*k+e, |e|<=m<p: positive and negative k cannot reach zero
    # or cross sign. This finite test is supplementary to p*k+e's sign.
    checks = 0
    for p,q in ((243,128),(9,8),(2187,2048),(3125,128)):
        for k in range(-10,11):
            if not k:
                continue
            for e in range(-(p-1),p):
                a = p*k+e
                if a % q:
                    continue
                kn = a//q
                require(kn * k > 0, 'carries: kn * k > 0')
                checks += 1
    # The first failing mass is p, attained by the native source-factor
    # relation on epsilon=010: k=epsilon, e=q*eps_next-p*eps.
    word = [0,1,0,0]
    t, ys, root, older = source(word)
    z = [Q*ys[j+1]-P*ys[j] for j in range(len(word))]
    require(z == [R * x for x in word], 'carries: z == [R * x for x in word]')
    es = [Q*word[j+1]-P*word[j] for j in range(len(word)-1)]
    require(es[:2] == [Q, -P], 'carries: es[:2] == [Q, -P]')
    return dict(native_transition_checks=checks, sharp_word="0100",
                t0=str(t), y0=str(ys[0]), inverse_root=str(root),
                older_digits=older, z=z, e=es,
                failure_threshold=243)


def main():
    out = dict(counting=count_bound(), pair_obstruction=pair_obstruction(),
               return_rigidity=return_rigidity(), zero_lattices=[])
    print('COUNTING', out['counting'], flush=True)
    print('PAIR', out['pair_obstruction'], flush=True)
    print('RETURN', out['return_rigidity'], flush=True)
    for B in (20,28,40):
        for seed in (7,10895,10902):
            row = zero_lattice(B,seed)
            out['zero_lattices'].append(row)
            print('ZERO LATTICE', {k:v for k,v in row.items() if k not in
                                  ('sourceful_rows','t0','y0','inverse_root')}, flush=True)
    require(sum(row['mass255_count'] for row in out['zero_lattices']) == 103,
            'nine retained zero-lattice samples have 103 small returned relations')
    require(all(row['mass255_sourceful_count'] == 0 for row in out['zero_lattices']),
            'the sampled small relations all lie in the source-factor ideal')
    return out
