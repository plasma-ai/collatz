"""Exact first tests for the selection/price and two-place handoff.

Run from the repository root under the research memory wrapper. All
ordinary rows use their stated original integer source. Formal tapes and
varying finite realizers are separately labelled and prove no DIV claim.
"""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json
import random
import sys
ROOT = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
BASE = ROOT / Path('wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images')
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'return_stacks/evidence/util'))
from first_return import pairs, block, form, short_row, long_row, val2
from integer_lattice import kernel, egcd, orbit
from formal_stacks import prefixes
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form

def nearest_odd(x):
    k = x.numerator // x.denominator
    return min((a for a in range(max(1, k - 3), k + 5) if a % 2), key=lambda a: (abs(a - x), a))

def first_lift(z, T, v):
    aT, ET, y = pairs(z, T)[T]
    e, b, q, K, k, w = block(y)
    A = nearest_odd(Q(2 ** v, z))
    B = 2 ** v - z * A
    if not gcd(A, B) == 1:
        raise AssertionError('Failed obligation: gcd(A, B) == 1')
    m = (3 if K == 1 else b) * aT
    D = 2 ** (T + e if K == 1 else T + k)
    if not 2 ** v % D == 0:
        raise AssertionError('Failed obligation: 2 ** v % D == 0')
    n = 2 ** v // D
    lam0 = m // gcd(m, A)
    U0 = lam0 * A // m
    M = 4 * w - 3
    if K == 1:
        lam = lam0 * M // gcd(M, lam0 * n)
        U = lam * A // m
        r = -lam * n // M
        s = U + 2 * 3 ** (e - 1) * r
        c = short_row(e, q, s, r)
        if not s == Q(A, gcd(m, A)) * (Q(2 * b * aT, D) * (Q(ET, aT) - Q(B, A)) - 1):
            raise AssertionError('Failed obligation: s == Q(A, gcd(m, A)) * (Q(2 * b * aT, D) * (Q(ET, aT) - Q(B, A)) - 1)')
    else:
        R0 = (2 * w - 1) * U0 - 2 * lam0 * n
        dd = gcd(M, R0)
        ell = M // dd
        lam, u, rho = (lam0 * ell, ell * U0, R0 // dd)
        c = long_row(e, K, w, rho, (u - rho) // 2)
    original = pairs(z, T + k + 1)[T:]
    root, output = (form(c, original, 0), form(c, original, 1))
    if not (root[0] % 2 and root[0] * z + root[1] == 0):
        raise AssertionError('Failed obligation: root[0] % 2 and root[0] * z + root[1] == 0')
    if not output == (lam * A, lam * B):
        raise AssertionError('Failed obligation: output == (lam * A, lam * B)')
    if not (gcd(*output) == lam and val2(output[0] * z + output[1]) == v):
        raise AssertionError('Failed obligation: gcd(*output) == lam and val2(output[0] * z + output[1]) == v')
    return dict(z=z, T=T, y=y, e=e, K=K, k=k, w=w, v=v, target=[A, B], scalar=lam, content=gcd(*output), c=c, price=sum(map(abs, c)), root=root, raw=output, Q=str(Q(2 ** v, abs(A) + abs(B))), C_T=str(Q(ET, aT)))

def shorten(c, K):
    if not K:
        return c
    reduced = Matrix(K).lll(delta=Q(3, 4)).tolist()
    for _ in range(20):
        changed = False
        for row in reduced:
            rr = sum((x * x for x in row))
            q = Q(sum((x * y for x, y in zip(c, row))), rr)
            k = (q + Q(1, 2)).numerator // (q + Q(1, 2)).denominator
            choices = [[x - h * y for x, y in zip(c, row)] for h in (0, k - 1, k, k + 1)]
            nxt = min(choices, key=lambda a: (sum(map(abs, a)), sum((x * x for x in a))))
            if nxt != c:
                c, changed = (nxt, True)
        if not changed:
            break
    return list(map(int, c))

def direction_lift(z, T, S, A, B):
    P = pairs(z, T + S + 1)[T:]
    constraints = [[p[0] * z + p[1] for p in P[:S + 1]], [P[j + 1][0] for j in range(S + 1)], [P[j + 1][1] for j in range(S + 1)]]
    augmented = [constraints[0] + [0], constraints[1] + [-A], constraints[2] + [-B]]
    K = kernel(augmented, S + 2)
    lam, lift = (0, [0] * (S + 2))
    for v in K:
        gg, a, b = egcd(lam, v[-1])
        lift = [a * x + b * y for x, y in zip(lift, v)]
        lam = gg
    if not (lam and lam % 2 and (lift[-1] == lam)):
        raise AssertionError('Failed obligation: lam and lam % 2 and (lift[-1] == lam)')
    c = shorten(lift[:-1], kernel(constraints, S + 1))
    if not form(c, P, 1) == (lam * A, lam * B):
        raise AssertionError('Failed obligation: form(c, P, 1) == (lam * A, lam * B)')
    root = form(c, P, 0)
    if not (root[0] % 2 and root[0] * z + root[1] == 0):
        raise AssertionError('Failed obligation: root[0] % 2 and root[0] * z + root[1] == 0')
    if not gcd(*form(c, P, 1)) == lam:
        raise AssertionError('Failed obligation: gcd(*form(c, P, 1)) == lam')
    return dict(S=S, scalar=lam, c=c, price=sum(map(abs, c)), root=root, raw=form(c, P, 1), content=lam)

def adaptive(r, s, t, h):
    word = 'EC' * r + 'EEC' * s + 'EC' * t
    n, N = (4, len(word))
    P = prefixes(word)
    a, b = P[-1]
    y0 = -b * pow(a, -1, 2 ** N) % 2 ** N
    y = y0 + h * 2 ** N
    st, actual, tape = orbit(y, N)
    if not (tape == word and actual == P):
        raise AssertionError('Failed obligation: tape == word and actual == P')
    S = N - n
    eq = [[P[j + i][0] * y + P[j + i][1] for j in range(S + 1)] for i in range(n)]
    K = kernel(eq, S + 1)
    outputs = [tuple((sum((v[j] * P[j + n][a] for j in range(S + 1))) for a in (0, 1))) for v in K]
    H = hermite_normal_form(Matrix(2, len(outputs), lambda i, j: outputs[j][i]))
    roots = [sum((v[j] * P[j][0] for j in range(S + 1))) for v in K]
    evalgcd = gcd(*(F[0] * y + F[1] for F in outputs))
    if not H.rows == H.cols == 2:
        raise AssertionError('Failed obligation: H.rows == H.cols == 2')
    return dict(r=r, s=s, t=t, h=h, y=y, N=N, S=S, root_gcd=gcd(*roots), H=H.tolist(), evaluation_v2=val2(evalgcd), leading_gcd=gcd(*(F[0] for F in outputs)), formal_odd=3 ** (r + 1) * (9 ** s - 8 ** s))

def formal_controls():
    R, C = (Q(1), Q(0))
    e, N = (0, 0)
    word = ''
    samples = []
    for j in range(1, 1001):
        W = 'EC' if R >= 1 else 'EEC'
        multiplier = Q(3, 4) if W == 'EC' else Q(9, 8)
        R *= multiplier
        C += Q(1, 2) / R
        word += W
        e += W.count('E')
        N += len(W)
        if not Q(3, 4) <= R <= Q(9, 8):
            raise AssertionError('Failed obligation: Q(3, 4) <= R <= Q(9, 8)')
        if not Q(4 * j, 9) <= C <= Q(2 * j, 3):
            raise AssertionError('Failed obligation: Q(4 * j, 9) <= C <= Q(2 * j, 3)')
        if j in (10, 100, 1000):
            samples.append(dict(blocks=j, length=N, E=e, R=float(R), deposit=float(C), positive_real_state=float(R * (28 + C))))
    if not ('EEE' not in word and 'CC' not in word):
        raise AssertionError("Failed obligation: 'EEE' not in word and 'CC' not in word")
    Rpoly, Cpoly = (Q(1), Q(0))
    poly_samples = []
    poly_word = ''
    for j in range(1, 1001):
        F = Q((32 + j) ** 2, 32 ** 2)
        W = 'EC' if Rpoly >= F else 'EEC'
        Rpoly *= Q(3, 4) if W == 'EC' else Q(9, 8)
        Cpoly += Q(1, 2) / Rpoly
        poly_word += W
        if not Q(3, 4) * F <= Rpoly <= Q(9, 8) * F:
            raise AssertionError('Failed obligation: Q(3, 4) * F <= Rpoly <= Q(9, 8) * F')
        if not Cpoly < Q(64, 3):
            raise AssertionError('Failed obligation: Cpoly < Q(64, 3)')
        if j in (10, 100, 1000):
            poly_samples.append(dict(blocks=j, R=float(Rpoly), deposit=float(Cpoly), positive_real_state=float(Rpoly * (28 + Cpoly))))
    if not ('EEE' not in poly_word and 'CC' not in poly_word):
        raise AssertionError("Failed obligation: 'EEE' not in poly_word and 'CC' not in poly_word")
    W = json.loads((Path(__file__).resolve().parents[1] / 'assets/calibration.json').read_text())['arc_word']
    D = [Q(0)] * (len(W) + 1)
    D[-1] = Q(4)
    for i in range(len(W) - 1, -1, -1):
        D[i] = Q(2, 3) * D[i + 1] if W[i] == 'E' else 1 + 2 * D[i + 1]

    def arc(indices):
        f = sorted(set((D[i] - D[i].numerator // D[i].denominator for i in indices)))
        gap = max((b - a for a, b in zip(f, f[1:] + [f[0] + 1])))
        return 1 - gap
    arc_all = arc(range(len(W)))
    arc_pd = arc((i for i in range(len(W)) if W[i] == 'E'))
    if not (arc_all > Q(49, 50) and arc_pd > Q(49, 50)):
        raise AssertionError('Failed obligation: arc_all > Q(49, 50) and arc_pd > Q(49, 50)')
    a, b = (1, 0)
    for i, c in enumerate(W):
        if not Q(a * 28 + b, 2 ** i) + D[i] == Q(a, 2 ** i) * (28 + D[0]):
            raise AssertionError('Failed obligation: Q(a * 28 + b, 2 ** i) + D[i] == Q(a, 2 ** i) * (28 + D[0])')
        a, b = (3 * a, 3 * b) if c == 'E' else (a, b + 2 ** i)
    R5, C5 = (Q(1), Q(0))
    for j in range(1, 501):
        m, add = (Q(5, 8), Q(3, 4)) if R5 >= 1 else (Q(5, 4), Q(1, 2))
        R5 *= m
        C5 += add / R5
        if not Q(5, 8) <= R5 <= Q(5, 4):
            raise AssertionError('Failed obligation: Q(5, 8) <= R5 <= Q(5, 4)')
    return dict(ternary_critical=samples, exact_arc_all=str(arc_all), exact_arc_pd=str(arc_pd), arc_pd_float=float(arc_pd), ternary_zero_exponential_drift_summable=poly_samples, quinary_R=float(R5), quinary_C=float(C5), scope='Prescribed formal words and rational negative tail; no positive integer DIV example')

def paid_one_transition():
    from sympy import symbols, expand
    ell = symbols('ell')
    word = 'EC' * 3 + 'EEC' * 2
    P = prefixes(word)
    y = 2 + 128 * ell
    c = [80 + 2664 * ell, 0, -24 - 1350 * ell, 0, 1 + 307 * ell, 0, 0, -17 * ell, 0]
    F = [tuple((expand(sum((c[j] * P[j + i][k] for j in range(9)))) for k in (0, 1))) for i in range(5)]
    roots = (17, 51, 51, 153)
    for i, si in enumerate(roots):
        if not F[i] == (si, -si * y):
            raise AssertionError('Failed obligation: F[i] == (si, -si * y)')
    lam = 5 + 396 * ell
    if not F[4] == (63 * lam, 2 * lam):
        raise AssertionError('Failed obligation: F[4] == (63 * lam, 2 * lam)')
    if not expand(c[0] - c[2] + c[4] - c[7]) == 105 + 4338 * ell:
        raise AssertionError('Failed obligation: expand(c[0] - c[2] + c[4] - c[7]) == 105 + 4338 * ell')
    alpha, beta = ([288, 432, 0, -252, -158], [-1296, -648, 0, 162, 81])
    if not all((sum((alpha[i] * P[j + i][0] + beta[i] * P[j + i][1] for i in range(5))) == 0 for j in range(9))):
        raise AssertionError('Failed obligation: all((sum((alpha[i] * P[j + i][0] + beta[i] * P[j + i][1] for i in range(5))) == 0 for j in range(9)))')
    maxE = [max((P[j + i][1] for j in range(9))) for i in (0, 1, 3)]
    if not maxE == [666, 922, 8298]:
        raise AssertionError('Failed obligation: maxE == [666, 922, 8298]')
    if not 8 * maxE[0] + 12 * maxE[1] + 7 * maxE[2] == 74478:
        raise AssertionError('Failed obligation: 8 * maxE[0] + 12 * maxE[1] + 7 * maxE[2] == 74478')
    examples = []
    for z, T in [(898 + 4096 * h, 0) for h in (0, 1, 2, 7, 1000)] + [(61356, 8), (69026, 5)]:
        st, PP, tape = orbit(z, T + 12)
        if not tape[T:T + 12] == word:
            raise AssertionError('Failed obligation: tape[T:T + 12] == word')
        yy = int(st[T])
        ll = (yy - 2) // 128
        if not ll % 32 == 7:
            raise AssertionError('Failed obligation: ll % 32 == 7')
        cc = [int(v.subs(ell, ll)) if hasattr(v, 'subs') else v for v in c]
        prefix = PP[T:]
        aT, ET = PP[T]
        Fs = [tuple((sum((cc[j] * prefix[j + i][k] for j in range(9))) for k in (0, 1))) for i in range(5)]
        if not all((Fs[i] == (roots[i] * aT, -z * roots[i] * aT) for i in range(4))):
            raise AssertionError('Failed obligation: all((Fs[i] == (roots[i] * aT, -z * roots[i] * aT) for i in range(4)))')
        target = (63 * aT, 63 * ET + 2 ** (T + 1))
        scalar = 5 + 396 * ll
        if not Fs[4] == tuple((scalar * v for v in target)):
            raise AssertionError('Failed obligation: Fs[4] == tuple((scalar * v for v in target))')
        if not (gcd(*target) == 1 and gcd(*Fs[4]) == scalar):
            raise AssertionError('Failed obligation: gcd(*target) == 1 and gcd(*Fs[4]) == scalar')
        if not val2(Fs[4][0] * z + Fs[4][1]) == T + 8:
            raise AssertionError('Failed obligation: val2(Fs[4][0] * z + Fs[4][1]) == T + 8')
        if not sum(map(abs, cc)) == 105 + 4338 * ll:
            raise AssertionError('Failed obligation: sum(map(abs, cc)) == 105 + 4338 * ll')
        examples.append(dict(z=z, T=T, y=yy, ell=ll, c=cc, roots=Fs[:4], raw=Fs[4], primitive=target, content=scalar, price=sum(map(abs, cc)), precision=T + 8, Q=str(Q(2 ** (T + 8), sum(map(abs, target))))))
    return dict(word=word, source='y=2+128*ell, ell=7 modulo32', polynomial_c=list(map(str, c)), roots=roots, content=str(lam), price='105+4338*ell', basis_relation=[alpha, beta], bounded_scalar_floor='B >= y*(9*y-544*abs(lambda))/148956', examples=examples)

def block_seed_bounds():
    checks = 0
    for r in range(1, 21):
        for u in (1, 2, 3, 7):
            y = 2 + 4 ** r * u
            st, P, tape = orbit(y, 2 * r)
            if not (tape == 'EC' * r and st[-1] == 2 + 3 ** r * u):
                raise AssertionError("Failed obligation: tape == 'EC' * r and st[-1] == 2 + 3 ** r * u")
            y = 8 ** r * u - 4
            st, P, tape = orbit(y, 3 * r)
            if not (tape == 'EEC' * r and st[-1] == 9 ** r * u - 4):
                raise AssertionError("Failed obligation: tape == 'EEC' * r and st[-1] == 9 ** r * u - 4")
            checks += 2
    return checks

def main():
    lifts = [first_lift(28, T, 13) for T in (0, 1)]
    P = pairs(2, 3)
    c = [5, -3, 1]
    if not (form(c, P, 0) == (-1, 2) and form(c, P, 1) == (15, 0)):
        raise AssertionError('Failed obligation: form(c, P, 0) == (-1, 2) and form(c, P, 1) == (15, 0)')
    exact_equality = dict(z=2, c=c, root=form(c, P, 0), raw=form(c, P, 1), content=15, Q=2)
    more = []
    for T in (6, 8, 11, 13):
        if pairs(28, T)[T][2] % 2 == 0:
            e, b, q, K, k, w = block(pairs(28, T)[T][2])
            v = max(20, T + k + 5)
            more.append(first_lift(28, T, v))
    A, B = lifts[0]['target']
    extensions = [direction_lift(28, 0, S, A, B) for S in (3, 4, 8, 9, 10)]
    if not extensions[0]['scalar'] == lifts[0]['scalar']:
        raise AssertionError("Failed obligation: extensions[0]['scalar'] == lifts[0]['scalar']")
    adaptive_results = []
    for r, s, t in ((3, 3, 3), (3, 4, 3), (4, 3, 3), (3, 3, 4), (4, 4, 4), (5, 6, 3), (6, 5, 4)):
        for h in (0, 1):
            adaptive_results.append(adaptive(r, s, t, h))
    for r in (3, 4, 5, 6):
        for s in (2, 3, 4, 5):
            for t in (0, 1, 2, 3):
                adaptive_results.append(adaptive(r, s, t, 0))
    for r, s, t in ((3, 2, 0), (3, 3, 0), (4, 2, 0), (4, 3, 3), (6, 4, 0)):
        for h in (0, 1, 2, 3, 7, 81, 10 ** 6):
            adaptive_results.append(adaptive(r, s, t, h))
    for r in (3, 4):
        for h in range(200):
            adaptive_results.append(adaptive(r, 2, 0, h))
    for rec in adaptive_results:
        r = rec['r']
        if not rec['H'] == [[9 * 4 ** r, 9 * (-pow(9, -1, 4 ** r) % 4 ** r)], [0, 2]]:
            raise AssertionError("Failed obligation: rec['H'] == [[9 * 4 ** r, 9 * (-pow(9, -1, 4 ** r) % 4 ** r)], [0, 2]]")
        if not (rec['root_gcd'] == 1 and rec['leading_gcd'] == 9):
            raise AssertionError("Failed obligation: rec['root_gcd'] == 1 and rec['leading_gcd'] == 9")
        if not rec['evaluation_v2'] == 2 * r + 1:
            raise AssertionError("Failed obligation: rec['evaluation_v2'] == 2 * r + 1")
    control = formal_controls()
    paid = paid_one_transition()
    block_checks = block_seed_bounds()
    out = dict(lifts=lifts + more, equality=exact_equality, extensions=extensions, adaptive=adaptive_results, formal_controls=control, paid_one_transition=paid, block_seed_bounds_checked=block_checks)
    dest = Path(sys.argv[1])
    dest.write_text(json.dumps(out, indent=2, default=int) + '\n')
    print(json.dumps(dict(lifts=lifts, equality=exact_equality, extensions=[{k: v for k, v in r.items() if k not in ('c', 'root', 'raw')} for r in extensions], adaptive_checks=len(adaptive_results), adaptive=[{k: r[k] for k in ('r', 's', 't', 'h', 'root_gcd', 'H', 'evaluation_v2', 'leading_gcd', 'formal_odd')} for r in adaptive_results[:14]], critical=control['ternary_critical'], summable=control['ternary_zero_exponential_drift_summable'], arc_pd=control['arc_pd_float'], paid_one_transition=paid), indent=2, default=int))
    print('PASS: exact source rows, full content, formal controls and finite adaptive images')
if __name__ == '__main__':
    main()
