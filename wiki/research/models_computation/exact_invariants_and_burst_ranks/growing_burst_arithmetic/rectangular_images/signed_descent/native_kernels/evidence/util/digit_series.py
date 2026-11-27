"""Exact first tests for the digit-series repair. Finite domains only."""
import random
from fractions import Fraction as F
from math import ceil, log2
from flint import ctx, fmpz_mat, fmpq_mat
ctx.threads = 1
from .calibration import least_survivor_words, word_of, realize
from .kernel_checks import ikernel, native_pair, path, twisted, short_chain
from .checks import emit, need, records
P, Q, R = (243, 128, 115)
lam = F(Q, P)

def lg(x):
    x = abs(F(x))
    return None if not x else log2(x.numerator) - log2(x.denominator)

def evalp(c):
    return sum((F(a) * lam ** i for i, a in enumerate(c)), F(0))

def analyse(label, digits, N, M, ys=None):
    need(len(digits) >= M and N + 1 < M, 'len(digits) >= M and N + 1 < M')
    T = [[digits[m - i] for i in range(N + 1)] for m in range(N + 1, M)]
    B = ikernel(T)
    rank = fmpz_mat(T).rank()
    need(len(B) == N + 1 - rank, 'len(B) == N + 1 - rank')
    result = []
    for a in B:
        h = max(map(abs, a))
        b = [sum((a[i] * digits[m - i] for i in range(min(m, N) + 1))) for m in range(N + 1)]
        av = evalp(a)
        ratio = abs(av) / ((N + 1) * h * lam ** M)
        row = dict(H=h, ratio=ratio)
        if ys:
            X = av * F(-P * ys[0], R) - evalp(b)
            I = R * P ** N * X
            need(I.denominator == 1 and I.numerator % Q ** M == 0, 'I.denominator == 1 and I.numerator % Q ** M == 0')
            source_eval = sum((a[i] * ys[N + 1 - i] for i in range(N + 1)))
            need(I == -Q ** (N + 1) * source_eval, 'I == -Q ** (N + 1) * source_eval')
            bound = F(P ** N * h * P, R) * (P * ys[0] + R * (N + 1))
            if Q ** M > bound:
                need(I == 0, 'I == 0')
            row.update(X=X, affordable=Q ** M > bound)
        result.append(row)
    K = fmpq_mat(B)
    G = K * K.transpose()
    w = fmpq_mat([[str(lam ** i)] for i in range(N + 1)])
    d2 = F(str((w.transpose() * K.transpose() * G.inv() * K * w)[0, 0]))
    gram = fmpz_mat(T) * fmpz_mat(T).transpose()
    gd = int(gram.det())
    if gd and d2:
        scaled = d2 * P ** (2 * N) * gd
        need(scaled.denominator == 1 and scaled >= 1, 'scaled.denominator == 1 and scaled >= 1')
    u = [F(0)] * (len(digits) + 1)
    for j in reversed(range(len(digits))):
        u[j] = F(R, P) * digits[j] + lam * u[j + 1]
    free = [F(R, P) <= x < lam for x in u[:-1]]
    forced = [j for j in range(N + 1, M) if not free[j]]
    TF = [[digits[m - i] for i in range(N + 1)] for m in forced]
    forced_rank = fmpz_mat(TF).rank() if TF else 0
    need(all(((not u[j] < F(R, P) or digits[j] == 0) and (not u[j] >= lam or digits[j] == 1) for j in range(len(digits)))), 'all(((not u[j] < F(R, P) or digits[j] == 0) and (not u[j] >= lam or digits[j] == 1) for j in range(len(digits))))')
    need(forced_rank <= rank, 'forced_rank <= rank')
    need(any((row['ratio'] > 1 for row in result)), "any((row['ratio'] > 1 for row in result))")
    if ys:
        need(all((not row['affordable'] for row in result)), "all((not row['affordable'] for row in result))")
    emit(test='pade', label=label, N=N, M=M, rank=rank, kernel_dim=len(B), min_ratio_bits=min((lg(z['ratio']) for z in result if z['ratio']), default=None), max_ratio_bits=max((lg(z['ratio']) for z in result if z['ratio']), default=None), root_rows=sum((z['ratio'] == 0 for z in result)), max_H=max((z['H'] for z in result)), min_H=min((z['H'] for z in result)), projection_bits=lg(d2) / 2 if d2 else None, gram_det=str(gd), gram_hadamard_bits=rank * log2(N + 1) if rank else 0, free_fraction=sum(free) / len(free), forced_rows=len(forced), forced_rank=forced_rank, affordable_rows=sum((z.get('affordable', False) for z in result)), source_zero_rows=sum((z.get('X', 1) == 0 for z in result)), source_bits=lg(ys[0]) if ys else None)

