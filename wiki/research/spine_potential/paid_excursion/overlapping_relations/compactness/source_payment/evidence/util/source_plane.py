"""Primitive source-plane relations and exact whole-word admission tests."""

from __future__ import annotations

from fractions import Fraction as F

from discrepancy_core import N, disc, primitive, residual
from source_geometry import data, dot, need


def root_tests():
    out = []
    for m in (27, 703):
        for h in range(1, 5):
            K = 2 * h + 2
            X, O, lam, gam, hs, dip = data(m, h + K + 1)
            w = [F(1, (j + 1) ** 2) for j in range(K + 1)]
            rows = [hs[i : i + K + 1] for i in range(h)]
            alpha = residual([F(1)] * (K + 1), rows, w)
            f = residual([g - m for g in gam[: K + 1]], rows, w)
            z = residual(hs[h : h + K + 1], rows, w)
            cc = dot(z, alpha, w)
            tt = dot(z, f, w)
            aa = dot(alpha, alpha, w)
            rr = -dot(alpha, f, w) / aa
            fp = [fj + rr * aj for fj, aj in zip(f, alpha)]
            ee = dot(fp, fp, w)
            omega = dot(z, fp, w)
            v0 = [wi * (cc * fj - tt * aj) for wi, fj, aj in zip(w, f, alpha)]
            src = sum((v * g for v, g in zip(v0, gam)))
            need(src, 'src')
            v = [b / src for b in v0]
            need(
                N(v)
                == (ee * cc**2 + aa * omega**2)
                / (ee * cc - aa * omega * (m - rr)) ** 2,
                'N(v) == (ee * cc ** 2 + aa * omega ** 2) / (ee * cc - aa * omega * (m - rr)) ** 2',
            )
            need(
                all(disc(hs, v, i) == 0 for i in range(h + 1)),
                'all((disc(hs, v, i) == 0 for i in range(h + 1)))',
            )
            need(
                sum((b * g for b, g in zip(v, gam))) == 1,
                'sum((b * g for b, g in zip(v, gam))) == 1',
            )
            vv = primitive(v, lam, X)
            need(
                F(vv['S']).denominator == 1 and int(vv['S']) % 16 ** (h + 1) == 0,
                "F(vv['S']).denominator == 1 and int(vv['S']) % 16 ** (h + 1) == 0",
            )
            A = sum((F(int(c)) * lj for c, lj in zip(vv['c'], lam)))
            S = F(vv['S'])
            root = F(m) - S / A if A else None
            delta = F(m) - root if root is not None else None

            def v2q(q):
                return (
                    (abs(q.numerator) & -abs(q.numerator)).bit_length()
                    - 1
                    - ((q.denominator & -q.denominator).bit_length() - 1)
                )

            admitted = (
                root is not None
                and root.denominator % 2 == 1
                and (v2q(delta) >= 4 * (h + K + 1))
            )
            out.append(
                dict(
                    m=m,
                    h=h,
                    K=K,
                    terminal=4 * (h + K + 1),
                    root=str(root),
                    v2_difference=v2q(delta),
                    admitted=admitted,
                    live=dip is None,
                    energy=str(N(v)),
                    relation=vv,
                    a=str(aa),
                    e=str(ee),
                    r=str(rr),
                    zeta=str(cc),
                    omega=str(omega),
                )
            )
    return out
