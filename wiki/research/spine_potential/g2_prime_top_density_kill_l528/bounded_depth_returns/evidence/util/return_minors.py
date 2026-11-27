"""Full-content arbitrary minors and exact integer-span witnesses."""
from math import gcd
import random
from flint import fmpz_mat, ctx
from .arithmetic import step, block_word, valuation, egcd
from .bilateral import quadratic_word
from .hankel import assignment, determinant, form
from .checks import require
ctx.threads = 1

def det(a):
    return int(fmpz_mat(a).det()) if a else 1

def excursion_word(n):
    """Prefix of product_k (110)^k 1^k 0, a single fixed infinite word."""
    w = []
    anchors = []
    k = 1
    while len(w) < n:
        anchors.append((len(w), k))
        w.extend([1, 1, 0] * k + [1] * k + [0])
        k += 1
    return (w, anchors)

def words(n=700):
    rng = random.Random(5281010)
    ds = [rng.choice((2, 3)) for _ in range(80)]
    ds += [2 + k.bit_count() % 2 for k in range(n)]
    exc, _ = excursion_word(n + 40)
    out = {'fixed_p5': block_word(ds), 'quadratic': quadratic_word(n + 40), 'deep_periodic': block_word([2] * 6 + [14] + [3, 2] * n), 'excursions': exc, 'excursions_all': exc}
    for z in (1, 27, 101):
        x, w = (z, [])
        for _ in range(n + 40):
            w.append(x % 2)
            x = step(x)
        out['integer_' + str(z)] = w
    return out

