"""Exact product approximants and literal Thue--Morse block families."""
from fractions import Fraction as F
from pathlib import Path
import json
from core import H, J, affine, v2, terminal_source, replay, native_replay
P, Q = (H + J, J + H)
a, d, cP = affine(P)
aq, dq, cQ = affine(Q)
if not ((a, d) == (aq, dq) and cP != cQ):
    raise ValueError('(a, d) == (aq, dq) and cP != cQ')
q = F(d, a)
k0, delta = (F(cP, d), F(cQ - cP, d))
beta = v2(q.numerator)

def bit(n):
    return n.bit_count() % 2

def target(A):
    T = -(A + q * k0 / (1 - q)) / (q * delta)
    return 1 / (1 - q) - 2 * T

def bound(A):
    f = target(F(A))
    n = 1
    while True:
        e = 1 + 3 * beta * n + v2(f.denominator)
        height = q.denominator ** (2 * n - 1) * (abs(f.numerator) + f.denominator)
        if 2 ** e > height:
            return dict(n=n, impossible_blocks=3 * n + 1, e=e, height_bits=height.bit_length())
        n *= 2

def check():
    if not q.denominator ** 2 < 2 ** (3 * beta):
        raise ValueError('q.denominator ** 2 < 2 ** (3 * beta)')
    if not v2((q * delta).numerator) - v2((q * delta).denominator) == 18:
        raise ValueError('v2((q * delta).numerator) - v2((q * delta).denominator) == 18')
    approximants = []
    product = F(1)
    for k in range(6):
        n = 2 ** k
        x = q ** n
        p, den = (product * (1 - 2 * x), 1 - x)
        trunc = sum(((-1) ** bit(i) * q ** i for i in range(3 * n + 8)), F(0))
        error = den * trunc - p
        e = v2(error.numerator) - v2(error.denominator)
        if not e == 1 + 3 * beta * n:
            raise ValueError('e == 1 + 3 * beta * n')
        scale = q.denominator ** (2 * n - 1)
        if not (scale * p).denominator == (scale * den).denominator == 1:
            raise ValueError('(scale * p).denominator == (scale * den).denominator == 1')
        approximants.append(dict(k=k, n=n, valuation=e, cleared_degree=2 * n - 1))
        product *= 1 - x
    families = []
    for start in (0, 1, 7):
        for count in (8, 32, 128):
            code = [bit(start + i) for i in range(count)]
            word = ''.join((Q if b else P for b in code))
            A, b = terminal_source(word)
            tops = replay(A, word)
            endpoint, native = native_replay(A, word)
            if not endpoint == b == tops[-1]:
                raise ValueError('endpoint == b == tops[-1]')
            initial_word = ''.join((Q if bit(i) else P for i in range(start)))
            ap, dp, cp = affine(initial_word)
            root = F(dp * A - cp, ap)
            certificate = bound(root)
            if not certificate['impossible_blocks'] > start + count:
                raise ValueError("certificate['impossible_blocks'] > start + count")
            total = start + count
            partial = sum(((-1) ** bit(i) * q ** i for i in range(total)), F(0))
            err = target(root) - partial
            if not v2(err.numerator) - v2(err.denominator) >= beta * total - 17:
                raise ValueError('v2(err.numerator) - v2(err.denominator) >= beta * total - 17')
            families.append(dict(start=start, count=count, A=A, b=b, native_clock=native, root=str(root), bound=certificate))
    controls = []
    for name, multiplier, offset in (('ternary+', 81, 65), ('ternary-', 81, -65), ('quinary+', 625, 203)):
        ac, dc, pc = affine(P, multiplier, offset)
        ac2, dc2, qc = affine(Q, multiplier, offset)
        if not ((ac, dc) == (ac2, dc2) and pc != qc):
            raise ValueError('(ac, dc) == (ac2, dc2) and pc != qc')
        if not ac ** 2 < dc ** 3:
            raise ValueError('ac ** 2 < dc ** 3')
        controls.append(dict(name=name, a=ac, d=dc, cP=pc, cQ=qc, condition_holds=True))
    (Path(__file__).resolve().parent.parent / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(dict(P=P, Q=Q, a=a, d=d, cP=cP, cQ=cQ, approximants=approximants, families=families, controls=controls), indent=2) + '\n')
    print('product approximants', len(approximants), 'literal families', len(families), 'control pairs', len(controls))
if __name__ == '__main__':
    check()
