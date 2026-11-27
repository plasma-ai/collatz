"""Canonical cross-cut directions; their odd contents and full lifts are paid."""
from tools import Checker
CHECKER = Checker(quiet=True)

def check(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise AssertionError(message)
from gaps import c, fast_lattice, paired_word, alternating_word, lg
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys

def canonical(f, J, n, a=3):
    if not c.hankel(f, n):
        return None
    K, I, Q, S = fast_lattice(f, n, a)
    errors = [sum((int(K[i, j]) * f[2 * n - j] for j in range(n + 1))) for i in range(2)]
    p = [int(errors[1] * K[0, j] - errors[0] * K[1, j]) for j in range(n + 1)]
    g = gcd(*p)
    check(g, 'g')
    p = [v // g for v in p]
    check(p[0] != 0, 'p[0]!=0')
    pc = c.convolution(p, f, n + 1)
    check(all((v == 0 for v in c.convolution(p, f, 2 * n + 1)[n + 1:])), 'all(v==0 for v in c.convolution(p,f,2*n+1)[n+1:])')
    u, v = map(int, c.image(p, pc, n, a))
    content = c.odd(gcd(u, v))
    image = (u // content, v // content)
    norm2 = c.norm2(p, n, a) / content ** 2
    check(norm2 == c.quadratic(image, image, Q), 'norm2==c.quadratic(image,image,Q)')
    base = a ** n * 2 ** J[n - 1]
    return dict(n=n, p=p, pc=pc, u=image[0], v=image[1], norm2=norm2, r=(lg(norm2) / 2 - lg(base)) / n, passes=norm2 ** 5 <= base ** 10 * 2 ** (4 * n))

def run(name, word, ns, a=3, eta=1, Y=None):
    f, J = c.word_source(word, 2 * max(ns) + 2, eta)
    previous = None
    for n in ns:
        x = canonical(f, J, n, a)
        if not x:
            continue
        row = {k: v for k, v in x.items() if k not in ('p', 'pc')}
        row.update(name=name, a=a, eta=eta)
        if Y is not None:
            row['root'] = x['u'] * Y + x['v'] == 0
        if previous is not None:
            row['previous_normal'] = previous['n']
            row['same_direction'] = previous['u'] * x['v'] == previous['v'] * x['u']
            if n == previous['n'] + 1:
                N = 2 * n - 1
                A = c.convolution(previous['p'], x['pc'] + [0] * (N + 1), N + 1)
                B = c.convolution(x['p'], previous['pc'] + [0] * (N + 1), N + 1)
                z = [a - b for a, b in zip(A, B)]
                check(not any(z[:N]) and z[N] != 0, 'not any(z[:N]) and z[N]!=0')
                check(z[N] / (previous['p'][0] * x['p'][0]) == c.hankel(f, n) / c.hankel(f, n - 1), 'exact adjacent Hankel-ratio coefficient after monic normalization')
                check(not row['same_direction'], "not row['same_direction']")
                row['monomial_pair'] = True
                row['both_pass'] = x['passes'] and previous['passes']
        previous = x
        print(json.dumps(row, default=str), flush=True)

def actualword(seed, N, a=3, eta=1):
    w = []
    for _ in range(N):
        b = seed % 2
        w.append(b)
        seed = (a * seed + eta) // 2 if b else seed // 2
    return w

def main(which):
    if which == 'control':
        f, J = c.word_source(alternating_word(80)[0], 90)
        pairs = []
        for n in (41, 42):
            check(bool(c.hankel(f, n)), 'counterexample cut is normal')
            K, _, _, _ = fast_lattice(f, n, 3)
            p = [int(K[1, n] * K[0, j] - K[0, n] * K[1, j]) for j in range(n + 1)]
            g = gcd(*p)
            p = [z // g for z in p]
            if next(z for z in p if z) > 0:
                p = [-z for z in p]
            pc = c.convolution(p, f, n + 1)
            check(all(z == 0 for z in c.convolution(p, f, 2 * n)[n + 1:]), 'naive control contact')
            pairs.append((p, pc))
        expected = [-1] + [0] * 21 + [128] + [0] * 19
        check(pairs[0][0] == expected, 'first naive direction is -1+128q^22')
        check(pairs[1][0] == [0] + pairs[0][0] and pairs[1][1] == [0] + pairs[0][1], 'second naive pair is the common q multiple')
        print(json.dumps(dict(test='naive_crosscut_control', orders=[41,42], sparse_P={0:-1,22:128}, same_direction=True)), flush=True)
        return
    if which in ('paired', 'alternating'):
        word = (paired_word if which == 'paired' else alternating_word)(80)[0]
        run(which, word, list(range(6, 101)))
    elif which == 'critical':
        from inputs import critical_entropic
        w, _ = critical_entropic(6000, 3)
        run('critical', w, [27, 28, 29, 58, 86, 87, 88, 89, 118, 119, 120, 150, 180, 181, 182, 183])
    elif which == 'actual':
        for seed, a, eta in ((27, 3, 1), (6171, 3, 1), (7, 5, 1), (17, 3, -1)):
            run(str(seed), actualword(seed, 2000, a, eta), list(range(6, 42)), a, eta, (a - 2) * seed + eta)
if __name__ == '__main__':
    main(sys.argv[1])
