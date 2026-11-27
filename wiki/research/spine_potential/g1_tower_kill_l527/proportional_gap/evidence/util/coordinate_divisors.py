"""Exact single-source divisors in the full A-null module, and paid repair."""

import sys, json, math, time
from flint import fmpq, fmpq_mat, fmpq_poly, fmpz_mat
from util.asymmetric_windows import (
    ONE,
    ZERO,
    forms,
    expected,
    mul,
    inv,
    power,
    polymul,
    monomial,
    coords,
    require,
    log2int,
)


def strip(n, p):
    while n % p == 0:
        n //= p
    return n


def det2_test(m, M, s, a):
    q = monomial(26, a)
    z = monomial(295, a**11) if s == 0 else monomial(275, a**10)
    H = [ONE]
    N = M - m
    for K in range(m + 1, M + 1):
        H = polymul(H, [-mul(power(q, -K), inv(z)), ONE])
    partial = [ZERO]
    for k in range(m + 1):
        partial.append(partial[-1] + mul(power(q, k * (k - 1) // 2), power(z, k)))
    rows = []
    for j in range(2):
        av = [mul(c, power(q, -(i + j) * (i + j + 1) // 2)) for i, c in enumerate(H)]
        rows.append(
            [
                sum(av, ZERO),
                sum((mul(c, partial[m - i - j + 1]) for i, c in enumerate(av)), ZERO),
            ]
        )
    actual = mul(rows[0][0], rows[1][1]) - mul(rows[1][0], rows[0][1])
    formula = (-1) ** (N + 1) * mul(
        power(q, m * (m - 1) // 2 - 1 - N * (N + 3) // 2), power(z, m)
    )
    u = mul(power(q, -m), inv(z))
    for K in range(m + 1, M + 1):
        formula = mul(formula, mul(power(q, -K), inv(z)) - u)
    require(actual == formula and actual, 'one-source determinant identity')


def run(h, a):
    start = time.monotonic()
    m = 18 * h // 5
    D = h // 6
    k = m + h + 1
    rows = []
    vv = []
    for delta in range(-D, D + 2):
        A, C, Bs, _ = forms(h, m, delta, a)
        _, _, _, b, Dd, _ = expected(h, m, delta)
        S = fmpq(2) ** ((Dd + 19) // 20) * fmpq(a) ** (-b)
        for e in range(20):
            rr = [c for w in (A, *Bs) for c in coords(mul(monomial(e), w * S))]
            require(all(x.q == 1 for x in rr), 'safe source integrality')
            rows.append([int(x) for x in rr])
        vv += [
            20 * ((Dd + 19) // 20)
            + 26 * (k * (k - 1) // 2 - 2 * h * k)
            + bs * (k - 2 * h)
            for bs in (295, 275)
        ]
    n = min(vv) // 20
    H = fmpz_mat(rows).hnf()
    IA = fmpq_mat([[H[i, j] for j in range(20)] for i in range(20)])
    IAi = IA.inv()
    nA = math.lcm(*(int(IAi[0, j].q) for j in range(20)))
    d = strip(strip(nA, 2), a)
    Ps = []
    for s, N in enumerate((h - D, h - D - 1)):
        Pi = ONE
        for j in range(1, N + 1):
            Pi = mul(Pi, fmpq_poly([a**j]) - monomial(26 * j))
        Ps.append(Pi)
        det2_test(m + D + s, m + h, s, a)
    PI = [inv(p) for p in Ps]
    transformed = []
    for i in range(20, 60):
        require(all(H[i, j] == 0 for j in range(20)), 'actual A-null module')
        rr = []
        for s in range(2):
            b = fmpq_poly([H[i, 20 + 20 * s + j] for j in range(20)])
            reduced = mul(b, PI[s]) * fmpq(d, 1 << n)
            require(
                all(c.q == 1 for c in coords(reduced)),
                'full projected B divisor with the scalar A-ideal price',
            )
            rr.extend(int(c) for c in coords(reduced))
        transformed.append(rr)
    Z = fmpz_mat(transformed)
    idx = abs(int(Z.det()))
    SN = Z.snf()
    exponent = max(abs(int(SN[i, i])) for i in range(40))
    require(idx > 0, 'the paid coordinate family has finite index in the full B dual')

    def norm(p):
        return abs(fmpq_mat([coords(mul(monomial(e), p)) for e in range(20)]).det())

    logs = [log2int(int(norm(p))) for p in Ps]
    Tdet = abs(
        int(fmpz_mat([[H[i, j] for j in range(20, 60)] for i in range(20, 60)]).det())
    )
    require(
        idx * (1 << (40 * n)) * int(norm(Ps[0])) * int(norm(Ps[1])) == Tdet * d**40,
        'exact repaired index formula',
    )
    # First test of the remaining, genuinely coupled interpolation lattice.
    Zred, U = Z.lll(transform=True)
    require(U * Z == Zred and abs(U.det()) == 1, 'exact coupled module basis')
    tmat = fmpz_mat(
        [
            [int(j == (i + 1) % 20) * (2 if i == 19 else 1) for j in range(20)]
            for i in range(20)
        ]
    )
    tm40 = fmpz_mat(
        [
            [tmat[i % 20, j % 20] if i // 20 == j // 20 else 0 for j in range(40)]
            for i in range(40)
        ]
    )
    action = fmpq_mat(Zred * tm40) * fmpq_mat(Zred).inv()
    require(
        all(x.q == 1 for x in action.entries()),
        'the actual divided lattice is stable under O',
    )
    orbit = []
    v = fmpz_mat([[Zred[0, j] for j in range(40)]])
    base_norm = (v * v.transpose())[0, 0]
    for j in range(20):
        orbit.append([v[0, k] for k in range(40)])
        require(
            (v * v.transpose())[0, 0] <= 4 * base_norm,
            'bounded multiplication by each t power',
        )
        v = v * tm40
    require(
        fmpz_mat(orbit).rank() == 20, 'twenty independent multiples in one field line'
    )
    gram = Zred * Zred.transpose()
    gram_inv = fmpq_mat(gram).inv()
    lower = 1 / max(gram_inv[i, i] for i in range(40))
    upper = max(int(gram[i, i]) for i in range(40))
    from util.covolume_dual import logq

    print(
        json.dumps(
            dict(
                h=h,
                a=a,
                n=n,
                nA_log=log2int(nA),
                d=str(d),
                Pi_norm_logs=logs,
                repaired_index_log=log2int(idx),
                repaired_exponent_log=log2int(exponent),
                coupled_ordinary_first_lower_log=logq(lower) / 2,
                coupled_ordinary_basis_upper_log=log2int(upper) / 2,
                coupled_ordinary_mean_log=log2int(idx) / 40,
                seconds=time.monotonic() - start,
            )
        ),
        flush=True,
    )
    return Zred


if __name__ == '__main__':
    for h in map(int, sys.argv[2:]):
        run(h, int(sys.argv[1]))
