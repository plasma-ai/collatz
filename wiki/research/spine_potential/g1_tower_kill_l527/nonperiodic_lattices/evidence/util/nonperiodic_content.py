"""Exact first tests for adaptive H1 determinant weighting.

Author diagnostics only. The recursive sequence has two nonsingular Hankel
families over F_3. No test asserts an integer realizer of the infinite word.
Run with the repository environment, nice 10, and the memory wrapper.
"""

from __future__ import annotations

import json
from math import gcd, lcm
from fractions import Fraction

from flint import fmpq, fmpq_mat, fmpq_poly, nmod_mat
from tools import Checker

CHECKS = 0
CHECKER = Checker(quiet=True)


def ck(value, name):
    global CHECKS
    CHECKS += 1
    if not CHECKER.check(name, bool(value)):
        raise ArithmeticError(name)


def vp(value, p):
    value = abs(int(value))
    if not value:
        raise ArithmeticError("valuation of zero")
    e = 0
    while value % p == 0:
        value //= p
        e += 1
    return e


def det3(values, start, size, signed=False):
    def value(k):
        v = values[k]
        return (2 * v - 1) % 3 if signed else v

    return int(nmod_mat([[value(start + i + j) for j in range(size)]
                        for i in range(size)], 3).det())


def build_beta(length):
    beta = [1]
    for m in range(1, (length + 1) // 2 + 1):
        for candidate in (0, 1):
            trial = beta + [candidate]
            if det3(trial, 1, m):
                beta = trial
                break
        else:
            raise ArithmeticError("odd extension failed")
        for candidate in (0, 1):
            trial = beta + [candidate]
            if det3(trial, 2, m, signed=True):
                beta = trial
                break
        else:
            raise ArithmeticError("even extension failed")
        ck(det3(beta, 1, m) != 0, "binary Hankel unit")
        ck(det3(beta, 2, m, signed=True) != 0, "signed Hankel unit")
    return beta


def coordinates(beta):
    b = [0] + [1 - x for x in beta[1:]]
    d = [4 * j + 5 + bit for j, bit in enumerate(b)]
    S, T, E = [0], [0], [0]
    for j in range(len(d) - 1):
        S.append(S[-1] + d[j])
        T.append(T[-1] + 1 + d[j + 1])
        E.append(3**d[j] * E[-1] + 2**T[-2])
    for j in range(len(d)):
        ck(S[j] == 2*j*j + 3*j + sum(b[:j]), "odd clock")
        ck(T[j] - S[j] == 5*j + b[j], "clock difference")
        if j:
            ck(3 <= d[j] - d[j-1] <= 5, "bounded increasing depths")
            ck(3*(d[j]-d[j-1])-2*(d[j-1]+1) <= 0,
               "nonincreasing anchor scores including the initial tie")
    return b, d, S, T, E


def polynomial(a, b, n):
    A = fmpq_mat([[a[i+j] for j in range(n)] for i in range(n)])
    B = fmpq_mat([[b[i+j] for j in range(n)] for i in range(n)])
    da = A.det()
    if da:
        p = (-A.solve(B)).charpoly() * da
    else:
        vals = [(A*x+B).det() for x in range(n+1)]
        p, basis, X = fmpq_poly(0), fmpq_poly(1), fmpq_poly([0, 1])
        for k in range(n+1):
            p += vals[0] * basis
            vals = [y-x for x, y in zip(vals, vals[1:])]
            basis = basis*(X-k)/(k+1)
    for value in (0, 1, -1, 2):
        ck(p(value) == (A*value+B).det(), "independent polynomial evaluation")
    den = lcm(*(int(x.denominator) for x in p))
    ints = [int(x*den) for x in p]
    content = gcd(*ints)
    cs = [x//content for x in ints]
    ck(gcd(*cs) == 1, "complete primitive coefficient gcd")
    ck(den & (den-1) == 0, "only dyadic denominators")
    return p, cs, den, content


def seed_mod(S, T, precision):
    modulus = 1 << precision
    total = 0
    for j in range(len(T)-1):
        if T[j] >= precision:
            return -total % modulus
        total += pow(3, -S[j+1], modulus) << T[j]
        total %= modulus
    raise ArithmeticError("seed prefix too short")


def evaluate(cs, x, modulus):
    total = 0
    for c in reversed(cs):
        total = (total*x+c) % modulus
    return total


def test_family(n, mode, data):
    bits, depths, S, T, E = data
    r = None if mode == "natural" else int(mode[-1])
    fs = [0 if mode == "natural" else r*j*(j-1)-bits[j]
          for j in range(2*n-1)]
    aa = [fmpq(3**S[j]) * fmpq(2)**(fs[j]-S[j])
          for j in range(2*n-1)]
    bb = [fmpq(E[j]) * fmpq(2)**(fs[j]-S[j])
          for j in range(2*n-1)]
    p, cs, den, content = polynomial(aa, bb, n)
    v3_content = vp(content, 3)
    if mode == "natural":
        expected = 4*(n-2)**2 + 5*(n-2)
        ck(v3_content == expected, "natural exact quadratic 3-content")
        const = p(0)
        ck(vp(int(const.numerator), 3) == expected,
           "natural constant attains 3-content")
    else:
        ck(v3_content == 0, "weighted 3-content vanishes")
        ck(vp(int(p[1].numerator), 3) == 0, "weighted linear coefficient unit")
        W = [T[j]-S[j]+fs[j] for j in range(2*n-1)]
        ck(W == [r*j*j+(5-r)*j for j in range(2*n-1)], "exact convex evaluation clock")
        predicted = n*W[n-1]+vp(den, 2)-vp(content, 2)
        if r >= 3:
            coefficient_clock = [fs[j]-S[j] for j in range(2*n-1)]
            ck(vp(content, 2)-vp(den, 2) == n*coefficient_clock[n-1],
               "exact convex coefficient-clock normalization")
            ck(predicted == n*T[n-1], "quadratic weight gives no extra primitive precision")
        precision = max(predicted+40, 100)
        rho = seed_mod(S, T, precision)
        value = evaluate(cs, rho, 1 << precision)
        ck(value != 0 and vp(value, 2) == predicted,
           "independent exact primitive evaluation valuation")
        diagonal = fmpq(1)
        for i in range(n):
            diagonal *= aa[2*i]
        raw_norm = sum(abs(c) for c in p)
        if r >= 2:
            ck(abs(p[n]) >= diagonal / 3**n,
               "all-order leading coefficient lower bound")
            ck(raw_norm <= diagonal * 2**n, "all-order full norm upper bound")
            ck(raw_norm >= diagonal / 3**n, "all-order full norm lower bound")
    odd = content >> vp(content, 2)
    height = sum(abs(c) for c in cs).bit_length()
    out = dict(n=n, mode=mode, degree=len(cs)-1, H=height,
               v2_content=vp(content, 2), v3_content=v3_content,
               odd_content_bits=odd.bit_length(),
               remaining_content_bits=(odd//3**v3_content).bit_length())
    end_gcd = gcd(cs[0], cs[-1])
    three_gcd = gcd(end_gcd, cs[1])
    ck(end_gcd % three_gcd == 0, "three-coefficient gcd divides endpoint gcd")
    out.update(primitive_endpoint_gcd=str(end_gcd),
               primitive_three_coefficient_gcd=str(three_gcd))
    if mode != "natural":
        out.update(V=predicted, margin=predicted-height,
                   exact_odd_content=str(odd))
    return out


def controls():
    rows = []
    for multiplier, eta, d, g in ((3, 1, 1, 1), (3, -1, 2, 1), (5, 1, 2, 3)):
        x0 = (2**d-eta)//(multiplier-2)
        ck((multiplier-2)*x0+eta == 2**d, "control state filter")
        x = x0
        for _ in range(d+g):
            x = (multiplier*x+eta)//2 if x % 2 else x//2
        ck(x == x0, "direct cyclic control")
        for n in (2, 3, 5, 8):
            S = [d*j for j in range(2*n-1)]
            T = [(d+g)*j for j in range(2*n-1)]
            E = [0]
            for j in range(2*n-2):
                E.append(multiplier**d*E[-1]+eta*(2**g-1)*2**T[j])
            ck(all(multiplier**S[j]+E[j] == 2**T[j] for j in range(2*n-1)),
               "one constant positive bank")
            natural = [fmpq(2)**(g*j) for j in range(2*n-1)]
            ck(fmpq_mat([[natural[i+j] for j in range(n)] for i in range(n)]).det() == 0,
               "unweighted actual cyclic root survives")
            for r in (1, 2):
                fs = [r*j*(j-1) for j in range(2*n-1)]
                aa = [fmpq(multiplier**S[j])*fmpq(2)**(fs[j]-S[j])
                      for j in range(2*n-1)]
                bb = [fmpq(E[j])*fmpq(2)**(fs[j]-S[j]) for j in range(2*n-1)]
                _, cs, den, content = polynomial(aa, bb, n)
                W = r*(n-1)*(n-2)+g*(n-1)
                V = n*W+vp(den, 2)-vp(content, 2)
                value = sum(cs)
                ck(value != 0 and vp(value, 2) == V, "weighted cyclic exact nonzero value")
                ck(2**V <= abs(value) <= sum(abs(c) for c in cs),
                   "cyclic integer ceiling retained")
                rows.append(dict(multiplier=multiplier, eta=eta, n=n, r=r, V=V,
                                 H=sum(abs(c) for c in cs).bit_length()))
    word = [int(x) for x in "111010010001010"]
    powers, carries = [1], [0]
    x = 7
    for j, bit in enumerate(word):
        ck(x % 2 == bit, "seed seven exact parity word")
        x = (3*x+1)//2 if bit else x//2
        powers.append(powers[-1]*3**bit)
        carries.append(3**bit*carries[-1]+bit*2**j)
    anchors = [(0, 3), (4, 1), (7, 1), (11, 1)]
    banks = [(Fraction(powers[t], 2**(t+d)), Fraction(carries[t]+2**t, 2**(t+d)))
             for t, d in anchors]
    vector, scales, tolls = (629, -963, 295, 195), (9, 1, 1, 1), (1, 3, 7, 1)
    ck(sum(v*t for v, t in zip(vector, tolls)) == 0, "seed seven carry cancellation")
    uv = [sum(v*s*bank[k] for v, s, bank in zip(vector, scales, banks)) for k in (0, 1)]
    ck(uv == [Fraction(9, 4096), Fraction(-63, 4096)] and uv[0]*7+uv[1] == 0,
       "seed seven admissible root retained")
    return rows


def run():
    max_n = 14
    beta = build_beta(max(160, max_n*12))
    data = coordinates(beta)
    results = []
    for n in range(2, max_n+1):
        for mode in ("natural", "convex1", "convex2", "convex3"):
            out = test_family(n, mode, data)
            results.append(out)
            print(json.dumps(out), flush=True)
    control_rows = controls()
    return dict(beta=beta, checks=CHECKS, results=results, controls=control_rows)
