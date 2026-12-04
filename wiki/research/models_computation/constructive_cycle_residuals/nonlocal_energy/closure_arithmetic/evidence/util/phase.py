from checks import require

"""Full-conductor Farey transport when gcd(K,A)>1, including its phase.

Two neighboring multipliers avoid accidentally deleting conductor factors.
This is a representation identity, not a nonvanishing theorem.
"""
from math import gcd
from depth import source


def phase_transport(w):
    K, A = (len(w), sum(w))
    g = gcd(K, A)
    k, a = (K // g, A // g)
    D, rho = source(w)
    mod = abs(D)
    if mod <= 1:
        return None
    kp = 0 if k == 1 else -pow(a, -1, k) % k
    ap = (1 + kp * a) // k
    require(k * ap - kp * a == 1, 'k * ap - kp * a == 1')
    tau = pow(2, a, mod) * pow(3, -k, mod) % mod
    omega = pow(2, ap, mod) * pow(3, -kp, mod) % mod
    require(pow(tau, g, mod) == 1, 'pow(tau, g, mod) == 1')
    require(
        pow(omega, k, mod) == 2 * pow(tau, kp, mod) % mod,
        'pow(omega, k, mod) == 2 * pow(tau, kp, mod) % mod',
    )
    require(
        pow(omega, a, mod) == 3 * pow(tau, ap, mod) % mod,
        'pow(omega, a, mod) == 3 * pow(tau, ap, mod) % mod',
    )
    dp = 2**ap - 3**kp
    dpp = 2 ** (ap + a) - 3 ** (kp + k)
    require(gcd(dp, dpp) == 1, 'gcd(dp, dpp) == 1')
    prefix = 0
    nr = []
    tr = []
    for i, e in enumerate(w):
        n = k * prefix - a * i
        t = ap * i - kp * prefix
        require(
            ap * n + a * t == prefix and kp * n + k * t == i,
            'ap * n + a * t == prefix and kp * n + k * t == i',
        )
        nr.append(n)
        tr.append(t)
        prefix += e
    low = min(nr)
    coefficients = [[0] * g for _ in range(k)]
    for n, t in zip(nr, tr):
        q, r = divmod(n - low, k)
        coefficients[r][(t + kp * q) % g] += 2**q
    C = [
        sum((c * pow(tau, t, mod) for t, c in enumerate(row))) % mod
        for row in coefficients
    ]
    P = sum((c * pow(omega, r, mod) for r, c in enumerate(C))) % mod
    raw = sum((pow(omega, n, mod) * pow(tau, t, mod) for n, t in zip(nr, tr))) % mod
    require(
        raw == pow(omega, low, mod) * P % mod, 'raw == pow(omega, low, mod) * P % mod'
    )
    require(
        rho[0] % mod == pow(3, K - 1, mod) * raw % mod,
        'rho[0] % mod == pow(3, K - 1, mod) * raw % mod',
    )
    J0 = []
    J1 = []
    for r in range(k):
        prev = C[r - 1] if r else 2 * pow(tau, kp, mod) * C[k - 1]
        J0.append((prev - C[r]) % mod)
        J1.append((tau * prev - C[r]) % mod)
    j0 = sum((c * pow(omega, r, mod) for r, c in enumerate(J0))) % mod
    j1 = sum((c * pow(omega, r, mod) for r, c in enumerate(J1))) % mod
    require(j0 == (omega - 1) * P % mod, 'j0 == (omega - 1) * P % mod')
    require(j1 == (omega * tau - 1) * P % mod, 'j1 == (omega * tau - 1) * P % mod')
    unit = pow(3, K - 1, mod) * pow(omega, low, mod) % mod
    require(
        (dp * rho[0] - unit * pow(3, kp, mod) * j0) % mod == 0,
        '(dp * rho[0] - unit * pow(3, kp, mod) * j0) % mod == 0',
    )
    require(
        (dpp * rho[0] - unit * pow(3, kp + k, mod) * j1) % mod == 0,
        '(dpp * rho[0] - unit * pow(3, kp + k, mod) * j1) % mod == 0',
    )
    require(
        (rho[0] % mod == 0) == (j0 == j1 == 0), '(rho[0] % mod == 0) == (j0 == j1 == 0)'
    )
    erased = [sum(row) for row in coefficients]
    fake = sum((c * pow(omega, r, mod) for r, c in enumerate(erased))) % mod
    fake_raw = pow(omega, low, mod) * fake % mod
    return dict(
        word=w,
        K=K,
        A=A,
        g=g,
        k=k,
        a=a,
        D=D,
        tau=tau,
        omega=omega,
        dp=dp,
        dpp=dpp,
        dp_gcd=gcd(dp, D),
        J0=j0,
        J1=j1,
        rho0=rho[0],
        phase_erasure_wrong=fake_raw != raw,
        coefficient_cells=sum((bool(c) for row in coefficients for c in row)),
    )
