"""Exact first tests of band deflation, Newton certificates and signed controls."""

import json
from fractions import Fraction as Q
from math import ceil, comb

from flint import fmpz_mat

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def check(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)


def trim(p):
    p = list(p)
    while p and not p[-1]:
        p.pop()
    return p


def peval(p, q):
    value = 0
    for x in reversed(p):
        value = value * q + x
    return value


def times(p, q):
    out = [0] * max(0, len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return trim(out)


def divide(p, u, v):
    """Exact division by u+v*q, or None."""
    rem = trim(p)
    if not rem:
        return []
    out = [0] * (len(rem) - 1)
    for k in range(len(out) - 1, -1, -1):
        if rem[k + 1] % v:
            return None
        out[k] = rem[k + 1] // v
        rem[k] -= u * out[k]
    if rem[0]:
        return None
    return trim(out)


def word_integer(seed, count, a=3, eta=1):
    out = []
    for _ in range(count):
        bit = seed % 2
        out.append(bit)
        seed = (a * seed + eta) // 2 if bit else seed // 2
    return out


def formal_word(count, kind):
    out, d, h = [], 3, 0
    while len(out) < count:
        if kind == "thue":
            depth = 1 + (h + 2) // 3 + h.bit_count() % 2
            out += [1] * depth + [0]
        else:
            ratio = Q(7, 10) if kind == "filler" else (
                Q(1, 4) if d.bit_length() % 2 else Q(2, 3)
            )
            out += [1] * d + [0] + [1, 0] * int(ratio * d)
            d += 1
        h += 1
    return out[:count]


def source_terms(word):
    s = j = 0
    out = []
    for bit in word:
        if bit:
            s += 1
        else:
            out.append((j, s))
            j += 1
    return out


def v2(value):
    value = abs(value)
    return (value & -value).bit_length() - 1 if value else None


def bank(word, prec, a=3, eta=1):
    mod = 1 << prec
    inv = pow(a, -1, mod)
    return -eta * sum(pow(2, j + s, mod) * pow(inv, s, mod)
                      for j, s in source_terms(word) if j + s < prec) % mod


def support(n, lam, D):
    # c=D, so the interval is [lambda*l,lambda*l+2D].
    return [(i, l) for l in range(n + 1)
            for i in range(ceil(lam * l), (lam * l + 2 * D).__floor__() + 1)]


def matrix(sup, terms, n, N):
    rows = {}
    for col, (i, l) in enumerate(sup):
        for j, s in terms:
            if n < s + l < N:
                row = rows.setdefault((i + j, s + l), {})
                check(col not in row, "source indices must be distinct")
                row[col] = 1
    values = [[row.get(col, 0) for col in range(len(sup))] for row in rows.values()]
    return fmpz_mat(values), sorted(rows), values


def kernel(M):
    H, U = M.transpose().hnf(transform=True)
    rank = sum(any(H[i, j] for j in range(H.ncols())) for i in range(H.nrows()))
    K = fmpz_mat([[U[i, j] for j in range(U.ncols())] for i in range(rank, U.nrows())])
    check(K * M.transpose() == fmpz_mat(K.nrows(), M.nrows()), "integral kernel")
    return K.lll()


def pair(row, sup, terms, n, eta=1):
    P = [0] * (n + 1)
    for coeff, (i, l) in zip(row, sup):
        P[l] += coeff * 2**i
    C = [0] * (n + 1)
    for j, s in terms:
        if s <= n:
            for l in range(n - s + 1):
                C[l + s] += eta * P[l] * 2**j
    return trim(P), trim(C)


def x_deflate(row, sup):
    cols = {}
    for value, (i, l) in zip(row, sup):
        if value:
            cols.setdefault(l, {})[i] = value
    arrays = {l: [col.get(i, 0) for i in range(max(col) + 1)] for l, col in cols.items()}
    count = 0
    while all(peval(p, 2) == 0 for p in arrays.values()):
        arrays = {l: divide(p, -2, 1) for l, p in arrays.items()}
        check(all(p is not None for p in arrays.values()), "x deflation integrality")
        count += 1
    lookup = {(i, l): value for l, p in arrays.items() for i, value in enumerate(p) if value}
    check(set(lookup).issubset(set(sup)), "x deflation preserves each band column")
    out = [lookup.get(point, 0) for point in sup]
    check(sum(map(abs, out)) <= sum(map(abs, row)), "x deflation norm")
    return out, count


def q_deflate(P, C, a):
    r = 0
    q = Q(2, a)
    while peval(P, q) == peval(C, q) == 0:
        P, C = divide(P, 2, -a), divide(C, 2, -a)
        check(P is not None and C is not None, "q deflation integral")
        r += 1
    return P, C, r


def case(name, word, n, N, D, lam, a=3, eta=1, Y=None):
    terms = source_terms(word)
    selected = [(j, s) for j, s in terms if s < N]
    sup = support(n, lam, D)
    M, keys, values = matrix(sup, selected, n, N)
    if not M.nrows():
        return {"name": name, "empty_constraints": True}
    oscillations = []
    for k in range(n + 1, N):
        phis = [j - lam * s for j, s in selected if k - n <= s <= k]
        oscillations.append(max(phis) - min(phis) if phis else 0)
    delta = max(oscillations, default=0)
    check(M.nrows() <= (N - n - 1) * (2 * D + delta + 2), "constraint bound")
    K = kernel(M)
    prec = len(word)
    realized = bank(word, prec, a, eta) if Y is None else Y
    q = Q(2, a)
    Sn = sum(Q(2)**j * q**s for j, s in selected if s <= n)
    nonzero, certified, max_r, images, exact_roots = 0, 0, 0, [], 0
    for index in range(K.nrows()):
        raw = [int(K[index, j]) for j in range(K.ncols())]
        row, _ = x_deflate(raw, sup)
        P, C = pair(row, sup, selected, n, eta)
        check(bool(P), "nonzero specialized P")
        oldP, oldC = P[:], C[:]
        P, C, r = q_deflate(P, C, a)
        max_r = max(r, max_r)
        L = sum(map(abs, row))
        check(a**r <= 2**(2 * D) * L, "leading coefficient multiplicity bound")
        degree = max(len(P), len(C)) - 1
        alpha = a**degree * peval(P, q)
        beta = a**degree * peval(C, q)
        check(alpha.denominator == beta.denominator == 1, "integer image")
        alpha, beta = int(alpha), int(beta)
        check(bool(alpha or beta), "nonzero point image")
        weighted = sum(abs(c) * Q(2)**i * q**l for c, (i, l) in zip(row, sup))
        bound = Q(a**n * comb(n, r), (2 * a)**r) * weighted * (1 + Sn)
        check(abs(alpha) + abs(beta) <= bound, "derivative clearing bound")
        check((alpha * realized + beta) % 2**N == 0, "correct signed bank congruence")
        gamma = min([Q(0), len(selected)-lam*N] + [j-lam*s for j, s in selected])
        enhanced_precision = ceil((1+lam)*N+lam*r+gamma)
        check(enhanced_precision >= N and enhanced_precision < prec, "weighted prefix budget")
        check(all(not p or v2(p) >= ceil(lam*(l+r)) for l, p in enumerate(P)),
              "backwards deflation retains coefficient weights")
        check((alpha*realized+beta) % 2**enhanced_precision == 0,
              "weighted precision after complete q deflation")
        nonzero += 1
        images.append([alpha, beta])
        if Y is not None and alpha * Y + beta == 0:
            exact_roots += 1
        # Newton is applied before q deflation.
        initial_alpha = int(a**n * peval(oldP, q))
        initial_beta = int(a**n * peval(oldC, q))
        weights = []
        for value, (i, l) in zip(row, sup):
            if value:
                future = [j + s for j, s in terms if s >= N - l]
                check(bool(future), "enough source terms for Newton")
                weights.append(v2(value) + i + l + min(future))
        weights.sort()
        if len(weights) == 1 or weights[0] < weights[1]:
            F = initial_alpha * realized + initial_beta
            if Y is None:
                F %= 2**prec
            check(v2(F) == weights[0], "unique Newton minimum exact")
            certified += 1
        # Exact product identity for arbitrary q-factor multiplicity.
        divisor = [1]
        for _ in range(r):
            divisor = times(divisor, [2, -a])
        check(times(P, divisor) == oldP and times(C, divisor) == oldC, "deflation reconstruction")
    rank = fmpz_mat(images).rank() if images else 0
    return {"name": name, "n": n, "N": N, "D": D, "lambda": str(lam),
            "variables": len(sup), "constraints": M.nrows(), "kernel": K.nrows(),
            "delta": str(delta), "point_rank": rank, "images": nonzero,
            "exact_roots": exact_roots, "certified": certified, "max_r": max_r}


def special_deflations():
    total = 0
    for a in (3, 5):
        for r in (1, 3, 6, 12):
            for h in (2, 5):
                lam = Q(2, 5)
                exponent = ceil(lam*(r+1))
                P = [2**exponent, -2**(exponent+1)]
                C = [0]*h+[2**exponent]
                for _ in range(r):
                    P, C = times(P, [2, -a]), times(C, [2, -a])
                n, N = h+r, h+r+10
                word = [1]*h+[0]+[1, 0]*100
                terms = source_terms(word)
                selected = [(j, s) for j, s in terms if s < N]
                p, c, multiplicity = q_deflate(P, C, a)
                check(multiplicity == r, "rational-source nonzero common multiplicity")
                gamma = min([Q(0), len(selected)-lam*N]+[j-lam*s for j, s in selected])
                V = ceil((1+lam)*N+lam*r+gamma)
                Y = bank(word, len(word), a)
                value = a**(n-r)*(Y*peval(p, Q(2, a))+peval(c, Q(2, a)))
                check(value.denominator == 1 and int(value) % 2**V == 0,
                      "full-source weighted precision with nonzero q multiplicity")
                total += 1
    for a in (3, 5):
        for lam in (Q(2, 5), Q(7, 25), Q(7, 12)):
            for r in range(1, 13):
                quotient = [c*2**ceil(lam*(l+r)) for l, c in enumerate((1, -3, 5, 2, -1))]
                original = quotient
                for _ in range(r):
                    original = times(original, [2, -a])
                check(all(not c or v2(c) >= ceil(lam*l) for l, c in enumerate(original)),
                      "constructed weighted dividend")
                reduced = original
                for b in range(1, r+1):
                    reduced = divide(reduced, 2, -a)
                    check(reduced is not None, "constructed weighted integral division")
                    check(all(not c or v2(c) >= ceil(lam*(l+b)) for l, c in enumerate(reduced)),
                          "nonzero multiplicity weighted transport")
                check(reduced == quotient, "weighted division reconstruction")
                total += 1
    for a in (3, 5):
        for r in range(1, 13):
            for e in (0, 2, 5):
                P = [0] * e + [1]
                for _ in range(r):
                    P = times(P, [2, -a])
                # Constant source f=1, so C=P. Nonzero common factors.
                p, c, count = q_deflate(P, P, a)
                n = len(P) - 1
                W = sum(abs(v) * Q(2, a)**k for k, v in enumerate(P))
                check(count == r, "constructed multiplicity")
                height = a**(n - r) * (abs(peval(p, Q(2, a))) + abs(peval(c, Q(2, a))))
                check(height <= Q(a**n * comb(n, r), (2 * a)**r) * 2 * W,
                      "nontrivial deflation cost")
                check(a**r <= sum(map(abs, P)), "width zero multiplicity bound")
                total += 1
    for exponent in (1, 2, 4, 8):
        column = [0, 0, 0, 1]
        for _ in range(exponent):
            column = times(column, [-2, 1])
        sup = support(2, Q(0), exponent + 3)
        row = [column[i] if i < len(column) else 0 for i, _ in sup]
        reduced, count = x_deflate(row, sup)
        check(count == exponent, "nontrivial x-factor multiplicity")
        check(sum(abs(x) for x in reduced) == 3, "complete x deflation")
        total += 1
    for theta in (Q(3, 4), Q(9, 10)):
        for n in (2, 3, 8, 32, 128):
            for delta in (Q(0), Q(1, 3), Q(1), Q(5), Q(n, 3), Q(n)):
                D = ceil(theta * (delta + 2) / (1 - theta))
                N = int((1 + theta) * n)
                lower_v = 2 * D * (n + 1)
                upper_m = (N - n - 1) * (2 * D + delta + 2)
                exponent = ceil((1 + theta) / (1 - theta))
                check(lower_v > upper_m, "explicit dimension parameters")
                check(exponent * (lower_v - upper_m) >= upper_m,
                      "explicit pigeonhole exponent")
    return total


def main():
    args = evidence_parser(__doc__).parse_args()
    print(json.dumps({"special_deflations": special_deflations()}), flush=True)
    configs = ((8, 14, 5), (12, 21, 6)) if args.quick else ((8, 14, 5), (12, 21, 6), (16, 28, 8))
    for name in ("filler", "thue", "kink"):
        for n, N, D in configs:
            print(json.dumps(case(name, formal_word(1200, name), n, N, D, Q(2, 5))), flush=True)
    for a, eta, seed in ((3, 1, 1), (3, 1, 7), (3, 1, 27), (3, 1, 77031),
                         (3, -1, 5), (3, -1, 17), (5, 1, 1)):
        record = case(f"integer_{a}_{eta}_{seed}", word_integer(seed, 1200, a, eta),
                      12, 21, 8, Q(2, 5), a, eta, (a - 2) * seed + eta)
        if (a, eta, seed) in ((3, 1, 1), (3, -1, 5), (3, -1, 17), (5, 1, 1)):
            check(record["point_rank"] == 1 and record["exact_roots"] == record["images"] > 0,
                  "cycle images retain their actual positive root")
            check(record["certified"] == 0, "cycles have no false Newton certificate")
        print(json.dumps(record), flush=True)
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
