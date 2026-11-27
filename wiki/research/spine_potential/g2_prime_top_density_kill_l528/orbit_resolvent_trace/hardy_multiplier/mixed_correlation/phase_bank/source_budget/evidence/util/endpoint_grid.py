"""Full-source endpoint comparison and exact dyadic alias tests.

Rational variational costs are recomputed in the same original trial space
before and after shifting the orbit.  Every original source and terminal is
checked.  Dyadic tests use modular integer counts, not numerical quadrature.
"""

from budget_paths import ROOT
from budget_paths import require
from collections import Counter
from math import isqrt
import importlib.util
from flint import ctx, fmpq
from phase_orbits import complete, orbit, full_pd
from phase_windows import basis, optimize
from retained_bank import current_features, independent_extension, matrix, solve
from grouped_filters import autocorrelation

ctx.threads = 1


def endpoint(n, N, r, a=3, c=1, completed=True):
    xs = orbit(n, N + 1, a, c)
    if completed:
        tail, K, p = complete(n, a, c)
        full = orbit(n, max(N + 1, len(tail)), a, c)
        starts = full_pd(full, K, p, 3 if c == -1 else 2)
        ds = basis(xs[:N], starts, r)
    else:
        ds = [(0, 0)] + [(h, xs[h] - xs[0]) for h in range(1, min(N, 5))]
        ds += [(-h, -d) for h, d in ds[1:]]
    lam = fmpq(1, 4**r)
    G, q, b = optimize(xs[:-1], ds, lam)
    Gs, qs, bs = optimize(xs[1:], ds, lam)
    bound = 2 * fmpq(1, 2**r) + 4 * lam
    difference = abs(bs - b)
    require(
        difference <= bound and difference <= 1,
        "endpoint_grid: difference <= bound and difference <= 1",
    )
    for mat, vec, loss in [(G, q, b), (Gs, qs, bs)]:
        energy = (vec.transpose() * mat * vec)[0, 0]
        require(
            energy == 1 - loss and 0 < energy <= 1,
            "endpoint_grid: energy == 1 - loss and 0 < energy <= 1",
        )
    return dict(
        n=n,
        N=N,
        r=r,
        a=a,
        c=c,
        source=xs[0],
        terminal=xs[-1],
        dimension=len(ds),
        original=str(b),
        successor=str(bs),
        difference=str(difference),
        bound=str(min(bound, fmpq(1))),
    )


