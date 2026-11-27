"""Binary signed quadratic form and realized relaxed phase counterexamples."""

from collections import Counter, defaultdict

from . import cylinders as arithmetic
from .cylinders import require
from .matching import matching_count


def build(band_sets, k):
    modulus = 2**k
    groups = []
    fibres = defaultdict(list)
    for band, F, P in band_sets:
        fc = Counter(a % modulus for a in F)
        fd = Counter()
        for a in F:
            fd[a % modulus] += 1 - 2 * (a // modulus & 1)
        pc = Counter(p % modulus for p in P)
        pd = Counter()
        for p in P:
            pd[p % modulus] += 1 - 2 * (p // modulus & 1)
        for v, p in sorted(pc.items()):
            index = len(groups)
            groups.append({"band": band, "v": v, "p": p, "delta": pd[v]})
            for u, f in fc.items():
                r = (u - v) % modulus
                eta = 1 if u >= v else -1
                fibres[r].append((index, f, p, eta * fd[u]))
    H = defaultdict(int)
    pure = pair = triple = 0
    total_mu = 0
    for components in fibres.values():
        N = sum((f * p for _, f, p, _ in components))
        S = sum((d * groups[i]["delta"] for i, f, p, d in components))
        ktt = kst = kstt = 0
        nr = c2r = c3r = 0
        for i, f, p, d in components:
            delta = groups[i]["delta"]
            signed = d * delta
            ss2 = (d * d - f) * (delta * delta - p)
            su2 = signed * (f - 1) * (p - 1)
            ss3 = (f - 2) * (p - 2) * ss2
            n = f * p
            ktt += ss2 - signed * signed
            kst += su2 - n * signed
            kstt += ss3 - n * ss2 - 2 * signed * su2 + 2 * n * signed * signed
            nr += n
            c2r -= n * (f + p - 1)
            c3r += 2 * n * (f * f + p * p + 3 * f * p - 3 * f - 3 * p + 2)
            H[i, i] += (d * d - f) * (N - 2 * (f + p - 2))
        total_mu += nr**3 + 3 * nr * c2r + c3r
        pure += N * S * S
        pair += N * ktt + 2 * S * kst
        triple += kstt
        for a, (i, f, p, d) in enumerate(components):
            for j, g, q, e in components[a + 1 :]:
                require(i != j, "Exact obligation: i != j")
                H[min(i, j), max(i, j)] += d * e * (N - (f + p - 1) - (g + q - 1))
    diagonal = sum((H[i, i] * group["p"] for i, group in enumerate(groups)))
    actual = [g["delta"] for g in groups]

    def quadratic(vector):
        return (
            sum(
                (
                    h * vector[i] * vector[j] * (1 if i == j else 2)
                    for (i, j), h in H.items()
                )
            )
            - diagonal
        )

    W = quadratic(actual)
    require(W == pure + pair + triple, "Exact obligation: W == pure + pair + triple")
    simple = [(F, P) for _, F, P in band_sets]
    mu = matching_count(simple, k)[0]
    nxt = matching_count(simple, k + 1)[0]
    require(
        total_mu == mu and 4 * nxt == mu + 3 * W,
        "Exact obligation: total_mu == mu and 4 * nxt == mu + 3 * W",
    )
    return (
        groups,
        H,
        diagonal,
        quadratic,
        {
            "mu": mu,
            "next": nxt,
            "W": W,
            "nS2": pure,
            "quadratic_cumulants": pair,
            "cubic_cumulants": triple,
            "groups": len(groups),
            "matrix_entries": len(H),
        },
    )


def optimize(groups, H, diagonal, quadratic, k, actual_magnitude=False):
    free = []
    fixed = [g["delta"] for g in groups]
    extent = [abs(g["delta"]) if actual_magnitude else g["p"] for g in groups]
    for i, g in enumerate(groups):
        free.append(g["band"] >= k + 3 and g["p"] <= 2 ** (g["band"] - k - 3))
    neighbours = [[] for _ in groups]
    for (i, j), h in H.items():
        if i != j:
            neighbours[i].append((j, h))
            neighbours[j].append((i, h))
    best = None
    for trial in range(4):
        vector = [
            extent[i] * (1 if (i * 17 + trial * 11) % 7 < 4 else -1)
            if free[i]
            else fixed[i]
            for i, g in enumerate(groups)
        ]
        if trial == 0:
            vector = [extent[i] if free[i] else fixed[i] for i, g in enumerate(groups)]
        for _ in range(30):
            changed = False
            for i, g in enumerate(groups):
                if not free[i]:
                    continue
                field = sum((h * vector[j] for j, h in neighbours[i]))
                candidate = extent[i] * (1 if field >= 0 else -1)
                if candidate != vector[i]:
                    vector[i] = candidate
                    changed = True
            if not changed:
                break
        value = quadratic(vector)
        if best is None or value > best[0]:
            best = (value, vector)
    out = defaultdict(list)
    for i, g in enumerate(groups):
        b, v, p = (g["band"], g["v"], g["p"])
        low, high = (2 ** (b - 2), 2 ** (b - 1))
        n0 = (p + best[1][i]) // 2
        require(
            0 <= n0 <= p and (p + best[1][i]) % 2 == 0,
            "Exact obligation: 0 <= n0 <= p and (p + best[1][i]) % 2 == 0",
        )
        for bit, number in ((0, n0), (1, p - n0)):
            residue = v + 2**k * bit
            modulus = 2 ** (k + 1)
            first = residue + (low - residue + modulus - 1) // modulus * modulus
            for j in range(number):
                q = first + j * modulus
                require(low <= q < high, "Exact obligation: low <= q < high")
                out[b].append(q)
    require(
        all(len(set(ps)) == len(ps) for ps in out.values()),
        "Exact obligation: all((len(set(ps)) == len(ps) for ps in out.values()))",
    )
    return ({"W": best[0], "free_groups": sum(free)}, out)


def run():
    all_bands = []
    for b in range(3, 41):
        F, _ = arithmetic.future_set(b)
        P, _, _ = arithmetic.past_set(b)
        all_bands.append((b, sorted(a // 4 for a in F), sorted(p // 4 for p in P)))
    output = []
    for B, k in ((32, 4), (32, 8), (40, 4), (40, 8), (40, 12), (40, 15)):
        bands = [row for row in all_bands if row[0] <= B]
        groups, H, diagonal, quadratic, result = build(bands, k)
        result.update(B=B, k=k)
        worst, altered = optimize(groups, H, diagonal, quadratic, k)
        modified = [(F, altered[b]) for b, F, P in bands]
        modified_mu = matching_count(modified, k)[0]
        modified_next = matching_count(modified, k + 1)[0]
        require(
            modified_mu == result["mu"], "Exact obligation: modified_mu == result['mu']"
        )
        require(
            4 * modified_next == modified_mu + 3 * worst["W"],
            "Exact obligation: 4 * modified_next == modified_mu + 3 * worst['W']",
        )
        failures = []
        for b, values in altered.items():
            K = arithmetic.targets(b)[1]
            for p in values:
                require(
                    arithmetic.valuation(4 * p) in (2, 3),
                    "Exact obligation: arithmetic.valuation(4 * p) in (2, 3)",
                )
                if not arithmetic.direct_past(4 * p, K) and len(failures) < 4:
                    failures.append([b, 4 * p, K])
        result["adversarial"] = worst
        result["relaxed_past_guard_failures"] = failures
        result["relaxed_defect16"] = 16 * worst["W"] - result["mu"]
        phases, flipped = optimize(
            groups, H, diagonal, quadratic, k, actual_magnitude=True
        )
        phase_sets = [(F, flipped[b]) for b, F, P in bands]
        phase_mu = matching_count(phase_sets, k)[0]
        phase_next = matching_count(phase_sets, k + 1)[0]
        require(phase_mu == result["mu"], "Exact obligation: phase_mu == result['mu']")
        require(
            4 * phase_next == phase_mu + 3 * phases["W"],
            "Exact obligation: 4 * phase_next == phase_mu + 3 * phases['W']",
        )
        phase_failures = []
        for b, values in flipped.items():
            K = arithmetic.targets(b)[1]
            for p in values:
                require(
                    arithmetic.valuation(4 * p) in (2, 3),
                    "Exact obligation: arithmetic.valuation(4 * p) in (2, 3)",
                )
                if not arithmetic.direct_past(4 * p, K) and len(phase_failures) < 4:
                    phase_failures.append([b, 4 * p, K])
        result["same_magnitudes"] = phases
        result["same_magnitudes_defect16"] = 16 * phases["W"] - result["mu"]
        result["same_magnitudes_past_guard_failures"] = phase_failures
        output.append(result)
    return output
