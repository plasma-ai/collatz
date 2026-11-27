"""Finite exact mixed-point queries and literal counterexample replays.

The negative census is only the no-adjacent-u language through length20.
A cap, unknown integer orbit, or unresolved negative branch fails the run.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import importlib.util
import json


def need(test, reason):
    if not test:
        raise RuntimeError(reason)


def S(n):
    return (3*n+1)//2 if n%2 else (3*n//4 if n%4 == 0 else (n-2)//4)


def forward(word, x, literal=False):
    for c in word:
        if literal:
            need(x.denominator == 1 and x >= 0, 'integer forward state')
            need(x.numerator%2 == 1 if c == 'o' else
                 x.numerator%4 == (0 if c == 'u' else 2), 'binary guard')
        x = (3*x+1)/2 if c == 'o' else (3*x/4 if c == 'u' else (x-2)/4)
    return x


def inverse(word, x, literal=False):
    for c in word:
        if literal:
            need(x.denominator == 1 and x >= 0, 'integer inverse state')
        residue = x.numerator*pow(x.denominator, -1, 3)%3
        if c == 'U':
            need(residue == 0, 'U ternary guard')
        elif c == 'V':
            need(residue == 2, 'V ternary guard')
        x = 4*x+2 if c == 'P' else (4*x/3 if c == 'U' else (2*x-1)/3)
    return x


def orbit_union(bound):
    result = set()
    for m in range(bound+1):
        x = m
        for _ in range(10000):
            result.add(x)
            if x == 0:
                break
            x = S(x)
        else:
            raise RuntimeError('unproved smaller orbit; no terminal assignment')
    return result


def query(word):
    z, slope, delta = F(1), F(1), F(0)
    for c in word:
        need(c in 'ou', 'query syntax')
        z = forward(c, z)
        slope *= F(3, 2) if c == 'o' else F(3, 4)
        if c == 'u':
            delta += 1/(4*slope)
    threshold = 1+delta
    reserve = orbit_union(threshold.numerator//threshold.denominator)
    stack = [(z, slope, '')]
    nodes = 0
    forbidden = {'o': 'V', 'u': 'U'}[word[-1]] if word else None
    while stack:
        value, A, path = stack.pop()
        nodes += 1
        need(nodes <= 10000, 'unresolved query cap')
        if value < threshold and (A < 1 or (A == 1 and value < 1)):
            return dict(path=path, A=str(A), value=str(value))
        d = value.denominator.bit_length()-1
        need(value.denominator == 2**d, 'dyadic inverse state')
        if d == 0 and value < 0:
            raise RuntimeError('negative integer branch unresolved')
        # The finite positive reserve controls the tail only after a
        # nonnegative integer is reached. If the all-V lower envelope
        # stays nonnegative through d moves, every possible first integer
        # is nonnegative; otherwise explore until its sign is resolved.
        lower = F(2, 3)**d*(value+1)-1
        if lower >= 0 and A*F(2, 3)**(d+len(reserve)) > 1:
            continue
        if d == 0 and value.numerator not in reserve:
            continue
        if d and lower > max(reserve):
            continue
        residue = value.numerator*pow(value.denominator, -1, 3)%3
        letters = ['P']+(['U'] if residue == 0 else ['V'] if residue == 2 else [])
        for c in letters:
            if not path and c == forbidden:
                continue
            if value == 0 and c == 'U':
                continue
            factor = F(4) if c == 'P' else F(4, 3) if c == 'U' else F(2, 3)
            stack.append((inverse(c, value), A*factor, path+c))
    return None


def census():
    need(query('') is None, 'initial inverse query')
    level = ['o']
    checked = 0
    for length in range(1, 21):
        for word in level:
            need(query(word) is None, ('no-adjacent-u prefix', word))
            checked += 1
        level = [w+c for w in level for c in 'ou' if c != 'u' or w[-1] != 'u']
    need(checked == 28655, 'complete language size')
    return checked


def counterexamples():
    decoder_path = (Path(__file__).resolve().parents[3]/
                    'shadow_grammar/exact_cofactors/head_compiler/evidence/util/zero_decoder.py')
    spec = importlib.util.spec_from_file_location('head_decoder', decoder_path)
    decoder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(decoder)
    rows = [
        ('oouuouuoououououuuuoooouuuuu', 'PVPUVVPVVPVUUVVVVVVVVVVV',
         F(6561,8192), F(11517,8192), 9422747398691, 44, False, False),
        ('ouooouououououuuuououou', 'PVVPUPVUUVVVVVVVVVVVV',
         F(243,256), F(233,256), 9824548685, 35, True, False),
        ('ooo'+'ou'*5+'uuu'+'ou'*3, 'PVVPUPVUU'+'V'*13,
         F(27,32), F(11,32), 4505099983, 33, True, True),
    ]
    checked = 0
    for row_index,(f,G,A,B,residue,b,cone,dyck) in enumerate(rows):
        slope = F(1)
        shadow = F(-3)
        bank = 0
        for c in f:
            slope *= F(3,2) if c == 'o' else F(3,4)
            shadow = forward(c, shadow)
            bank += 1 if c == 'o' else -1
            need(slope >= 1, 'every prefix noncontracting')
            if cone:
                need(shadow <= -3, 'negative companion cone')
            if dyck:
                need(bank >= 0, 'Dyck prefix')
        need(sum(1 if c == 'o' else 2 for c in f) == b, 'full binary modulus')
        if row_index < 2:
            v = -(shadow+1)
            d = v.denominator.bit_length()-1
            for bh in range(d,d+3):
                for ah in range(bh+1):
                    if slope*F(2**bh,3**ah) >= 1:
                        continue
                    D = 2*3**ah-v.numerator*2**(bh-d)
                    need(decoder.decode(D,bh,ah) is None,
                         'no reduced paying head returning companion to minus three')
        if row_index == 0:
            need(int(A*residue+B)%2**31 != residue%2**31,
                 'self-repetition binary guard mismatch')
            offset = B+3-3*A
            need(offset == F(8205,4096) and offset.numerator%9 == 6,
                 'centered offset has exactly one ternary factor')
            need(A*F(9,8) < 1 < A*F(9,8)**2,
                 'fixed head fails after two preceding packets')
        for j in range(31):
            n = residue+2**b*j
            m = inverse(G, forward(f, F(n), True), True)
            need(m == A*n+B and m.denominator == 1 and 0 <= m < n,
                 'literal affine counterexample')
            checked += 1
    return checked


def guards():
    words = ['']+[''.join(w) for k in range(1,4) for w in product('oup', repeat=k)]
    checked = 0
    for f in words:
        af = sum(c != 'p' for c in f)
        slope = forward(f,F(1))-forward(f,F(0))
        for W in words:
            aw = sum(c != 'p' for c in W)
            modulus = 3**aw
            off = forward(f,F(0))-forward(W,F(0))
            coefficient = slope.numerator*pow(slope.denominator,-1,modulus)%modulus
            constant = off.numerator*pow(off.denominator,-1,modulus)%modulus
            count = sum((coefficient*z+constant)%modulus == 0 for z in range(modulus))
            need(count in (0, 3**af if aw > af else modulus), 'relative guard measure')
            checked += 1
    for t in range(81):
        G = 'V'*t+'UV'
        allowed = []
        for z in range(9):
            try:
                endpoint = inverse(G, forward('o'*t,F(z)))
            except RuntimeError:
                continue
            need(endpoint == F(8*z-3,9), 'constant endpoint formula')
            allowed.append(z)
        need(allowed == [6], 'fixed mass one ninth')
        modulus = 2**t
        n = (-1)%modulus
        n += modulus*((6-n)*pow(modulus,-1,9)%9)
        if n == 0:
            n += 9*modulus
        m = inverse(G,forward('o'*t,F(n),True),True)
        need(0 <= m < n, 'literal retracing family')
    return checked


if __name__ == '__main__':
    print(json.dumps(dict(no_adjacent_u_prefixes=census(),
                          literal_counterexamples=counterexamples(),
                          relative_guard_pairs=guards())))