class Tape:

    def __init__(self, w, a=3, b=1, actual=None):
        self.w, self.a, self.b, self.actual = (w, a, b, actual)
        self.O = [0]
        self.C = [0]
        self.depth = [0] * len(w)
        for i, bit in enumerate(w):
            self.O.append(self.O[-1] + bit)
            self.C.append(a * self.C[-1] + (1 << i) if bit else self.C[-1])
        d = 0
        for i in range(len(w) - 1, -1, -1):
            d = d + 1 if w[i] else 0
            self.depth[i] = d
        self._prefix = {}
        self._residue = {}

    def residue(self, q):
        if q not in self._residue:
            self._residue[q] = -self.b * self.C[q] * pow(self.a ** self.O[q], -1, 1 << q) % (1 << q)
        return self._residue[q]

    def integral_h(self, T):
        if T not in self._prefix:
            D = self.a ** self.O[T]
            W = [0]
            for j in range(T):
                W.append(W[-1] + self.b * (1 << j) * (1 - self.w[j]) * self.a ** (self.O[T] - self.O[j]))
            self._prefix[T] = (D, W)
        return self._prefix[T]

    def minor(self, R, C, q=None, raw_check=False):
        require(len(R) == len(C) and sorted(set(R)) == list(R) and (sorted(set(C)) == list(C)), 'len(R) == len(C) and sorted(set(R)) == list(R) and (sorted(set(C)) == list(C))')
        s, T = (len(R), R[-1] + C[-1])
        require(T + self.depth[T] < len(self.w) - 1, 'T + self.depth[T] < len(self.w) - 1')
        D, W = self.integral_h(T)
        mat = [[0] * s for _ in range(s)]
        mat[0][0] = W[R[0] + C[0]]
        for j in range(1, s):
            v = W[R[0] + C[j]] - W[R[0] + C[j - 1]]
            require(v % (1 << C[j - 1]) == 0, 'v % (1 << C[j - 1]) == 0')
            mat[0][j] = v >> C[j - 1]
        for i in range(1, s):
            v = W[R[i] + C[0]] - W[R[i - 1] + C[0]]
            require(v % (1 << R[i - 1]) == 0, 'v % (1 << R[i - 1]) == 0')
            mat[i][0] = v >> R[i - 1]
            for j in range(1, s):
                v = W[R[i] + C[j]] - W[R[i - 1] + C[j]] - W[R[i] + C[j - 1]] + W[R[i - 1] + C[j - 1]]
                e = R[i - 1] + C[j - 1]
                require(v % (1 << e) == 0, 'v % (1 << e) == 0')
                mat[i][j] = v >> e
        alpha = D * det([row[1:] for row in mat[1:]])
        beta = det(mat)
        F = sum(R[:-1]) + sum(C[:-1])
        if raw_check:
            raw0 = determinant([[W[r + c] for c in C] for r in R])
            raw1 = determinant([[D + W[r + c] for c in C] for r in R])
            require(raw0 == beta * (1 << F), 'raw0 == beta * (1 << F)')
            require(raw1 == (alpha + beta) * (1 << F), 'raw1 == (alpha + beta) * (1 << F)')
        aa, bb = ((self.a - 2) * alpha, self.b * alpha + beta)
        g = gcd(aa, bb)
        result = dict(R=list(R), C=list(C), T=T, zero=not g)
        if not g:
            return result
        A, B = (aa // g, bb // g)
        if A < 0 or (A == 0 and B < 0):
            A, B = (-A, -B)
        mu, match, du, dv = assignment([[self.depth[r + c] for c in C] for r in R])
        M = T + mu - valuation(g)
        h = abs(A) + abs(B)
        q = max(T + max(self.depth[:T + 1]) + 30, q or 0)
        require(q < len(self.w), 'q < len(self.w)')
        Rq = self.residue(q)
        value = A * Rq + B
        if A == 0:
            ell = valuation(B)
            exact = True
        elif value:
            ell = valuation(value)
            exact = ell < q + valuation(A)
        else:
            ell = q + valuation(A)
            exact = False
        if self.a == 3 and self.b == 1:
            require(ell >= min(M, q + (valuation(A) if A else 0)), 'ell >= min(M, q + (valuation(A) if A else 0))')
        precision = max(M, ell)
        result.update(A=A, B=B, h=h, h_bits=h.bit_length(), M=M, mu=mu, g_v2=valuation(g), ell=ell, exact=exact, Q=q, surplus=precision - h.bit_length(), displayed_surplus=M - h.bit_length(), root=-B // A if A and B % A == 0 and (-B // A > 0) else None)
        if self.actual is not None:
            V = A * self.actual + B
            result['actual_zero'] = not V
            if V:
                require(1 << max(0, precision) <= max(self.actual, 1) * h, '1 << max(0, precision) <= max(self.actual, 1) * h')
                require(valuation(V) >= precision, 'valuation(V) >= precision')
        return result

def pd_indices(tape, upto, V=3, source=None):
    """Exact on globally bounded sources with sufficient lookahead.
    Excursion stage anchors instead have the separate infinite proof.
    """
    if source == 'excursions':
        return [t for t, k in excursion_word(upto + 100)[1] if t <= upto]
    if source == 'excursions_all':
        end = 2 * upto + 100
        require(end < len(tape.w) - 1, 'end < len(tape.w) - 1')
        best = None
        out = []
        for t in range(end, -1, -1):
            score = 3 * tape.depth[t] - 2 * t
            best = score if best is None else max(best, score)
            if t <= upto and tape.depth[t] <= V and (score == best):
                out.append(t)
        return sorted(out)
    if source == 'deep_periodic':
        B = 14
    else:
        B = max(tape.depth[:upto + 40])
    out = []
    for t in range(upto + 1):
        if tape.depth[t] <= V and all((3 * tape.depth[t + u] - 2 * u <= 3 * tape.depth[t] for u in range(1, 3 * B // 2 + 2))):
            out.append(t)
    return out

def validate():
    rng = random.Random(10171018)
    cases = 0
    for _ in range(35):
        word = [rng.randrange(2) for i in range(140)] + [0]
        t = Tape(word)
        for s in (2, 3, 4, 5):
            R = sorted(rng.sample(range(12), s))
            C = sorted(rng.sample(range(12), s))
            t.minor(R, C, raw_check=True)
            cases += 1
    for name, w in words().items():
        if name.startswith('integer'):
            actual = int(name.split('_')[1])
        else:
            actual = None
        t = Tape(w, actual=actual)
        for s in (2, 3, 4, 5, 6, 8, 12, 16):
            a = t.minor(list(range(s)), list(range(s)), raw_check=s <= 5)
            b = form(w, s, actual)
            require(a['zero'] == bool(b.get('identically_zero', False)), "a['zero'] == bool(b.get('identically_zero', False))")
            if not a['zero']:
                pair = b['pair']
                require([a['A'], a['B']] == pair or [a['A'], a['B']] == [-v for v in pair], "[a['A'], a['B']] == pair or [a['A'], a['B']] == [-v for v in pair]")
                require(a['M'] == b['precision'], "a['M'] == b['precision']")
            cases += 1
    controls = []
    for a, b, n, period in ((3, -1, 5, 3), (5, 1, 1, 5)):
        x, w, zs = (n, [], [])
        for _ in range(180):
            w.append(x % 2)
            zs.append((a - 2) * x + b)
            x = step(x, a, b)
        t = Tape(w, a, b, n)
        t.depth = [valuation(z) for z in zs]
        for s in (2, 3, 4, 5, 6, 8, 10):
            for extra in (0, 1, 3):
                R = list(range(s - 1)) + [s - 1 + extra]
                C = list(range(s - 1)) + [s + extra]
                r = t.minor(R, C, raw_check=s <= 4)
                if s > period:
                    require(r['zero'] or r.get('actual_zero'), "r['zero'] or r.get('actual_zero')")
                controls.append({'a': a, 'b': b, 'n': n, 's': s, 'extra': extra, 'zero': r['zero'], 'actual_zero': r.get('actual_zero')})
    return cases, controls

def joint_witness(forms, M):
    """Complete integral image at common precision, with retained lifts."""
    fs = [r for r in forms if not r['zero']]
    if not fs:
        return None
    vectors = []
    for r in fs:
        m = max(r['M'], r['ell'])
        factor = 1 << max(0, M - m)
        vectors.append((factor * r['A'], factor * r['B']))
    size = len(vectors)
    a, b, cu = (0, 0, [0] * size)
    for i, (x, y) in enumerate(vectors):
        g, ss, tt = egcd(a, x)
        cu = [ss * k for k in cu]
        cu[i] += tt
        a, b = (g, ss * b + tt * y)
    if not a:
        return {'rank': 1, 'vertical': True}
    c, cv = (0, [0] * size)
    for i, (x, y) in enumerate(vectors):
        k = x // a
        residual = y - k * b
        g, ss, tt = egcd(c, residual)
        cv = [ss * z - tt * k * u for z, u in zip(cv, cu)]
        cv[i] += tt
        c = g
    require((a, b) == tuple((sum((k * v[j] for k, v in zip(cu, vectors))) for j in range(2))), '(a, b) == tuple((sum((k * v[j] for k, v in zip(cu, vectors))) for j in range(2)))')
    require((0, c) == tuple((sum((k * v[j] for k, v in zip(cv, vectors))) for j in range(2))), '(0, c) == tuple((sum((k * v[j] for k, v in zip(cv, vectors))) for j in range(2)))')
    if not c:
        return {'rank': 1, 'pair': [a, b]}
    require(a * c % (1 << M) == 0, 'a * c % (1 << M) == 0')
    index = a * c // (1 << M)
    u, v, tu, tv = ((a, b), (0, c), cu, cv)
    norm = lambda w: w[0] * w[0] + w[1] * w[1]
    while True:
        if norm(v) < norm(u):
            u, v, tu, tv = (v, u, tv, tu)
        nn = norm(u)
        q = (2 * (u[0] * v[0] + u[1] * v[1]) + nn) // (2 * nn)
        if not q:
            break
        v = tuple((y - q * x for x, y in zip(u, v)))
        tv = [y - q * x for x, y in zip(tu, tv)]
    best = None
    for i in range(-4, 5):
        for j in range(-4, 5):
            A, B = (i * u[0] + j * v[0], i * u[1] + j * v[1])
            g = gcd(A, B)
            if not g:
                continue
            aa, bb = (A // g, B // g)
            if aa and bb % aa == 0 and (-bb // aa > 0):
                continue
            score = M - valuation(g) - (abs(aa) + abs(bb)).bit_length()
            if best is None or score > best['surplus']:
                weights = [i * x + j * y for x, y in zip(tu, tv)]
                require((A, B) == tuple((sum((k * w[h] for k, w in zip(weights, vectors))) for h in range(2))), '(A, B) == tuple((sum((k * w[h] for k, w in zip(weights, vectors))) for h in range(2)))')
                witness = []
                for ix, k in enumerate(weights):
                    if k:
                        f = fs[ix]
                        witness.append({'weight': k, 'factor': 1 << max(0, M - max(f['M'], f['ell'])), 'R': f['R'], 'C': f['C'], 'A': f['A'], 'B': f['B'], 'precision': max(f['M'], f['ell'])})
                best = {'surplus': score, 'A': aa, 'B': bb, 'precision': M - valuation(g), 'content': g, 'max_lift_bits': max((abs(k).bit_length() for k in weights)), 'terms': witness}
    return {'rank': 2, 'index': index, 'precision': M, 'count': len(fs), 'best': best}
