"""Border identities with common denominators and full signed content."""
from math import gcd
from .return_minors import Tape, words, pd_indices, joint_witness, det
from .recurrence_defects import sparse_word
from .arithmetic import valuation, step
from .checks import require

def mul(f, g):
    a, b = f
    c, d = g
    return (a * c, a * d + b * c, b * d)

def sub(f, g):
    return tuple((a - b for a, b in zip(f, g)))

def resultant(f, g):
    return f[0] * g[1] - g[0] * f[1]

def critical(n):
    w = []
    O = 0
    p = 1
    for t in range(1, n + 1):
        old = O
        while p < 1 << t:
            O += 1
            p *= 3
        w.append(O - old)
    return w

def sources():
    out = {k: Tape(w, actual=int(k.split('_')[1]) if k.startswith('integer_') else None) for k, w in words(1800).items()}
    out['sparse'] = Tape(sparse_word(1800)[0])
    out['critical'] = Tape(critical(1800))
    for name, a, b, n in [('minus_cycle', 3, -1, 5), ('five_cycle', 5, 1, 1)]:
        x = n
        w = []
        zs = []
        for _ in range(1800):
            w.append(x % 2)
            zs.append((a - 2) * x + b)
            x = step(x, a, b)
        tape = Tape(w, a, b, n)
        tape.depth = [valuation(z) for z in zs]
        out[name] = tape
    return out

class Border:

    def __init__(self, tape):
        self.tape = tape
        self.cache = {}

    def minor(self, R, C):
        key = (tuple(R), tuple(C))
        if key not in self.cache:
            f = self.tape.minor(list(R), list(C))
            self.cache[key] = f
        return self.cache[key]

    def raw(self, R, C, end):
        f = self.minor(R, C)
        if f['zero']:
            return ((0, 0), 0)
        if 'native_factor' not in f:
            D, W = self.tape.integral_h(f['T'])
            z0 = det([[W[r + c] for c in C] for r in R])
            z1 = det([[D + W[r + c] for c in C] for r in R])
            alpha = z1 - z0
            beta = z0
            pair = ((self.tape.a - 2) * alpha, self.tape.b * alpha + beta)
            factor = pair[0] // f['A'] if f['A'] else pair[1] // f['B']
            require(pair == (factor * f['A'], factor * f['B']), "pair == (factor * f['A'], factor * f['B'])")
            f['native_factor'] = factor
            F = sum(R[:-1]) + sum(C[:-1])
            require(factor % (1 << F) == 0, 'factor % (1 << F) == 0')
            f['normalized_content_v2'] = valuation(factor) - F
        factor = f['native_factor'] * self.tape.a ** ((self.tape.O[end] - self.tape.O[f['T']]) * len(R))
        return ((factor * f['A'], factor * f['B']), factor)

def profile(fs, base):
    good = [f for f in fs if not f['zero']]
    if not good:
        return None
    ps = sorted(set((max(f['M'], f['ell']) for f in good)))
    targets = sorted(set([max(1, base)] + [max(1, M) for M in ps]))
    trials = []
    for M in targets:
        active = [f for f in good if max(f['M'], f['ell']) >= M]
        if not active:
            continue
        j = joint_witness(active, M)
        if j and j.get('best'):
            j['kind'] = 'joint'
            trials.append(j)
    for f in good:
        if f['root'] is not None:
            continue
        M = max(f['M'], f['ell'])
        if M < 0:
            continue
        trials.append(dict(kind='input', rank=1, index=None, precision=M, count=1, best=dict(A=f['A'], B=f['B'], surplus=M - f['h_bits'], precision=M, content=1, max_lift_bits=1, terms=[dict(weight=1, factor=1, R=f['R'], C=f['C'], A=f['A'], B=f['B'], precision=M)])))
    return max(trials, key=lambda q: q['best']['surplus']) if trials else None

def one_case(engine, m, r1, r2, c1, c2):
    R = list(range(m))
    C = list(range(m))
    specs = [(R, C), (R + [r1], C + [c1]), (R + [r1], C + [c2]), (R + [r2], C + [c1]), (R + [r2], C + [c2]), (R + [r1, r2], C + [c1, c2])]
    fs = [engine.minor(r, c) for r, c in specs]
    end = r2 + c2
    raw = [engine.raw(r, c, end) for r, c in specs]
    (f0, g0), (f11, g11), (f12, g12), (f21, g21), (f22, g22), (f2, g2) = raw
    require(mul(f0, f2) == sub(mul(f11, f22), mul(f12, f21)), 'mul(f0, f2) == sub(mul(f11, f22), mul(f12, f21))')
    rr = [resultant(f0, f) for f in (f11, f12, f21, f22)]
    require(rr[0] * rr[3] == rr[1] * rr[2], 'rr[0] * rr[3] == rr[1] * rr[2]')
    Fs = [sum(r[:-1]) + sum(c[:-1]) for r, c in specs]
    norm = [tuple((v // (1 << F) for v in f)) for (f, _), F in zip(raw, Fs)]
    delta = r1 + c1 - 2 * (m - 1)
    require(delta >= 2, 'delta >= 2')
    require(tuple(((1 << delta) * v for v in mul(norm[0], norm[5]))) == sub(mul(norm[1], norm[4]), mul(norm[2], norm[3])), 'tuple(((1 << delta) * v for v in mul(norm[0], norm[5]))) == sub(mul(norm[1], norm[4]), mul(norm[2], norm[3]))')
    singles = profile(fs[1:5], 2 * m)
    closure = profile(fs, 2 * m)
    if singles and (not closure or singles['best']['surplus'] > closure['best']['surplus']):
        closure = {**singles, 'inherited_single_border': True}
    coeff_index = 0
    prim = [(f['A'], f['B']) for f in fs if not f['zero']]
    for i in range(len(prim)):
        for j in range(i):
            coeff_index = gcd(coeff_index, resultant(prim[i], prim[j]))
    small = []
    for f, (_, g), F in zip(fs, raw, Fs):
        if f['zero']:
            small.append({'zero': True, 'R': f['R'], 'C': f['C']})
            continue
        d = {k: f[k] for k in ('R', 'C', 'A', 'B', 'T', 'M', 'ell', 'surplus', 'root')}
        d.update(content_bits=abs(g).bit_length(), content_v2=valuation(g) - F, content_va=valuation(g, engine.tape.a), row_column_power=F, content_sign=1 if g > 0 else -1, content_unit=abs(g) // (2 ** valuation(g) * engine.tape.a ** valuation(g, engine.tape.a)))
        small.append(d)
    if engine.tape.actual is not None:
        for j in (singles, closure):
            if j and j.get('best'):
                h = j['best']
                value = h['A'] * engine.tape.actual + h['B']
                require(value and valuation(value) >= h['precision'], "value and valuation(value) >= h['precision']")
                require(1 << max(0, h['precision']) <= max(engine.tape.actual, 1) * (abs(h['A']) + abs(h['B'])), "1 << max(0, h['precision']) <= max(engine.tape.actual, 1) * (abs(h['A']) + abs(h['B']))")
    return dict(m=m, borders=[r1, r2, c1, c2], forms=small, delta=delta, base_constant=not f0[0], coefficient_index=coeff_index, raw_resultants_zero=not any(rr), content_separable=g11 * g22 == g12 * g21, singles=singles, closure=closure)
