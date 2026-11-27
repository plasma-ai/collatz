"""Root-corrected residue flux in complete future components; fixed sources."""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as F

from .finite_pair_budget import T, cp, label, level, require


def solve(q, c):
    records, done, cycles, peak = cp.trajectories(q, c)
    result = dict(q=q, c=c, source_cutoff=4096, rows=[])
    for A in [256, 512, 1024, 2048]:
        X = 2 * A
        J = (3 * (A.bit_length() - 1) + 4) // 5
        roots = [
            n for n in range(1, X) if (n // 2 if n % 2 == 0 else (q * n + c) // 2) >= X
        ]
        require(all(n % 2 for n in roots), 'all interval exit roots are odd')
        Cdelta = F(0)
        Croot = F(0)
        Zdelta = F(0)
        Zcross = F(0)
        Zroot = F(0)
        first_positive = None
        max_residue = None
        rows = []
        for j in range(J):
            row, old, new = level(records, done, A, j)
            B = row['B']
            labels = {n: label(records, done, n, B) for n in range(1, X)}
            total = old + new
            rc = Counter(labels[n] for n in roots if labels[n])
            # R counts vertices possessing a positive odd child below X.
            residue = Counter(
                labels[n]
                for n in range(1, X)
                if labels[n]
                and (2 * n - c) % q == 0
                and 0 < (2 * n - c) // q < X
                and ((2 * n - c) // q) % 2
            )
            delta = {f: 3 * residue[f] - v for f, v in total.items()}
            for f, v in total.items():
                require(new[f] == residue[f] + rc[f], 'exact odd-source/root flux')
                require(
                    2 * new[f] - old[f] == delta[f] + 3 * rc[f],
                    'centered root correction',
                )
                if old[f] and delta[f] > 0 and first_positive is None:
                    first_positive = dict(
                        B=B,
                        target=f,
                        L=old[f],
                        N=new[f],
                        V=v,
                        R=residue[f],
                        roots=rc[f],
                        delta=delta[f],
                        sources=[n for n, e in labels.items() if e == f],
                    )
                rat = F(abs(delta[f]), rc[f])
                if max_residue is None or rat > max_residue['ratio']:
                    max_residue = dict(
                        B=B,
                        target=f,
                        L=old[f],
                        N=new[f],
                        V=v,
                        R=residue[f],
                        roots=rc[f],
                        delta=delta[f],
                        ratio=rat,
                    )
            cd = sum(old[f] * delta[f] for f in total)
            cr = sum(old[f] * rc[f] for f in total)
            zd = sum(d * d for d in delta.values())
            zc = sum(delta[f] * rc[f] for f in total)
            zr = sum(r * r for r in rc.values())
            require(row['C'] == cd + 3 * cr, 'root-corrected covariance')
            require(row['Z'] == zd + 6 * zc + 9 * zr, 'root-corrected centered square')
            Cdelta += T**j * cd
            Croot += T**j * cr
            Zdelta += T**j * zd
            Zcross += T**j * zc
            Zroot += T**j * zr
            rows.append(dict(B=B, Cdelta=cd, Croot=cr, Zdelta=zd, Zcross=zc, Zroot=zr))
        result['rows'].append(
            dict(
                A=A,
                J=J,
                H=A * 2**J,
                Cdelta=Cdelta,
                Croot=Croot,
                Zdelta=Zdelta,
                Zcross=Zcross,
                Zroot=Zroot,
                positive_witness=first_positive,
                max_residue_root_ratio=max_residue,
                levels=rows,
            )
        )
    return result
