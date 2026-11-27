"""Exact price of signed refund coupling at one natural path node.

D = Phi_orig - sum of complete primitive Phi over every 3-term relation of the
DAG (split relations t_i = M_i t_i + (1-M_i) t_i included).  The held
3-term premise turns this into Phi_orig <= sum(eps log H_r + C) + D, so D is
the consumer's net internal price (it equals J_T for positive trees).
"""

import json, sys
from fractions import Fraction as F
from math import gcd, log2
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import subtotal_checks as A

out, norm, need, val = A.out, A.norm, A.need, A.val


def lgF(x):
    return log2(x.numerator) - log2(x.denominator)


def caterpillar_rel(items):
    """relations for summing items left to right; returns (relations, total)."""
    rels, s = [], items[0]
    for x in items[1:]:
        rels.append([s, x])
        s += x
    return rels, s


def price(xs, k, S, M):
    R0 = norm(xs)[0]
    rels = []
    pieces_in, pieces_out = [], []
    for i, Mi in zip(S, M):
        a, b = Mi * xs[i], (1 - Mi) * xs[i]
        if Mi not in (0, 1):
            rels.append([a, b])  # split relation a+b=t_i
        if a:
            pieces_in.append(a)
        if b:
            pieces_out.append(b)
    r1, P = caterpillar_rel(xs[:k])
    rels += r1
    r2, X = caterpillar_rel(pieces_in) if len(pieces_in) > 1 else ([], pieces_in[0])
    rels += r2
    need(X != 0 and X % out(P) == 0, 'full outside refund')
    rest = pieces_out + [xs[i] for i in range(k, len(xs)) if i not in S]
    rest.sort(key=lambda v: (val(v, 2), -val(v, 3)))
    r3, Z = caterpillar_rel([P + X] + rest)
    rels.append([P, X])
    rels += r3
    need(Z == sum(xs), 'endpoint')
    tot = F(1)
    hs = 0.0
    for r in rels:
        if 0 in r or sum(r) == 0:
            return None
        R, H, g = norm(r)
        tot *= R
        hs += log2(H)
    D = lgF(R0) - lgF(tot)
    mass = sum(log2(abs(m)) + log2(abs(1 - m)) for m in M if m not in (0, 1))
    return dict(
        k=k,
        support=len(S),
        D=D,
        height_sum=hs,
        relations=len(rels),
        gcd_P_X_bits=log2(out(gcd(P, X))),
        state_bits=log2(out(P)),
        X_out_bits=log2(out(X)),
        mass_bits=mass,
    )


def lll_vector(xs, k, cols):
    import flint

    uk = out(sum(xs[:k]))
    d = len(cols)
    BIG = uk << 8
    rows = []
    for j, c in enumerate(cols):
        r = [0] * (d + 1)
        r[j] = 1
        r[d] = (xs[c] % uk) * BIG
        rows.append(r)
    rows.append([0] * d + [uk * BIG])
    red = flint.fmpz_mat(rows).lll()
    best = None
    for i in range(red.nrows()):
        row = [int(red[i, j]) for j in range(d + 1)]
        if row[d] or not any(row[:d]):
            continue
        Mv = row[:d]
        if sum(m * xs[c] for m, c in zip(Mv, cols)) == 0:
            continue  # exact syzygy: zero sibling, degenerate
        mass = sum(log2(abs(m)) for m in Mv if m)
        if best is None or mass < best[0]:
            best = (mass, Mv)
    return best


def refund_suite():
    res = []
    for name in ('deep', 'crt'):
        for complete in (False, True):
            xs0, z, N = A.fixture(name, complete)
            ys = A.normalize(xs0)
            m = len(ys) - 1
            base = A.ledger(ys, A.caterpillar(len(ys)))
            for k in range(2, m + 1):
                uk = out(sum(ys[:k]))
                # single column refund on t_k
                Mk = uk // gcd(uk, out(ys[k]))
                one = price(ys, k, [k], [Mk])
                rec = dict(
                    name=name,
                    completed=complete,
                    k=k,
                    N=N,
                    natural_J=base['J'],
                    single=one,
                )
                for scope, cols in (
                    ('later', list(range(k, m + 1))),
                    ('all_tolls', list(range(1, m + 1))),
                ):
                    if scope == 'all_tolls':
                        cols = [
                            c for c in cols if c >= k
                        ]  # pieces must be outside the prefix
                    if len(cols) < 2:
                        continue
                    b = lll_vector(ys, k, cols)
                    if b is None:
                        continue
                    S = [c for c, mv in zip(cols, b[1]) if mv]
                    Mv = [mv for mv in b[1] if mv]
                    rec[scope] = price(ys, k, S, Mv)
                    rec[scope + '_lattice_mass'] = b[0]
                    break
                res.append(rec)
            print(name, complete, flush=True)
    return res