def finite_tests():
    rng = random.Random(8177)
    for label, digits in [('random0', [rng.randrange(2) for _ in range(80)]), ('random1', [rng.randrange(2) for _ in range(80)]), ('thue_morse', [i.bit_count() % 2 for i in range(80)]), ('period01', [i % 2 for i in range(80)])]:
        for theta in (F(1, 5), F(1, 2)):
            for N in (8, 12, 20, 30, 40):
                M = ceil((1 + theta) * N)
                analyse(label, digits, N, M)
    for J in (8, 12, 14):
        mod = Q ** J
        y = min((r + mod * ((106 - r) * pow(mod, -1, 115) % 115) for r in least_survivor_words(J)))
        digits = word_of(y, J)
        ys = realize(digits, 106)
        need(ys[0] == y, 'ys[0] == y')
        x = native_pair(ys, digits)
        emit(test='native_source', J=J, y=str(y), x=str(x), word=digits)
        for theta in (F(1, 5), F(1, 2)):
            N = J * theta.denominator // (theta.denominator + theta.numerator)
            M = ceil((1 + theta) * N)
            analyse('native' + str(J), digits, N, M, ys)

def error_tests():
    N, M = (2, 6)
    a = [1, 0, 0]
    digits = [0] * M
    ys = realize(digits, 106)
    y = ys[0]
    native_original = native_pair(ys, digits)
    T = [[digits[m - i] for i in range(N + 1)] for m in range(N + 1, M)]
    need(fmpz_mat(T).rank() == 0, 'fmpz_mat(T).rank() == 0')
    emit(test='wide_kernel_counterexample', N=N, M=M, rank=0, source=str(y), native_original=str(native_original))
    upper_boundary = F(R, P) * lam / (1 - lam)
    need(upper_boundary == lam, 'upper_boundary == lam')
    emit(test='forcing_endpoint', word='0111...', epsilon0=0, u0=str(upper_boundary))
    emit(test='theta_threshold', theta0=log2(P) / 7 - 1)
    for period in ([0], [1], [0, 1], [0, 0, 1]):
        fv = evalp(period) / (1 - lam ** len(period))
        y = -F(R, P) * fv
        start = y
        for b in period:
            y = (P * y + R * b) / Q
        need(y == start and start <= 0, 'y == start and start <= 0')
        emit(test='periodic_rational_control', period=period, y=str(start), anchor=0)

def adversarial_tests():
    """Exhaustive finite words; a basis row is a witness, not an optimizer."""
    from itertools import product
    for N, M in ((4, 6), (6, 9), (8, 12)):
        worst = None
        fail = 0
        source_zero = 0
        count = 0
        for word in product((0, 1), repeat=M):
            T = [[word[m - i] for i in range(N + 1)] for m in range(N + 1, M)]
            bs = ikernel(T)
            ratios = [abs(evalp(a)) / ((N + 1) * max(map(abs, a)) * lam ** M) for a in bs]
            best = max(ratios)
            if best <= 1:
                fail += 1
            if worst is None or best < worst[0]:
                i = ratios.index(best)
                worst = (best, word, bs[i])
            count += 1
        need(count == 2 ** M and fail == 0, 'count == 2 ** M and fail == 0')
        emit(test='exhaustive_basis_witness', N=N, M=M, words=count, no_separating_basis_row=fail, worst_ratio=str(worst[0]), worst_word=list(worst[1]), witness=worst[2])

def window_tests():
    """Cross-window uniqueness needs the full rational function, not one value."""
    word = [0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1]
    N, M = (8, 12)
    ys = realize(word, 106)
    T = [[word[m - i] for i in range(N + 1)] for m in range(N + 1, M)]
    U = T + [[ys[N + 1 - i] for i in range(N + 1)]]
    a0 = [-72983997293, 275942597881, -564303295521, -219955740903, 985471596940, 833482993266, 636849473306, -692531858744, 147409563118]
    increment = [128, -243, 0, 0, -128, 243, 0, 0, 0]
    candidates = [a0, [x + y for x, y in zip(a0, increment)]]
    for a in candidates:
        need(all((sum((x * y for x, y in zip(a, row))) == 0 for row in U)), 'all((sum((x * y for x, y in zip(a, row))) == 0 for row in U))')

    def bpoly(a):
        return [sum((a[i] * word[m - i] for i in range(m + 1))) for m in range(N + 1)]

    def mult(a, b):
        c = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                c[i + j] += x * y
        return c
    count = 0
    for i, a in enumerate(candidates):
        if not evalp(a):
            continue
        b = bpoly(a)
        need(evalp(a) * F(-P * ys[0], R) == evalp(b), 'evalp(a) * F(-P * ys[0], R) == evalp(b)')
        for ap in candidates[i + 1:]:
            if not evalp(ap):
                continue
            bp = bpoly(ap)
            d = [x - y for x, y in zip(mult(a, bp), mult(ap, b))]
            need(all((v == 0 for v in d[:M])) and evalp(d) == 0, 'all((v == 0 for v in d[:M])) and evalp(d) == 0')
            if any(d):
                need(d == [0] * 12 + [277673312500736, -375853042777320, -394731641848812, 222974189591570, -35820523837674], 'd == [0] * 12 + [277673312500736, -375853042777320, -394731641848812, 222974189591570, -35820523837674]')
                emit(test='value_is_not_function_identity', N=N, M=M, word=word, y0=str(ys[0]), original=str(native_pair(ys, word)), a=a, ap=ap, determinant=d, degree=max((j for j, v in enumerate(d) if v)), min_order=min((j for j, v in enumerate(d) if v)), maximum_H=max(max(map(abs, a)), max(map(abs, ap))))
                count += 1
                return
    need(count, 'Expected one genuinely distinct pair')

