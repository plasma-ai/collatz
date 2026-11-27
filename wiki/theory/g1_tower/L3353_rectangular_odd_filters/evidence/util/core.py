"""Exact full-source rectangular kernels, images, jets and deterministic words.

Every condition is checked under python -O. Logarithms are display only.
"""

from __future__ import annotations

import importlib.util
import sys
import time
from fractions import Fraction as F
from math import ceil, comb, gcd, lcm, log2
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpz_mat
from tools import Checker

CHECKER = Checker(quiet=True)
sys.set_int_max_str_digits(0)
SPEC = importlib.util.spec_from_file_location(
    'primitive_quotient_evidence',
    Path(__file__).resolve().parents[3]
    / 'L3348_primitive_character_quotient/evidence/main.py',
)
Q = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(Q)
Q.CHECKER = CHECKER


def check(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)


def source_data(word, count, eta=1):
    f = [0] * (count + 1)
    J = [None] * (count + 1)
    tau = [None] * (count + 1)
    s = j = 0
    for t, bit in enumerate(word):
        if s > count:
            break
        if bit:
            J[s], tau[s] = (j, t)
            s += 1
        else:
            f[s] += eta * 2**j
            j += 1
    check(all((v is not None for v in J)), 'all((v is not None for v in J))')
    return (f, J, tau)


def bitlog(x):
    x = abs(F(x))
    return log2(x.numerator) - log2(x.denominator) if x else None


def coded_word(count, seed=1):
    """Stage q is q choices of 100/110, then 1^(3q), then 0.

    Every infinite choice sequence satisfies the formal tending H1 condition.
    The fixed real bank 2^46 meets every depth envelope; this does NOT assert
    integer realizability. A simple fixed recurrence chooses this sample.
    """
    word, stages = ([], [])
    q = 1
    state = seed
    while len(word) < count:
        start = len(word)
        for _ in range(q):
            state = (1664525 * state + 1013904223) % 2**32
            word += [1, state >> 31 & 1, 0]
        anchor = len(word)
        word += [1] * (3 * q) + [0]
        stages.append((q, start, anchor, len(word)))
        q += 1
    return (word, stages)


