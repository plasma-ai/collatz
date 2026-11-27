"""Test the complete source-weighted root-transfer overlap.

The two covariance sign witnesses use exact fractions. The large-source
integrals are independent-phase diagnostics, not quadrature enclosures.
"""

from __future__ import annotations

import json
import random
from fractions import Fraction
from pathlib import Path

from arithmetic_tests import orbit, require
from artifacts import artifact_path
from harmonic_weights import DEN, np, optimize, sample


def exact_fibre_tests():
    rows = []
    # For n=1,N=2,a=3: D=3+2 Re(su), V=3+2 Re(su^2), S=1/D.
    # At s=1 the third-root fibres of v=1 and v=-1 have these values.
    for v, D, V in [(1, [5, 2, 2], [5, 2, 2]), (-1, [1, 4, 4], [5, 2, 2])]:
        D, V = [Fraction(d) for d in D], [Fraction(z) for z in V]
        S = [1 / d for d in D]
        EV = sum(V) / 3
        ES = sum(S) / 3
        EVS = sum(z * w for z, w in zip(V, S)) / 3
        cov = EVS - EV * ES
        require(EV == 3, 'correct target conditional mean')
        require(
            cov == (Fraction(-1, 5) if v == 1 else Fraction(1, 2)),
            'exact opposite covariance signs',
        )
        rows.append(
            dict(
                s=1,
                v=v,
                D=[str(d) for d in D],
                V=[str(z) for z in V],
                covariance=str(cov),
            )
        )
    return rows


def weights_at(xs, multipliers, phases, denominator, size, selected=None):
    times = list(range(len(xs))) if selected is None else selected
    out = []
    for k in multipliers:
        coeff = np.zeros((len(phases), size), dtype=complex)
        for t in times:
            angle = np.fromiter(
                (((p * xs[t] * k) % denominator) / denominator for p in phases),
                float,
                len(phases),
            )
            coeff[:, t] = np.exp(2j * np.pi * angle)
        out.append(1 + np.abs(np.fft.fft(coeff, axis=1)) ** 2)
    return out


def case(n, N, M, a=3, c=1, count=96):
    width, size = 9, 1 << max(10, (16 * M).bit_length())
    Vnt, Wnt, _, _ = sample(n, N, a, c, width, 48, 1907, size)
    q, _ = optimize(Vnt.reshape(-1), Wnt)
    pi = q / q.sum()
    rng = random.Random(3001)
    phases = [rng.getrandbits(256) for _ in range(count)]
    old, current = orbit(n, N, a, c), orbit(n, M, a, c)
    envelopes = []
    for p in (2, 3, 7):
        coeff = np.zeros(size, dtype=complex)
        coeff[np.arange(0, N, p)] = 1
        envelopes.append(
            np.broadcast_to(1 + np.abs(np.fft.fft(coeff)) ** 2, (count, size))
        )

    def values(phase_numerators, denominator):
        D = (
            weights_at(
                old, [a**j for j in range(width)], phase_numerators, denominator, size
            )
            + envelopes
        )
        S = sum(p / d for p, d in zip(pi, D))
        V = weights_at(current, [2], phase_numerators, denominator, size)[0]
        return V, S

    V, S = values(phases, DEN)
    root_values = [values([p + j * DEN for p in phases], a * DEN) for j in range(a)]
    LV = sum(v for v, _ in root_values) / a
    LS = sum(s for _, s in root_values) / a
    LVS = sum(v * s for v, s in root_values) / a
    covariance = LVS - LV * LS
    C = float(np.mean(V * S))
    Croot = float(np.mean(LVS))

    # Independently form the root-averaged numerator from actual residue
    # selectors. Its exponents are integral after subtracting the residue.
    Q = np.ones_like(V)
    for residue in range(a):
        coeff = np.zeros((count, size), dtype=complex)
        for t, x in enumerate(current):
            if x % a == residue:
                exponent = 2 * ((x - residue) // a)
                angles = np.fromiter(
                    (((p * exponent) % DEN) / DEN for p in phases), float, count
                )
                coeff[:, t] = np.exp(2j * np.pi * angles)
        Q += np.abs(np.fft.fft(coeff, axis=1)) ** 2
    err = float(np.max(np.abs(Q - LV)))
    require(err < 1e-8, 'root averaging agrees with exact source residue formula')

    masks = [
        ('complete', list(range(M))),
        ('old', list(range(N))),
        ('return', list(range(N, M))),
        ('even', [t for t, x in enumerate(current) if x % 2 == 0]),
        ('odd', [t for t, x in enumerate(current) if x % 2 == 1]),
    ]
    result = dict(
        n=str(n),
        N=N,
        M=M,
        a=a,
        c=c,
        time_grid=size,
        phases=count,
        root_formula_max_float_error=err,
        mean_density_root_error=float(np.mean(LVS) / C - 1),
        covariance_mean=float(np.mean(covariance) / C),
        covariance_absolute_mean=float(np.mean(np.abs(covariance)) / C),
        covariance_positive_fraction=float(np.mean(covariance > 0)),
        features=[],
    )
    for label, times in masks:
        if len(times) < 2:
            continue
        D0, D1 = weights_at(current, [1, a], phases, DEN, size, times)
        f, g = np.log(D0), np.log(D1) - np.log(D0)
        direct = float(np.mean(V * S * g) / C)
        root_old_term = np.zeros_like(V)
        root_direct_term = np.zeros_like(V)
        for j, (Vr, Sr) in enumerate(root_values):
            Dr = weights_at(
                current, [1], [p + j * DEN for p in phases], a * DEN, size, times
            )[0]
            fr = np.log(Dr)
            root_old_term += Vr * Sr * fr / a
            root_direct_term += Vr * Sr * (f - fr) / a
        main = float(np.mean(Q * LS * f - root_old_term) / Croot)
        covpart = float(np.mean(covariance * f) / Croot)
        root_direct = float(np.mean(root_direct_term) / Croot)
        require(
            abs(root_direct - main - covpart) < 1e-10,
            'joint-sample transfer decomposition includes covariance exactly',
        )
        result['features'].append(
            dict(
                selector=label,
                direct_mean=direct,
                root_sample_mean=root_direct,
                conditional_main=main,
                covariance_term=covpart,
                transferred_sum=main + covpart,
                sampling_discrepancy=main + covpart - direct,
            )
        )
    print(
        n,
        N,
        M,
        'covariance mean/abs',
        result['covariance_mean'],
        result['covariance_absolute_mean'],
        flush=True,
    )
    for row in result['features']:
        print(' ', row, flush=True)
    return result


def main():
    exact = exact_fibre_tests()
    print('Exact root-fibre covariance witnesses:', exact, flush=True)
    cases = [
        case(9785245695, 18, 36),
        case(28421783759099645432693444557934690303, 66, 132),
        case(5, 15, 30, 3, -1),
        case(13, 14, 28, 5, 1),
    ]
    artifact_path(Path(__file__).stem + '.json').write_text(
        json.dumps(dict(exact_covariance_witnesses=exact, diagnostics=cases), indent=2)
        + '\n'
    )
    print(
        'Root-transfer tests complete; large-source integrals are diagnostics.',
        flush=True,
    )


if __name__ == '__main__':
    main()
