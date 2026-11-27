"""Apply the retained independent-precision/full-content bridge to this source."""

import json
import math
from flint import fmpq, fmpq_mat, fmpz_mat
from .projected_layers import gauss, lib, log2, short
from .integral_phases import ceil_half_log
from .prefix_saturation import saturated


def ceil_log(q):
    q = fmpq(q)
    k = int(q.p).bit_length() - int(q.q).bit_length()
    while fmpq(2) ** k < q:
        k += 1
    while fmpq(2) ** (k - 1) >= q:
        k -= 1
    return k


def run(tape):
    n, s = (10, 2)
    h, E, Q, V, sat = saturated(n, s, tape, with_basis=True)
    P = fmpz_mat(
        [
            lib.prefix([int(Q[i, j]) for j in range(Q.ncols())], h, 4 * n - s)
            for i in range(Q.nrows())
        ]
    )
    G = fmpq_mat(Q * Q.transpose())
    Gi = G.inv()
    N = fmpq_mat(V.transpose()) * Gi * fmpq_mat(V)
    HH, T = V.hnf(transform=True)
    lib.ck(
        T * V == HH and abs(T.det()) == 1,
        'exact certificate: T * V == HH and abs(T.det()) == 1',
    )
    H = fmpz_mat([[HH[i, j] for j in range(2)] for i in range(2)])
    PG = fmpq_mat(H) * N.inv() * fmpq_mat(H.transpose())
    u, v, aa, bb, ab, _ = gauss(PG)
    out = dict(n=n, s=s, tape=tape, E=E, rows=[])
    for uv, norm2 in [(u, aa), (v, bb)]:
        image = fmpz_mat([uv]) * H
        iq, ip = (int(image[0, 0]), int(image[0, 1]))
        icoeff = fmpz_mat(
            [[sum((uv[i] * T[i, j] for i in range(2))) for j in range(T.ncols())]]
        )
        lib.ck(icoeff * V == image, 'exact certificate: icoeff * V == image')
        original_q = icoeff * Q
        original_p = icoeff * P
        lib.ck(
            [sum(original_q), sum(original_p)] == [iq, ip],
            'exact certificate: [sum(original_q), sum(original_p)] == [iq, ip]',
        )
        coeff = fmpq_mat(image) * N.inv() * fmpq_mat(V.transpose()) * Gi
        qr = coeff * fmpq_mat(Q)
        pr = coeff * fmpq_mat(P)
        lib.ck(
            [sum(qr), sum(pr)] == [iq, ip],
            'exact certificate: [sum(qr), sum(pr)] == [iq, ip]',
        )
        lib.ck(
            (qr * qr.transpose())[0, 0] == norm2,
            'exact certificate: (qr * qr.transpose())[0, 0] == norm2',
        )
        lib.ck(
            all(
                (
                    lib.coefficient([qr[0, j] for j in range(qr.ncols())], h, k)
                    == pr[0, k]
                    for k in range(pr.ncols())
                )
            ),
            'exact certificate: all((lib.coefficient([qr[0, j] for j in range(qr.ncols())], h, k) == pr[0, k] for k in range(pr.ncols())))',
        )
        mu = math.lcm(*(int(x.q) for x in coeff))
        cc = fmpz_mat([[int(x * mu) for x in coeff]])
        lib.ck(
            fmpq_mat(cc) == coeff * mu, 'exact certificate: fmpq_mat(cc) == coeff * mu'
        )
        qc, pc = (cc * Q, cc * P)
        lib.ck(
            [sum(qc), sum(pc)] == [mu * iq, mu * ip],
            'exact certificate: [sum(qc), sum(pc)] == [mu * iq, mu * ip]',
        )
        Sc = sum((abs(int(x)) for x in qc)) + sum((abs(int(x)) for x in pc))
        Sr = sum((abs(x) for x in qr)) + sum((abs(x) for x in pr))
        lib.ck(Sc == mu * Sr, 'exact certificate: Sc == mu * Sr')
        d = math.gcd(3 * iq, ip)
        full_content = math.gcd(3 * int(sum(qc)), int(sum(pc)))
        lib.ck(full_content == mu * d, 'exact certificate: full_content == mu * d')
        val_mu = int(lib.v2(mu))
        val_d = int(lib.v2(d))
        primitive_precision = E + val_mu - int(lib.v2(full_content))
        lib.ck(
            primitive_precision == E - val_d,
            'exact certificate: primitive_precision == E - val_d',
        )
        paid_norm = fmpq(Sc, full_content)
        oldW = short.source(n, tape, s)[2]
        nu = max((w // (w & -w) for w in oldW))
        lib.ck(nu % 2 == 1, 'odd return clearing')
        lib.ck(
            all((nu * int(qc[0, j]) % oldW[j] == 0 for j in range(Q.ncols()))),
            'returned coefficients satisfy every original termwise weight',
        )
        old_full_norm = nu * Sc
        old_bank_content = nu * full_content
        lib.ck(
            fmpq(old_full_norm, old_bank_content) == paid_norm,
            'full original norm and return clearing cancel against full bank content',
        )
        lib.ck(
            E + val_mu - int(lib.v2(old_bank_content)) == primitive_precision,
            'odd return clearing preserves primitive precision',
        )
        gain = primitive_precision - ceil_log(paid_norm)
        basegain = E - ceil_log(Sr)
        lib.ck(gain >= basegain > 0, 'exact certificate: gain >= basegain > 0')
        lib.ck(
            Sr**2 <= fmpq(25 * Q.ncols(), 16) * norm2,
            'exact certificate: Sr ** 2 <= fmpq(25 * Q.ncols(), 16) * norm2',
        )
        out['rows'].append(
            dict(
                image_P_mod3=ip % 3,
                projected_logQ=log2(norm2) / 2,
                rational_full_upper_bits=ceil_log(Sr),
                clearing_bits=mu.bit_length(),
                clearing_v2=val_mu,
                full_bank_content_bits=full_content.bit_length(),
                primitive_precision=primitive_precision,
                paid_norm_upper_bits=ceil_log(paid_norm),
                gain_lower=gain,
                base_gain_lower=basegain,
                original_integral_image_witness=True,
                returned_to_old_termwise_lattice=True,
                odd_return_clearing_bits=nu.bit_length(),
                old_full_norm_bits=old_full_norm.bit_length(),
                old_bank_content_bits=old_bank_content.bit_length(),
            )
        )
    lib.ck(
        any((x['image_P_mod3'] for x in out['rows'])),
        "exact certificate: any((x['image_P_mod3'] for x in out['rows']))",
    )
    return out