def exact_quotient(word, n, N, a=3, eta=1, Y=8, raw=False, reconstruct=False):
    t0 = time.monotonic()
    f, J, tau = source_data(word, max(N, n) + 1, eta)
    rows = [[f[k - l] for l in range(n + 1)] for k in range(n + 1, N)]
    if rows:
        M = fmpz_mat(rows)
        H, U = M.transpose().lll(transform=True)
        check(U * M.transpose() == H, 'U * M.transpose() == H')
        zero = [
            i for i in range(U.nrows()) if not any((H[i, j] for j in range(H.ncols())))
        ]
        if not zero:
            return dict(n=n, N=N, rank=0)
        K = fmpz_mat([[U[i, j] for j in range(U.ncols())] for i in zero]).lll()
        check(K.nrows() + M.rank() == n + 1, 'K.nrows() + M.rank() == n + 1')
        check(
            K * M.transpose() == fmpz_mat(K.nrows(), M.nrows()),
            'K * M.transpose() == fmpz_mat(K.nrows(), M.nrows())',
        )
    else:
        K = fmpz_mat([[int(i == j) for j in range(n + 1)] for i in range(n + 1)])
    smith = K.snf()
    check(
        all((smith[i, i] == 1 for i in range(K.nrows()))),
        'all((smith[i, i] == 1 for i in range(K.nrows())))',
    )
    weights = [2**l * a ** (n - l) for l in range(n + 1)]
    T = fmpz_mat(
        [
            [
                weights[l],
                sum((f[j] * 2 ** (l + j) * a ** (n - l - j) for j in range(n - l + 1))),
            ]
            for l in range(n + 1)
        ]
    )
    I = K * T
    if I.rank() != 2:
        return dict(n=n, N=N, rank=K.nrows(), image_rank=I.rank())
    IH, IU = I.hnf(transform=True)
    check(IU * I == IH, 'IU * I == IH')
    h1, h12, h2 = map(int, (IH[0, 0], IH[0, 1], IH[1, 1]))
    a2, c2 = (2 ** Q.val(h1, 2), 2 ** Q.val(h2, 2))
    b2 = h12 * pow(h1 // a2, -1, c2) % c2 if c2 > 1 else 0
    B = fmpz_mat(
        [[K[i, j] * weights[j] for j in range(n + 1)] for i in range(K.nrows())]
    )
    E = fmpq_mat(B * B.transpose())
    R = E.solve(fmpq_mat(I))
    metric = (fmpq_mat(I.transpose()) * R).inv()
    form = [[Q.fq(metric[i, j]) for j in range(2)] for i in range(2)]
    precision = N + J[N - n - 1]
    S = []
    total = F(0)
    for j in range(n + 1):
        total += F(f[j] * 2**j, a**j)
        S.append(total)
    yres = Q.bank_residue(word, precision + 8, a, eta)
    least = yres % 2**precision
    while least < a - 2 + eta or (least - eta) % (a - 2):
        least += 2**precision
    z2 = sum(((least + s) ** 2 for s in S))
    out = dict(
        n=n,
        N=N,
        rank=K.nrows(),
        image_rank=2,
        a=a,
        eta=eta,
        M=precision,
        triple=[a2, b2, c2],
        residue=str(least),
        source_price_bits=bitlog(abs(Y) + sum((abs(s) for s in [S[-1]]))),
    )
    for name, basis in [
        ('odd', [[a * a2, a * b2 % c2], [0, c2]]),
        ('integer', [[h1 * (a // gcd(a, h1)), h12 * (a // gcd(a, h1))], [0, h2]]),
    ]:
        if all((row[1] % a == 0 for row in basis)):
            out[name] = dict(guard=False)
            continue
        red, steps = Q.gauss(basis, form)
        w = red[0] if red[0][1] % a else red[1]
        check(w[0] % a == 0 and w[1] % a != 0, 'w[0] % a == 0 and w[1] % a != 0')
        mu2 = Q.quadratic(w, w, form)
        check(mu2 * z2 >= 2 ** (2 * precision), 'mu2 * z2 >= 2 ** (2 * precision)')
        lift = fmpq_mat([w]) * metric * R.transpose() * fmpq_mat(K)
        check(
            lift * fmpq_mat(T) == fmpq_mat([w]), 'lift * fmpq_mat(T) == fmpq_mat([w])'
        )
        check(
            sum((Q.fq(lift[0, j]) ** 2 * weights[j] ** 2 for j in range(n + 1))) == mu2,
            'sum((Q.fq(lift[0, j]) ** 2 * weights[j] ** 2 for j in range(n + 1))) == mu2',
        )
        l1 = sum((abs(Q.fq(lift[0, j])) * weights[j] for j in range(n + 1)))
        check(mu2 <= l1 * l1 <= (n + 1) * mu2, 'mu2 <= l1 * l1 <= (n + 1) * mu2')
        price = abs(Y) + abs(S[-1])
        z2Y = sum(((Y + s) ** 2 for s in S))
        excludes = mu2 * z2Y < 2 ** (2 * precision)
        budget_excludes = mu2 * price * price * (n + 1) < 2 ** (2 * precision)
        check(not budget_excludes or excludes, 'not budget_excludes or excludes')
        check(
            not excludes or (Y - yres) % 2**precision != 0,
            'not excludes or (Y - yres) % 2 ** precision != 0',
        )
        out[name] = dict(
            guard=True,
            mu2=str(mu2),
            log_mu=bitlog(mu2) / 2,
            normalized=bitlog(mu2) / 2 - n * log2(a),
            budget_margin=precision - bitlog(mu2) / 2 - bitlog(price) - log2(n + 1) / 2,
            direct_l1_margin=precision - bitlog(l1) - bitlog(price),
            excludes=excludes,
            budget_excludes=budget_excludes,
            gauss_steps=steps,
            minimizing_lift_integral=all(
                (Q.fq(x).denominator == 1 for x in lift.entries())
            ),
            first_image=list(map(str, red[0])),
            chosen=list(map(str, w)),
        )
        if name == 'odd' and reconstruct:
            coordinates = fmpq_mat([w]) * metric * R.transpose()
            transformed = coordinates * fmpq_mat(IU).inv()
            canonical = IU * K
            d0 = lcm(
                Q.fq(transformed[0, 0]).denominator, Q.fq(transformed[0, 1]).denominator
            )
            check(d0 % 2 == 1, 'd0 % 2 == 1')
            zsum = sum(
                (
                    abs(int(canonical[i, j])) * weights[j]
                    for i in range(2, canonical.nrows())
                    for j in range(n + 1)
                )
            )
            factor = max(1, ceil(F(50 * zsum, 1) / (l1 * d0)))
            factor += 1 - factor % 2
            d = d0 * factor
            coeff = []
            for i in range(canonical.nrows()):
                v = d * Q.fq(transformed[0, i])
                if i < 2:
                    check(v.denominator == 1, 'v.denominator == 1')
                    coeff.append(v.numerator)
                else:
                    coeff.append((v + F(1, 2)).numerator // (v + F(1, 2)).denominator)
            z = fmpz_mat([coeff]) * canonical
            check(
                z * M.transpose() == fmpz_mat(1, M.nrows()),
                'z * M.transpose() == fmpz_mat(1, M.nrows())',
            )
            check(
                z * T == fmpz_mat([[d * w[0], d * w[1]]]),
                'z * T == fmpz_mat([[d * w[0], d * w[1]]])',
            )
            content = gcd(d * w[0], d * w[1])
            check(
                content // 2 ** Q.val(content, 2) == d,
                'content // 2 ** Q.val(content, 2) == d',
            )
            norm = sum((abs(int(z[0, j])) * weights[j] for j in range(n + 1)))
            paid = F(norm, d)
            check(abs(paid - l1) <= l1 / 100, 'abs(paid - l1) <= l1 / 100')
            check(
                (w[0] * yres + w[1]) % 2**precision == 0,
                '(w[0] * yres + w[1]) % 2 ** precision == 0',
            )
            out['witness'] = dict(
                P=list(map(str, z.entries())),
                odd_content=str(d),
                image=[str(d * w[0]), str(d * w[1])],
                M=precision,
                normalized_l1=str(paid),
                normalized_l1_bits=bitlog(paid),
                margin=precision - bitlog(paid) - bitlog(price),
                strict_certificate=paid * price < 2**precision,
                denominator_bits=d.bit_length(),
                max_coefficient_bits=max(
                    (abs(int(v)).bit_length() for v in z.entries())
                ),
            )
    if raw:
        out['metric'] = [[str(x) for x in row] for row in form]
    out['seconds'] = time.monotonic() - t0
    return out


def critical_clock(count):
    word, stages = ([], [])
    q, odds, evens = (1, 0, 0)
    while len(word) < count:
        d = q + 8
        odds += d
        target = (3**odds).bit_length() - 1 - odds - 2 * q
        e = target - evens
        check(e >= 3, 'e >= 3')
        stages.append(
            dict(
                q=q,
                start=len(word),
                anchor=len(word),
                depth=d,
                odds=odds,
                J=target,
                e=e,
            )
        )
        word += [1] * d + [0] * e
        evens, q = (target, q + 1)
    return (word, stages)


def critical_codes(count, seed=1):
    word, stages = ([], [])
    q, odds, evens, state = (20, 0, 0, seed)
    while len(word) < count:
        choices = []
        for _ in range(q):
            state = (1664525 * state + 1013904223) % 2**32
            choices.append(state >> 31 & 1)
        while sum(choices) > q // 2:
            choices[choices.index(1)] = 0
        h = sum(choices)
        start = len(word)
        for bit in choices:
            word += [1, bit, 0]
        anchor = len(word)
        odds += 4 * q + h
        target = (3**odds).bit_length() - 1 - odds - 5 * (q - 19)
        e = target - evens - (2 * q - h)
        check(e >= 1 and 5 * e < 6 * q - 20, 'e >= 1 and 5 * e < 6 * q - 20')
        stages.append(
            dict(
                q=q,
                start=start,
                anchor=anchor,
                depth=3 * q,
                h=h,
                odds=odds,
                J=target,
                e=e,
            )
        )
        word += [1] * (3 * q) + [0] * e
        evens, q = (target, q + 1)
    return (word, stages)


def source_checks(label, word, stages, bank):
    depths = [0] * (len(word) + 1)
    for t in range(len(word) - 1, -1, -1):
        depths[t] = depths[t + 1] + 1 if word[t] else 0
    s = 0
    max_integer_gap = -(10**9)
    for t, bit in enumerate(word):
        check(
            2 ** (t + depths[t]) <= bank * 3**s, '2 ** (t + depths[t]) <= bank * 3 ** s'
        )
        max_integer_gap = max(max_integer_gap, t + depths[t] - (3**s).bit_length() + 1)
        s += bit
    for prev, cur in zip(stages, stages[1:]):
        q = prev['q']
        bnext = 3 * cur['depth'] - 2 * cur['anchor']
        check(
            bnext < 3 * prev['depth'] - 2 * prev['anchor'],
            "bnext < 3 * prev['depth'] - 2 * prev['anchor']",
        )
        for t in range(prev['anchor'] + prev['depth'], cur['anchor']):
            check(3 * depths[t] - 2 * t < bnext, '3 * depths[t] - 2 * t < bnext')
        tail = prev['depth'] - (3 * prev['depth'] - 2 * prev['anchor'] - bnext) // 5
        check(tail > 0, 'tail > 0')
        if label != 'critical_clock':
            check(25 * tail > 3 * q + 55, '25 * tail > 3 * q + 55')
    rows = []
    for st in stages[:12]:
        m, j, e = (st['odds'], st['J'], st['e'])
        atom = F(2 ** (j - e) * (2**e - 1) * 2**m, 3**m)
        scale = 2 * st['q'] if label == 'critical_clock' else 5 * (st['q'] - 19)
        check(
            F(1, 2 ** (scale + 2)) < atom < F(1, 2**scale),
            'F(1, 2 ** (scale + 2)) < atom < F(1, 2 ** scale)',
        )
        rows.append(
            dict(
                q=st['q'],
                m=m,
                J=j,
                e=e,
                atom_log=bitlog(atom),
                atom_log_per_m=bitlog(atom) / m,
            )
        )
    return dict(
        label=label,
        steps=len(word),
        stages=len(stages),
        bank=str(bank),
        envelope_checks=len(word),
        max_integer_gap=max_integer_gap,
        atoms=rows,
    )


def convolution(x, b):
    ans = [F(0)] * (len(x) + len(b) - 1)
    for i, v in enumerate(x):
        for j, w in enumerate(b):
            ans[i + j] += v * w
    return ans


def flat_jet_quotient(word, n, N, k, a=3, eta=1, Y=8, do_opt=False):
    """Paid image of P=c+(2-aq)^k R, before/after the mass-one filter.

    Filter coefficients have real values binomial(k,j)/2^k. The all-order
    odd-approximation lemma realizes their image-preserving infimum. No
    dyadic denominator is silently admitted as an exact coefficient lift.
    """
    check(1 <= k and n + k < N, '1 <= k and n + k < N')
    f, J, _ = source_data(word, max(N, n + k) + 1, eta)
    m = n - k
    fac = [comb(k, j) * 2 ** (k - j) * (-a) ** j for j in range(k + 1)]
    param = [[int(j == 0) for j in range(n + 1)]]
    for l in range(m + 1):
        param.append([fac[j - l] if 0 <= j - l <= k else 0 for j in range(n + 1)])
    Z = fmpz_mat(param)
    C = fmpz_mat([[f[j - l] for l in range(n + 1)] for j in range(n + 1, N)])
    H, U = (Z * C.transpose()).lll(transform=True)
    inds = [i for i in range(U.nrows()) if not any((H[i, j] for j in range(H.ncols())))]
    out = dict(n=n, N=N, k=k, final_degree=n + k, parameter_rank=len(inds))
    if not inds:
        return out
    K = fmpz_mat([[U[i, j] for j in range(U.ncols())] for i in inds]).lll() * Z
    check(
        K * C.transpose() == fmpz_mat(K.nrows(), C.nrows()),
        'K * C.transpose() == fmpz_mat(K.nrows(), C.nrows())',
    )
    weights = [2**l * a ** (n - l) for l in range(n + 1)]
    evalmat = fmpz_mat(
        [
            [
                weights[l],
                sum((f[j] * 2 ** (l + j) * a ** (n - l - j) for j in range(n - l + 1))),
            ]
            for l in range(n + 1)
        ]
    )
    I = K * evalmat
    out['image_rank'] = I.rank()
    if I.rank() != 2:
        return out
    IH = I.hnf()
    h1, h12, h2 = map(int, (IH[0, 0], IH[0, 1], IH[1, 1]))
    a2, c2 = (2 ** Q.val(h1, 2), 2 ** Q.val(h2, 2))
    b2 = h12 * pow(h1 // a2, -1, c2) % c2 if c2 > 1 else 0
    M = N + J[N - n - 1]
    out.update(M=M, triple=[a2, b2, c2])
    xrows = [
        [F(int(K[i, l]) * weights[l]) for l in range(n + 1)] for i in range(K.nrows())
    ]
    filt = [F(comb(k, j), 2**k) for j in range(k + 1)]
    filtered = [convolution(row, filt) for row in xrows]
    S = sum((F(f[j] * 2**j, a**j) for j in range(n + k + 1)))
    price = abs(Y) + abs(S)
    rho = Q.bank_residue(word, M + 8, a, eta)
    for name, rows in [('before', xrows), ('filtered', filtered)]:
        B = fmpq_mat([[fmpq(v.numerator, v.denominator) for v in row] for row in rows])
        E = B * B.transpose()
        R = E.solve(fmpq_mat(I))
        metric = (fmpq_mat(I.transpose()) * R).inv()
        form = [[Q.fq(metric[i, j]) for j in range(2)] for i in range(2)]
        red, steps = Q.gauss([[a * a2, a * b2 % c2], [0, c2]], form)
        w = red[0] if red[0][1] % a else red[1]
        check(w[0] % a == 0 and w[1] % a != 0, 'w[0] % a == 0 and w[1] % a != 0')
        mu2 = Q.quadratic(w, w, form)
        coef = fmpq_mat([w]) * metric * R.transpose()
        xx = coef * B
        check(
            sum((Q.fq(v) ** 2 for v in xx.entries())) == mu2,
            'sum((Q.fq(v) ** 2 for v in xx.entries())) == mu2',
        )
        check(
            coef * fmpq_mat(I) == fmpq_mat([w]), 'coef * fmpq_mat(I) == fmpq_mat([w])'
        )
        check((w[0] * rho + w[1]) % 2**M == 0, '(w[0] * rho + w[1]) % 2 ** M == 0')
        l1 = sum((abs(Q.fq(v)) for v in xx.entries()))
        margin = M - bitlog(l1) - bitlog(price)
        cert = l1 * price < 2**M
        check(not cert or (Y - rho) % 2**M != 0, 'not cert or (Y - rho) % 2 ** M != 0')
        if w[0] == 0:
            check(
                l1 * abs(S) >= abs(w[1]) >= 2**M, 'l1 * abs(S) >= abs(w[1]) >= 2 ** M'
            )
        pp = coef * fmpq_mat(K)
        for d in range(1, k):
            check(
                sum(
                    (
                        Q.fq(pp[0, j]) * comb(j, d) * F(2, a) ** (j - d)
                        for j in range(d, n + 1)
                    )
                )
                == 0,
                'sum((Q.fq(pp[0, j]) * comb(j, d) * F(2, a) ** (j - d) for j in range(d, n + 1))) == 0',
            )
        u = sum((Q.fq(pp[0, j]) * weights[j] for j in range(n + 1)))
        check(u == w[0], 'u == w[0]')
        original = [Q.fq(pp[0, j]) * weights[j] for j in range(n + 1)]
        residual = []
        for j in range(n - k + 1):
            value = original[j] - (u if j == 0 else 0)
            value -= sum(
                (
                    (-1) ** i * comb(k, i) * residual[j - i]
                    for i in range(1, min(k, j) + 1)
                )
            )
            residual.append(value)
        recovered = convolution(
            residual, [F((-1) ** i * comb(k, i)) for i in range(k + 1)]
        )
        recovered[0] += u
        check(recovered == original, 'recovered == original')
        amplitude = abs(u) + sum((abs(v) for v in residual))
        if name == 'filtered':
            check(l1 <= amplitude, 'l1 <= amplitude')
        out[name] = dict(
            mu2=str(mu2),
            log_mu=bitlog(mu2) / 2,
            l1=str(l1),
            log_l1=bitlog(l1),
            direct_margin=margin,
            cert=cert,
            w=list(map(str, w)),
            gauss_steps=steps,
            amplitude=str(amplitude),
            amplitude_bits=bitlog(amplitude),
            amplitude_margin=M - bitlog(amplitude) - bitlog(price),
        )
        if name == 'filtered' and do_opt:
            d = N - n - 1
            corr = [
                sum((original[j] * original[j + h] for j in range(len(original) - h)))
                if h < len(original)
                else F(0)
                for h in range(d + 1)
            ]
            gram = fmpq_mat(
                [
                    [
                        fmpq(corr[abs(i - j)].numerator, corr[abs(i - j)].denominator)
                        for j in range(d + 1)
                    ]
                    for i in range(d + 1)
                ]
            )
            ones = fmpq_mat([[1] for _ in range(d + 1)])
            solution = gram.solve(ones)
            mass = sum((Q.fq(v) for v in solution.entries()))
            bf = [Q.fq(v) / mass for v in solution.entries()]
            optimal = convolution(original, bf)
            check(
                sum(bf) == 1 and sum(optimal) == u, 'sum(bf) == 1 and sum(optimal) == u'
            )
            check(
                sum((v * v for v in optimal)) == 1 / mass <= mu2,
                'sum((v * v for v in optimal)) == 1 / mass <= mu2',
            )
            optl1 = sum((abs(v) for v in optimal))
            optprice = abs(Y) + abs(sum((F(f[j] * 2**j, a**j) for j in range(N))))
            optcert = optl1 * optprice < 2**M
            check(
                not optcert or (Y - rho) % 2**M != 0,
                'not optcert or (Y - rho) % 2 ** M != 0',
            )
            out['optimal_scalar'] = dict(
                degree=d,
                final_degree=N - 1,
                log_mu=-bitlog(mass) / 2,
                log_l1=bitlog(optl1),
                direct_margin=M - bitlog(optl1) - bitlog(optprice),
                cert=optcert,
                filter=list(map(str, bf)),
            )
    check(
        F(out['filtered']['mu2']) <= F(out['before']['mu2']),
        "F(out['filtered']['mu2']) <= F(out['before']['mu2'])",
    )
    return out
