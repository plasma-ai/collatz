"""Dilute first tests and source reanchoring after a frozen height cap fails."""

from common import HERE, ROOT, WORD, require

import json
import os
from pathlib import Path
from mixed_family import channels, compose, gmpy2, mpz, nonzero_center, visits6


def main():
    print('pid', os.getpid(), flush=True)
    dilute = []
    for K in list(range(2, 33)) + [41, 64, 127, 256, 1024]:
        P = mpz(3) ** K
        A = P.bit_length()
        D = (mpz(1) << A) - P
        N = (mpz(1) << A - K) - 1
        require('mixed_dilute_and_reanchor: 0 < N < D', 0 < N < D)
        match = next(
            (
                (eps, H)
                for eps, H, b, s in channels(N, D)
                if visits6(D, H, 0, first_only=True)
            )
        )
        dilute.append(dict(K=K, A=A, shift=match[0], depth=0))
    n, t = (2119641, 360180)
    K = 2 * n
    A = 3 * n + t
    D = (mpz(1) << A) - mpz(3) ** K
    B = 5 * (mpz(1) << 3 * n - 2) * ((mpz(1) << t) - 1)
    q, b = gmpy2.remove(B, 2)
    H, s = gmpy2.remove(q, 3)
    h = nonzero_center(D, H)
    require('mixed_dilute_and_reanchor: 0 < abs(h) < D', 0 < abs(h) < D)
    parameter = (h - D) // H
    S = (mpz(1) << b) * mpz(3) ** s
    require('mixed_dilute_and_reanchor: D + H * parameter == h', D + H * parameter == h)
    shadow = dict(
        K=K, A=A, depth=0, raw_mass_bound_bits=(5 * S + 6 * abs(parameter)).bit_length()
    )
    root = ROOT
    old = (
        root
        / 'wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/assets/near_critical_word.json'
    )
    reanchor = []
    for name, path in [('source15601', old), ('source190537', WORD)]:
        original = json.loads(path.read_text())
        K = len(original)
        cert = json.loads((HERE / f'two_fibre_{name}_certificate.json').read_text())
        cyl = json.loads((HERE / f'cylinder_{name}.json').read_text())
        anchor = int(cert['label'][1:])
        back = cyl['maximum_backward_length']
        forward = cyl['maximum_forward_length']
        protected = {(anchor + i) % K for i in range(-back, forward)}
        oldunit = original.index(1)
        protected |= {oldunit, (oldunit + 1) % K}
        free = [(anchor + i) % K for i in range(K) if (anchor + i) % K not in protected]
        values = sorted((original[i] for i in free), reverse=True)
        w = list(original)
        for i, e in zip(free, values):
            w[i] = e
        A, P, rho = compose(w)
        D = (mpz(1) << A) - P
        x = rho
        selected = None
        unit = w.index(1)
        unit_values = {}
        for i, e in enumerate(w):
            require('mixed_dilute_and_reanchor: x > D', x > D)
            if i in {unit, (unit + 1) % K}:
                unit_values[i] = x
            if w[i - 1] > 1:
                k = 1
                while w[(i + k - 1) % K] == 1:
                    k += 1
                require(
                    'mixed_dilute_and_reanchor: (x + D) % (mpz(1) << k) == 0',
                    (x + D) % (mpz(1) << k) == 0,
                )
                N = x + D >> k
                if selected is None or N < selected[1]:
                    selected = (i, N, k)
            nxt = 3 * x + D
            require(
                'mixed_dilute_and_reanchor: nxt % (1 << e) == 0', nxt % (1 << e) == 0
            )
            x = nxt >> e
        require('mixed_dilute_and_reanchor: x == rho', x == rho)
        require(
            'mixed_dilute_and_reanchor: -3 * unit_values[unit] + 2 * unit_values[(unit + 1) % K] == D',
            -3 * unit_values[unit] + 2 * unit_values[(unit + 1) % K] == D,
        )
        i, N, k = selected
        require('mixed_dilute_and_reanchor: N % 2 and 0 < N < D', N % 2 and 0 < N < D)
        numerator = D - N
        require(
            'mixed_dilute_and_reanchor: 0 < numerator < D and numerator % 2 == 0',
            0 < numerator < D and numerator % 2 == 0,
        )
        reanchor.append(
            dict(
                source=name,
                order='descending',
                label='q%d' % i,
                block_length=k,
                original_D_bits=D.bit_length(),
                quotient_numerator_bits=N.bit_length(),
                strict_literal_band=True,
                support=3,
                mass_bound=6,
                height_bound=3,
                formula='u-E_q',
                literal_numerator=str(numerator),
                original_D=str(D),
            )
        )
    result = dict(oneblock=dilute, shadow=shadow, reanchor=reanchor)
    (HERE / 'mixed_dilute_and_reanchor.json').write_text(json.dumps(result, indent=1))
    print('oneblock_sources', len(dilute), 'shadow', shadow, flush=True)
    print(
        'reanchor',
        [
            {
                k: v
                for k, v in row.items()
                if k not in ('literal_numerator', 'original_D')
            }
            for row in reanchor
        ],
        flush=True,
    )


if __name__ == '__main__':
    main()