def alias_count(xs, H, q):
    N = len(xs)
    Q = 1 << q
    repeated = mod_repeated = energy = mod_energy = 0
    for h in range(1, min(H, N - 1) + 1):
        ac = Counter((xs[t + h] - xs[t] for t in range(N - h)))
        mc = Counter(((xs[t + h] - xs[t]) % Q for t in range(N - h)))
        repeated += sum((m * (m - 1) // 2 for m in ac.values()))
        mod_repeated += sum((m * (m - 1) // 2 for m in mc.values()))
        energy += sum((m * m for m in ac.values() if m >= 2))
        mod_energy += sum((m * m for m in mc.values() if m >= 2))
    span = max(xs) - min(xs)
    if 2 * span < Q:
        require(
            repeated == mod_repeated and energy == mod_energy,
            "endpoint_grid: repeated == mod_repeated and energy == mod_energy",
        )
    return dict(
        N=N,
        H=H,
        q=q,
        span=span,
        continuous_pairs=repeated,
        modular_pairs=mod_repeated,
        continuous_energy=energy,
        modular_energy=mod_energy,
        pair_no_alias=2 * span < Q,
        degree_one_gram_no_alias=3 * span < Q,
    )


def gram_noalias(xs, ds, lam, q):
    N = len(xs)
    Q = 1 << q
    ac = Counter(((j - i, xs[j] - xs[i]) for i in range(N) for j in range(N)))
    mc = Counter(((j - i, (xs[j] - xs[i]) % Q) for i in range(N) for j in range(N)))
    same = True
    for u in ds:
        for v in ds:
            h = u[0] - v[0]
            d = u[1] - v[1]
            if ac[h, d] != mc[h, d % Q]:
                same = False
    width = max((d for _, d in ds)) - min((d for _, d in ds))
    span = max(xs) - min(xs)
    if span + width < Q:
        require(same, "endpoint_grid: same")
    return dict(
        q=q,
        dimension=len(ds),
        original_span=span,
        trial_span=width,
        certified_no_alias=span + width < Q,
        gram_equal=same,
    )


def retained_endpoint(n, a=3, c=1):
    tail, K, p = complete(n, a, c)
    xs = orbit(n, max(130, len(tail)), a, c)
    starts = full_pd(xs, K, p, 3 if c == -1 else 2)
    rows = []
    for r in range(5):
        bank = [{(0, 0): 1}]
        lam = fmpq(1, 4**r)
        bound = 2 * fmpq(1, 2**r) + 4 * lam
        for N in [4, 8, 16, 32, 64, 128]:
            features, ac, ds = current_features(xs[:N], starts, r)
            bank = independent_extension(bank, features)
            width = max((h for f in bank for h, d in f)) - min(
                (h for f in bank for h, d in f)
            )
            successor_ac = autocorrelation(xs[1 : N + 1], width)
            G = matrix(bank, ac, lam)
            Gs = matrix(bank, successor_ac, lam)
            q, b = solve(G)
            qs, bs = solve(Gs)
            original_trial = 1 - 2 * qs[0, 0] + (qs.transpose() * G * qs)[0, 0]
            require(
                b <= original_trial <= bs + bound,
                "endpoint_grid: b <= original_trial <= bs + bound",
            )
            require(
                min(original_trial, fmpq(1)) <= bs + min(bound, fmpq(1)),
                "endpoint_grid: min(original_trial, fmpq(1)) <= bs + min(bound, fmpq(1))",
            )
            require(
                abs(bs - b) <= min(bound, fmpq(1)),
                "endpoint_grid: abs(bs - b) <= min(bound, fmpq(1))",
            )
            rows.append(
                dict(
                    n=n,
                    a=a,
                    c=c,
                    N=N,
                    r=r,
                    dimension=len(bank),
                    original=str(b),
                    successor=str(bs),
                    original_trial=str(original_trial),
                    bound=str(min(bound, fmpq(1))),
                )
            )
    return rows


def run():
    out = dict(endpoints=[], retained_endpoints=[], aliases=[], grams=[])
    cases = [
        (1, 3, 1, True),
        (16, 3, 1, True),
        (27, 3, 1, True),
        (2**32, 3, 1, True),
        ((4**16 - 1) // 3, 3, 1, True),
        (5, 3, -1, True),
        (13, 5, 1, True),
        (7, 5, 1, False),
    ]
    for n, a, c, done in cases:
        for N in [8, 16, 32, 64]:
            for r in [0, 1, 2, 4, 6]:
                out["endpoints"].append(endpoint(n, N, r, a, c, done))
    for n, a, c in [(1, 3, 1), (16, 3, 1), (27, 3, 1), (5, 3, -1), (13, 5, 1)]:
        out["retained_endpoints"] += retained_endpoint(n, a, c)
    sources = [
        ("cycle", orbit(1, 128)),
        ("source27", orbit(27, 128)),
        ("glide", orbit(2081751768559, 512)),
        ("power", orbit(2**64, 128)),
        ("odd_completion", orbit((4**32 - 1) // 3, 128)),
        ("quinary7", orbit(7, 128, 5, 1)),
        ("quadratic", [4 * (t + 5) ** 2 + 1 for t in range(128)]),
    ]
    path = (
        ROOT
        / "wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/util/source_mass_controls.py"
    )
    spec = importlib.util.spec_from_file_location("grid_formal_controls", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for family in ["L4901_k1", "L4901_k2", "L4902"]:
        bits = []
        j = 0
        while len(bits) < 128:
            bits += module.stage(j, family)["word"]
            j += 1
        sources.append((family, [2 - b for b in bits[:128]]))
    for label, xs in sources:
        for N in [64, 128, 512] if label == "glide" else [16, 64, 128]:
            prefix = xs[:N]
            H = max(1, isqrt(N))
            for q in sorted({max(1, (N - 1).bit_length()), N}):
                row = alias_count(prefix, H, q)
                row["source"] = label
                out["aliases"].append(row)
        prefix = xs[:16]
        ds = [(0, 0)] + [(h, prefix[h] - prefix[0]) for h in range(1, 8)]
        ds += [(-h, -d) for h, d in ds[1:]]
        for q in [4, 16, 128]:
            row = gram_noalias(prefix, ds, fmpq(1, 16), q)
            row["source"] = label
            out["grams"].append(row)
    out["endpoint_scale_sum_bound"] = "10/3"
    out["nonorbit_forcing"] = []
    bad_sources = [
        ("quadratic", [4 * (t + 5) ** 2 + 1 for t in range(8)]),
        ("doubling", [2**t for t in range(8)]),
        ("formal_marking", [1, 1, 1, 2, 1, 1, 2, 1]),
    ]
    bad_sources += [
        (label, xs[:8]) for label, xs in sources if label.startswith("L490")
    ]
    for label, xs in bad_sources:
        bad = [
            t
            for t in range(len(xs) - 1)
            if xs[t + 1] != (xs[t] // 2 if xs[t] % 2 == 0 else (3 * xs[t] + 1) // 2)
        ]
        square = 2 + 2 * len(bad)
        require(square > 4, "endpoint_grid: square > 4")
        out["nonorbit_forcing"].append(
            dict(
                control=label,
                states=xs,
                internal_forcing_failures=bad,
                endpoint_difference_norm_squared=square,
                conclusion="The monomial endpoint bound |F_N-s L F_N|<=2 is impossible",
            )
        )
    return out
