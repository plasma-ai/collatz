"""Checks for the low-degree theorem, automatic identities, and calibration."""

from checks import require
import json
from math import log2
from repairs import OUT, Q, fmpq_mat, primitive, residue, val2


def vp(n, p):
    n = abs(int(n))
    require(n, "n")
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def rectangular_formula():
    from repairs import make_tape

    rows = json.loads((OUT / "rectangular.json").read_text())
    for row in rows:
        a, N, c, j, D = (row[k] for k in ["anchor", "N", "c", "j", "D"])
        ds, pre = make_tape("tm", a)
        e = lambda k: sum(ds[a + 1 : a + k + 1]) - k * D
        target = D * (N - j) + e(N - j)
        require(vp(row["U"], 3) == target, "vp(row['U'], 3) == target")
        require(vp(row["V"], 3) == 0, "vp(row['V'], 3) == 0")
        require(row["prefix_content"] == "1", "row['prefix_content'] == '1'")
        require(
            vp(row["A"], 3) == pre[2] - a + D + target,
            "vp(row['A'], 3) == pre[2] - a + D + target",
        )
        if j == c:
            K = pre[2] + D + (N + c + 1) * (D + 1) + (c + 1) * e(N + 1) - c * e(N)
            L = pre[2] - a + D + D * (N - c) + e(N - c)
            require(K == row["prec"], "K == row['prec']")
            require(
                row["surplus"] <= K - log2(3) * L + 1e-08,
                "row['surplus'] <= K - log2(3) * L + 1e-08",
            )
            m = a + N - c
            coarse = -(log2(3) - 1) * m * m / 2 + (4 * c + 3) * (a + N) + 11 * c + 7
            require(
                row["surplus"] <= coarse + 1e-08, "row['surplus'] <= coarse + 1e-08"
            )
    print("rectangular exact three-adic and prefix identities:", len(rows), flush=True)


def guard_counterexample():
    for P in range(3, 14):
        mod = 1 << P
        alpha = pow(3, -1, mod)
        require((3 * alpha - 1) % mod == 0, "(3 * alpha - 1) % mod == 0")
        require(
            not any(
                (
                    (A * alpha + B) % mod == 0 and A % 3 == 0 and (B % 3 != 0)
                    for A in range(-2, 3)
                    for B in range(-2, 3)
                )
            ),
            "not any(((A * alpha + B) % mod == 0 and A % 3 == 0 and (B % 3 != 0) for A in range(-2, 3) for B in range(-2, 3)))",
        )
    print("guarded rational zero: alpha=1/3, mu=3 for every tested P>=3", flush=True)
    require(1 * -7 + 7 == 0, "1 * -7 + 7 == 0")
    require(1 * -7 - 7 != 0, "1 * -7 - 7 != 0")


def tm_identities():
    bit = lambda n: n.bit_count() % 2
    ds = [4]
    for n in range(1600):
        ds.append(ds[-1] + 1 + bit(n))
    e = [0]
    for n in range(1, 1601):
        e.append(e[-1] + ds[n] - 4)
    for n in range(400):
        require(e[4 * n] == 12 * n * n + 3 * n, "e[4 * n] == 12 * n * n + 3 * n")
        require(
            e[4 * n + 1] == 12 * n * n + 9 * n + 1 + bit(n),
            "e[4 * n + 1] == 12 * n * n + 9 * n + 1 + bit(n)",
        )
        require(
            e[4 * n + 2] == 12 * n * n + 15 * n + 4 + bit(n),
            "e[4 * n + 2] == 12 * n * n + 15 * n + 4 + bit(n)",
        )
        require(
            e[4 * n + 3] == 12 * n * n + 21 * n + 9,
            "e[4 * n + 3] == 12 * n * n + 21 * n + 9",
        )
        require(ds[2 * n] == 4 + 3 * n, "ds[2 * n] == 4 + 3 * n")
        require(
            ds[2 * n + 1] == 5 + 3 * n + bit(n), "ds[2 * n + 1] == 5 + 3 * n + bit(n)"
        )
    for sign in [1, -1]:
        direct = {(n * n, n): 1 if sign == 1 else (-1) ** bit(n) for n in range(128)}
        rhs = {}
        for n in range(64):
            s = 1 if sign == 1 else (-1) ** bit(n)
            rhs[4 * n * n, 2 * n] = s
            rhs[4 * n * n + 4 * n + 1, 2 * n + 1] = sign * s
        require(direct == rhs, "direct == rhs")
    counts = []
    for h in range(1, 9):
        phases = {(3 + 2 * j * (1 << 0), 1 << h) for j in range(1 << h)}
        require(len(phases) == 1 << h, "len(phases) == 1 << h")
        counts.append(len(phases))
    q = Q(2, 3)
    z = 2 * q**4
    mod = 1 << 10000
    F = (
        sum(
            (
                residue(q ** e[k] * z**k, mod)
                for k in range(1601)
                if e[k] + 5 * k < 10000
            )
        )
        % mod
    )
    X = q**12

    def series(Y, twisted):
        out = 0
        for n in range(100):
            out += ((-1) ** bit(n) if twisted else 1) * residue(
                X ** (n * n) * Y**n, mod
            )
        return out % mod

    out = series(q**3 * z**4, False) + residue(q**9 * z**3, mod) * series(
        q**21 * z**4, False
    )
    for c, Y in [(q * z, q**9 * z**4), (q**4 * z * z, q**15 * z**4)]:
        out += residue(c * (1 + q) / 2, mod) * series(Y, False)
        out += residue(c * (1 - q) / 2, mod) * series(Y, True)
    require(out % mod == F, "out % mod == F")
    print(
        "TM exact depths/exponents: 1600; four-section source identity: 10000 bits",
        flush=True,
    )
    print("two-branch phase counts:", counts, flush=True)


def single_orbit():
    mod = 1 << 30000
    rows = []
    for a, c in [(1, 0), (1, 1), (2, 0), (2, 1), (4, 0), (4, 1)]:
        q = Q(2 ** (a + c), 3**a)
        f = [q ** (k * k) for k in range(100)]
        F = (
            sum(
                (
                    residue(q ** (k * k), mod)
                    for k in range(200)
                    if (a + c) * k * k < 30000
                )
            )
            % mod
        )
        now = []
        for n in [4, 8, 12, 16, 18]:
            matrix = fmpq_mat(
                [[f[k - j] for j in range(1, n + 1)] for k in range(n + 1, 2 * n + 1)]
            )
            rhs = fmpq_mat([[-f[k]] for k in range(n + 1, 2 * n + 1)])
            sol = matrix.solve(rhs)
            b = [Q(1)] + [sol[i, 0] for i in range(n)]
            U = sum(b)
            V = -sum((b[j] * sum(f[: n - j + 1]) for j in range(n + 1)))
            u, v, den, g = primitive(U, V)
            value = (u * F + v) % mod
            require(value, "value")
            nu = val2(value)
            h = log2(abs(u) + abs(v))
            row = dict(
                a=a,
                c=c,
                n=n,
                prec=nu,
                height=h,
                surplus=nu - h,
                A=str(u),
                B=str(v),
                denominator=str(den),
                content=str(g),
            )
            now.append(row)
        rows += now
        print(
            "single orbit",
            a,
            c,
            [(r["n"], round(r["surplus"], 2)) for r in now],
            flush=True,
        )
    (OUT / "single_orbit.json").write_text(json.dumps(rows))


if __name__ == "__main__":
    rectangular_formula()
    guard_counterexample()
    tm_identities()
    single_orbit()
