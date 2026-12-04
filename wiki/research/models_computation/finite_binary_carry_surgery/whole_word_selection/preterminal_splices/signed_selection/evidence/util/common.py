"""Exact affine word data, native trajectories and complete signed splice checks."""

from fractions import Fraction as F


def step(x, d=1, a=3):
    return (a * x + d) // 2 if x % 2 else x // 2


def data(w, a=3):
    A, S, Q = (1, 0, 1)
    for b in w:
        if b == "1":
            A, S, Q = (a * A, a * S + Q, 2 * Q)
        else:
            Q = 2 * Q
    return (A, S, Q)


def cycle(x, d=1, a=3, cap=10**6):
    out = [x]
    seen = {x}
    y = step(x, d, a)
    while y != x:
        require(y not in seen, "input does not lie on the claimed cycle")
        require(y > 0, "positive native cycle")
        out.append(y)
        seen.add(y)
        y = step(y, d, a)
        if len(out) > cap:
            raise ValueError("no cycle")
    return out


def word(c):
    return "".join((str(t % 2) for t in c))


def phases(w, d=1, a=3):
    A, S, Q = data(w, a)
    z = F(d * S, Q - A)
    out = [z]
    for b in w[:-1]:
        z = (a * z + d) / 2 if b == "1" else z / 2
        out.append(z)
    return out


def splice(d, src, ell, U, y=None, a=3):
    """src: source cycle list starting at n; P=w[:ell], R=w[ell:]."""
    w = word(src)
    n = src[0]
    m = src[ell]
    R = w[ell:]
    ar, sr, qr = data(R, a)
    A, S, Q = data(U, a)
    require(qr * n == ar * m + d * sr, "qr * n == ar * m + d * sr")
    Delta = qr * Q - ar * A
    J = Q * m - A * n - d * S
    At, St, Qt = data(U + R, a)
    require(Delta == Qt - At, "Delta == Qt - At")
    require(Delta * n - ar * J == d * St, "Delta * n - ar * J == d * St")
    M = max(src)
    rec = dict(
        d=d, n=n, m=m, U=U, R=R, Delta=Delta, J=J, intrinsic_D=Qt - At, dS=d * St
    )
    lo, hi = (None, None)
    pref = ""
    for j in range(len(U)):
        Aj, Sj, Qj = data(U[:j], a)
        C = F(Aj * n + d * Sj, Qj)
        B = F(Aj * ar, Qj)
        lo = max(lo, (C - M) / B) if lo is not None else (C - M) / B
        hi = min(hi, C / B) if hi is not None else C / B
    for j in range(len(R)):
        Aj, Sj, Qj = data(R[:j], a)
        C = F(Aj * m + d * Sj, Qj)
        B = F(Aj * qr, Qj)
        lo = max(lo, (C - M) / B)
        hi = min(hi, C / B)
    rec["interval"] = (lo, hi)
    if J % Delta == 0:
        h = J // Delta
        Z = n - ar * h
        tgt = phases(U + R, d, a)
        require(
            tgt[0] == Z and all((v.denominator == 1 for v in tgt)),
            "tgt[0] == Z and all((v.denominator == 1 for v in tgt))",
        )
        rec.update(
            h=h,
            Z=Z,
            target=[int(v) for v in tgt],
            tmax=int(max(tgt)),
            smax=M,
            in_interval=lo < h < hi,
        )
        values = rec["target"]
        require(word(values) == U + R, "every native target parity")
        require(
            all(
                step(v, d, a) == values[(i + 1) % len(values)]
                for i, v in enumerate(values)
            ),
            "every native target edge and closure",
        )
    if y is not None:
        cc = F(A * y + d * S, Q)
        require(cc.denominator == 1, "cc.denominator == 1")
        c = int(cc)
        E = qr * (n - y) - ar * (m - c)
        require(Q * E == Delta * (n - y) - ar * J, "Q * E == Delta * (n - y) - ar * J")
        rec.update(y=y, c=c, E=E, E_div=E % Delta == 0)
        if "Z" in rec:
            require(
                Q * (E // Delta) == rec["Z"] - y, "Q * (E // Delta) == rec['Z'] - y"
            )
            rec["t"] = E // Delta
    return rec


def canonical_seed(U, d=1, a=3):
    """L9605: least t>=L, 2^t = dS mod a^k, 2^t > a^k + dS."""
    A, S, Q = data(U, a)
    L = len(U)
    mod = A
    t = L
    while True:
        if (pow(2, t, mod) - d * S) % mod == 0 and 2**t > A + d * S:
            y = (2**t - d * S) // A
            return (t, y, 2 ** (t - L))
        t += 1


def require(condition, label="required mathematical check"):
    if not condition:
        raise ValueError(label)
