"""Finite odd-residue coverage and the complete smaller-source entry counterexample."""
import json
from fractions import Fraction as F
from pathlib import Path
from .exact import residue, bits
from .exact import T
HERE = Path(__file__).resolve().parents[1] / 'assets'

def find(n, D, e, R):
    x = n
    for _ in range(D + 1):
        x = T(x)
    q = 17 * x - (75 if e == 2 else 55)
    if not q % 32 == 0:
        raise RuntimeError('q % 32 == 0')
    y = q // 32
    maxodd = D + R
    maxzero = 0
    while 17 * 2 ** (maxzero + 1) * 2 ** R < 64 * 3 ** R:
        maxzero += 1
    todo = [(y, 0, 0, ())]
    seen = set()
    examined = 0
    while todo:
        z, B, G, rev = todo.pop()
        key = (z, B, G)
        if key in seen:
            continue
        seen.add(key)
        examined += 1
        L = B + G
        slope = F(17 * 3 ** D * 2 ** L, 2 ** (D + 6) * 3 ** B)
        if slope < 1:
            if not 0 < z < n:
                raise RuntimeError('0 < z < n')
            word = tuple(reversed(rev))
            check = z
            for b in word:
                if not check & 1 == b:
                    raise RuntimeError('check & 1 == b')
                check = T(check)
            if not check == y:
                raise RuntimeError('check == y')
            return dict(m=z, word=bits(word), odd=B, even=G, slope=str(slope), examined=examined, tail_source=y)
        if G < maxzero and z % 3 != 0:
            todo.append((2 * z, B, G + 1, rev + (0,)))
        if B < maxodd and z % 3 == 2:
            todo.append(((2 * z - 1) // 3, B + 1, G, rev + (1,)))
    return dict(examined=examined)

def run(D, e, R):
    incoming = tuple([1] * D + [0] + [1] * e + [0] + [1, 1, 0])
    r = residue(incoming)
    mod = 1 << len(incoming)
    period = 3 ** R
    covered = []
    uncovered = []
    examples = []
    exams = 0
    for t in range(period):
        n = r + mod * (t + 256 * period)
        out = find(n, D, e, R)
        exams += out['examined']
        if 'm' in out:
            covered.append(t)
            if len(examples) < 3:
                examples.append(dict(t=t, n=n, **out))
        else:
            uncovered.append(t)
    return dict(D=D, e=e, R=R, source_residue=r, source_modulus=mod, parameter_modulus=period, covered=covered, uncovered=uncovered, examples=examples, states_examined=exams)

def counterexample():
    n = 3487
    y = (4131 * n - 1213) // 2048
    if not 2048 * y == 4131 * n - 1213:
        raise RuntimeError('2048 * y == 4131 * n - 1213')
    x = n
    depths = []
    for expected in (5, 2, 2):
        d = 0
        while x & 1:
            d += 1
            x = T(x)
        if not d == expected:
            raise RuntimeError('d == expected')
        x = T(x)
        depths.append(d)
    safe = {1}
    new_states = 0
    max_trace = 0
    for m in range(1, n):
        z = m
        trace = []
        while z not in safe:
            if not len(trace) < 10000:
                raise RuntimeError('len(trace) < 10000')
            if not z != y:
                raise RuntimeError('z != y')
            trace.append(z)
            z = T(z)
        safe.update(trace)
        new_states += len(trace)
        max_trace = max(max_trace, len(trace))
    out = dict(n=n, tail_target=y, input_depths=depths, smaller_ancestor_hits=[], starts_checked=n - 1, new_states=new_states, max_trace=max_trace)
    return out