def basis_counterexample():
    """A binary Toeplitz kernel needs exponentially tall nontrivial rows."""
    for t in (8, 16, 32, 64, 128):
        N = 5 * (t + 1)
        chain = [[int(i in (h, h + 2, h + 3)) for i in range(t + 3)] for h in range(t)]
        bs = ikernel(chain)
        need(len(bs) == 3, 'len(bs) == 3')
        hs = [max(map(abs, a)) for a in bs]
        need(all((43 * 5 ** t * h ** 3 > 7 ** t for h in hs)), 'all((43 * 5 ** t * h ** 3 > 7 ** t for h in hs))')
        word = [int(j in (N + 1, N - 1, N - 2)) for j in range(N + t + 1)]
        T = [[word[N + 1 + h - i] for i in range(N + 1)] for h in range(t)]
        need(all((T[h] == chain[h] + [0] * (N - t - 2) for h in range(t))), 'all((T[h] == chain[h] + [0] * (N - t - 2) for h in range(t)))')
        emit(test='exponential_toeplitz_basis', t=t, N=N, M=N + t + 1, heights=hs, lower_height_bits=(t * log2(F(7, 5)) - log2(43)) / 3, initial_triples=[a[:3] for a in bs])

def native_tests():
    sources = [('actual27', 27), ('actual703', 703), ('mersenne61', 2 ** 61 - 1), ('mersenne127', 2 ** 127 - 1)]
    for r in (4, 8, 32):
        source, boundary = short_chain(r)
        from math import gcd
        V = (boundary + 1) // 4
        group = 9 ** (r - 1) - 8 ** (r - 1)
        need(gcd(9 ** (r - 1) * V, group) == 1, 'gcd(9 ** (r - 1) * V, group) == 1')
        sources.append(('primitive_short' + str(r), source))
        emit(test='short_chain_guards', r=r, original=str(source), boundary=str(boundary), acquisition_clocks=[86, 78], group_coefficient=str(group), primitive_gcd=1, ungrouped_product=str(F(V, 8 ** (r - 1))), grouped_product=str(F(V * group, 8 ** (r - 1))))
    for label, source in sources:
        z, k, e = path(source, limit=12)
        J = min(12, len(k))
        t = J // 3
        d = twisted(z[:J + 1], k[:J], e[:J], t, J - t, reduce_l1=True)
        emit(test='full_conductor_price', label=label, J=J, source=str(source), conductors=list(zip(k[:J], e[:J])), source_bits=d['source_bits'], anchor_bits=d['anchor_bits'], first_ternary_toll=d['first_coordinate_v3_toll'], best_signed=d['best'], normal=d['normal'], l1_rows=d['l1_rows'])
    for q, c, seed in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x = seed
        p, B, den = (1, 0, 1)
        seq = []
        for _ in range(100):
            odd = x % 2
            seq.append(x)
            if odd:
                B = q * B + c * den
                p *= q
            den *= 2
            x = (q * x + c) // 2 if odd else x // 2
            if x == seed:
                break
        need(x == seed and (p - den) * seed + B == 0, 'x == seed and (p - den) * seed + B == 0')
        emit(test='affine_control', q=q, c=c, seed=seed, orbit=seq, p=p, Q=den, B=B)

def run():
    """Replay the stated finite domains, never a sourcewise asymptotic claim."""
    start = len(records)
    error_tests()
    finite_tests()
    adversarial_tests()
    window_tests()
    basis_counterexample()
    native_tests()
    batch = records[start:]
    for name, count in {'pade': 46, 'native_source': 3, 'exhaustive_basis_witness': 3, 'value_is_not_function_identity': 1, 'exponential_toeplitz_basis': 5, 'full_conductor_price': 7, 'short_chain_guards': 3, 'affine_control': 4}.items():
        need(sum((row.get('test') == name for row in batch)) == count, 'complete digit-series domain: ' + name)
