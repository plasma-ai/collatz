"""Integer Laurent moments with all time and spatial coordinates retained."""

from collections import Counter
from common import T


def mul(P, R):
    out = Counter()
    for (i, x), c in P.items():
        for (j, y), d in R.items():
            out[i + j, x + y] += c * d
    return +out


def abs_square(P):
    out = Counter()
    for (i, x), c in P.items():
        for (j, y), d in P.items():
            out[i - j, x - y] += c * d
    return +out


def grouped_density(ys, labels):
    ans = Counter()
    for label in set(labels):
        P = Counter({(t, y): 1 for t, y in enumerate(ys) if labels[t] == label})
        ans.update(abs_square(P))
    return ans


def moments(D, degree):
    power = Counter({(0, 0): 1})
    out = [1]
    for _ in range(degree):
        power = mul(power, D)
        out.append(power[0, 0])
    return out


def joint_moment_test(n, N, degree=4):
    xs = [n]
    for _ in range(N):
        xs.append(T(xs[-1]))
    parity = [x % 2 for x in xs[:N]]
    densities = {
        'YF': grouped_density(xs[:N], [0] * N),
        'ZF': grouped_density(xs[:N], parity),
        'ZQ': grouped_density(xs[1:], parity),
        'U': grouped_density(xs[1:], [x % 3 for x in xs[1:]]),
        'YQ': grouped_density(xs[1:], [0] * N),
    }
    mm = {k: moments(D, degree) for k, D in densities.items()}
    rows = []
    for k in range(1, degree + 1):
        sign = (-1) ** (k + 1)
        delta = sign * (mm['ZQ'][k] - mm['ZF'][k])
        psi = sign * (mm['U'][k] - mm['ZQ'][k])
        negative_D3 = sign * (mm['YQ'][k] - mm['U'][k])
        D2 = sign * (mm['ZF'][k] - mm['YF'][k])
        total = delta + psi + negative_D3 + D2
        endpoint = sign * (mm['YQ'][k] - mm['YF'][k])
        if total != endpoint:
            raise AssertionError((k, total, endpoint))
        rows.append(
            dict(
                order=k,
                delta=delta,
                psi=psi,
                negative_D3=negative_D3,
                D2=D2,
                total=total,
                endpoint=endpoint,
            )
        )
    return dict(n=n, N=N, moments=mm, joint=rows)
