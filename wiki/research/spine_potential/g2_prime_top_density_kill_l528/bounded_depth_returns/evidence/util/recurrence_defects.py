"""Sparse Hankel defects and the exact fixed-seed repetition identity."""
from .return_minors import Tape, words, det
from .arithmetic import seed, step, carry
from .checks import require

def sparse_word(n):
    w, stages = ([], [])
    a = 0
    while len(w) < n:
        K = (a + 4) ** 2
        stages.append((a, K))
        rem = n - len(w)
        w.extend(([1, 1, 0] * min(K, (rem + 2) // 3))[:rem])
        if len(w) < n:
            w.extend([1, 1, 1, 0][:n - len(w)])
        a += 3 * K + 4
    return (w, stages)

def zero_gaps():
    w, stages = sparse_word(420)
    tape = Tape(w + [0] * 30)
    cases = []
    for s in list(range(2, 65)) + [72, 80, 96, 112, 128, 160]:
        f = tape.minor(list(range(s)), list(range(s)))
        forced = any((s > a + 4 and 2 * s - 2 <= a + 3 * K for a, K in stages))
        if forced:
            require(f['zero'], "f['zero']")
        cases.append({'s': s, 'zero': f['zero'], 'forced': forced})
    N = 350
    D, W = tape.integral_h(N)
    for a, K in stages:
        stop = min(N - 3, a + 3 * K - 3)
        for t in range(a, stop):
            require(9 * (W[t + 4] - W[t + 3]) == 8 * (W[t + 1] - W[t]), '9 * (W[t + 4] - W[t + 3]) == 8 * (W[t + 1] - W[t])')
    return dict(stages=stages, cases=cases)

def condensation():
    out = []
    for name in ('fixed_p5', 'quadratic', 'excursions', 'integer_27'):
        tape = Tape(words(400)[name])
        N = 30
        D, W = tape.integral_h(N)
        n = tape.actual if tape.actual is not None else tape.residue(40)

        def H(s, k):
            if not s:
                return 1
            return det([[D * (n + 1) + W[k + i + j] for j in range(s)] for i in range(s)])
        for s in range(2, 10):
            for k in range(4):
                require(H(s, k) * H(s - 2, k + 2) == H(s - 1, k) * H(s - 1, k + 2) - H(s - 1, k + 1) ** 2, 'H(s, k) * H(s - 2, k + 2) == H(s - 1, k) * H(s - 1, k + 2) - H(s - 1, k + 1) ** 2')
        out.append(dict(source=name, checks=32))
    return out

def repeated_word():
    out = []
    for w in ([1, 1, 0], [1, 1, 1, 0], [1, 0], [0], [1], [1, 0, 0, 0]):
        p = len(w)
        o = sum(w)
        C = carry(w)
        Delta = (1 << p) - 3 ** o
        for k in (1, 2, 4, 8):
            ww = list(w) * k
            n = seed(ww) + (1 << len(ww))
            x = n
            for bit in ww:
                require(x % 2 == bit, 'x % 2 == bit')
                x = step(x)
            value = Delta * n - C
            require(value, 'value')
            require(value % (1 << k * p) == 0, 'value % (1 << k * p) == 0')
            require(1 << k * p <= abs(value) <= 3 ** p * (n + 1), '1 << k * p <= abs(value) <= 3 ** p * (n + 1)')
            require((1 << k * p) * (Delta * x - C) == 3 ** (k * o) * value, '(1 << k * p) * (Delta * x - C) == 3 ** (k * o) * value')
            out.append(dict(word=w, k=k, n=n, period=p, valued_bits=abs(value).bit_length()))
    return out
