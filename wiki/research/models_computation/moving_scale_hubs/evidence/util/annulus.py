"""Exact annular chain energy and complete post-dip transport."""

from collections import Counter, defaultdict

from fractions import Fraction

from .graph import boundary_graph, step
from .selected import child, mantissa, require


def integer_log(n, q):
    k = 0
    while q ** (k + 1) <= n:
        k += 1
    return k


def check(A, q=3, c=1):
    D, H = A // 2, 2 * A
    labels, dist = boundary_graph(D, H, q, c)
    odd = list(range(D + 1, H, 2))
    N = len(odd)
    k = integer_log(N, q)
    inv = {}
    outgoing = {}
    for n in odd:
        v = step(n, q, c)
        while D <= v < H and v % 2 == 0:
            v = step(v, q, c)
        outgoing[n] = v
        if D <= v < H:
            if v in inv:
                raise ValueError(("multiple odd predecessors", A, q, c, v, n, inv[v]))
            inv[v] = n
    core = 0
    for n in odd:
        v = n
        for _ in range(k):
            v = inv.get(v)
            if v is None:
                break
        else:
            core += 1
    residue_bound_numer = 2**k * (N + q**k)
    if core * q**k > residue_bound_numer:
        raise ValueError(("residue bound", A, q, c, core))
    all_counts = Counter(labels[n] for n in odd)
    all_energy = sum(w * w for w in all_counts.values())
    combinatorial_bound = 2 * k * N + core * core
    if all_energy > combinatorial_bound:
        raise ValueError(
            ("chain-square bound", A, q, c, all_energy, combinatorial_bound)
        )
    row = dict(
        A=A,
        map=[q, c],
        odd_vertices=N,
        k=k,
        inverse_core=core,
        all_annulus_energy=all_energy,
        chain_bound=combinatorial_bound,
    )
    if (q, c) != (3, 1):
        return row
    starts = [n for n in range(A + 1, H, 4) if 3 * n < 4 * A - 1]
    weights = Counter(labels[n] for n in starts if labels[n] > 0)
    full, _ = boundary_graph(1, H, q, c)
    routed = Counter()
    diag = 0
    for b, w in weights.items():
        a = b if b >= H else full[b]
        if a >= H:
            routed[a] += w
            diag += w * w
    direct = Counter(full[n] for n in starts if full[n] >= H)
    if routed != direct:
        raise ValueError(("post-dip routing", A))
    U = sum(w * w for w in direct.values())
    annular_energy = sum(w * w for w in weights.values())
    if diag > annular_energy or annular_energy > all_energy or diag > U:
        raise ValueError(("energy comparison", A))
    row.update(
        sources=len(starts),
        annular_energy=annular_energy,
        surviving_diagonal=diag,
        cross_entrance=U - diag,
        U=U,
        direct_upper_mass=sum(w for b, w in weights.items() if b >= H),
        first_dip_mass=sum(w for b, w in weights.items() if b < D),
        annulus_cycles=len(starts) - sum(weights.values()),
    )
    support = Counter(full[b] for b in weights if b < D and full[b] >= H)
    row["supported_low_operator_square"] = max(support.values(), default=0)
    moments = defaultdict(lambda: [0, 0])
    for b, w in weights.items():
        a = b if b >= H else full[b]
        if a >= H:
            moments[a][0] += 1
            moments[a][1] += w * w
    energy_by_size = Counter()
    for g, d in moments.values():
        energy_by_size[g] += d
    tail_energy = 0
    tail_sup = 0
    for g in sorted(energy_by_size, reverse=True):
        tail_energy += energy_by_size[g]
        tail_sup = max(tail_sup, g * tail_energy)
    cauchy_budget = sum(g * d for g, d in moments.values())
    require(U <= cauchy_budget, "actual-cohort Cauchy bound")
    require(tail_sup <= cauchy_budget, "weighted entrance-tail budget")
    row["tail_sup"] = tail_sup
    row["cauchy_budget"] = cauchy_budget
    row["tail_within_annular_budget"] = (
        tail_sup * q ** (2 * k) <= 2 * k * N * q ** (2 * k) + residue_bound_numer**2
    )
    if A <= 128:
        groups = {}
        for b in sorted(weights):
            a = b if b >= H else full[b]
            if a >= H:
                groups.setdefault(a, []).append([b, weights[b]])
        row["surviving_entrance_groups"] = groups
    return row


def mersenne_checks():
    """Check explicit positive support and finite excursions, not the floor."""
    cases = 0
    outputs = 0
    for t in [200, 240, 300, 400]:
        peak = 3**t - 1
        A = 1 << ((peak // 4).bit_length() - 1)
        D = A // 2
        b = 3 * 2 ** (t - 1) - 1
        require(b % 3 == 2 and 4 * A <= peak < 8 * A, "Mersenne dyadic height")
        x = 2**t - 1
        for j in range(t + 1):
            require(x == 3**j * 2 ** (t - j) - 1, "Mersenne finite path")
            if j < t:
                require(x % 2 == 1, "Mersenne odd prefix")
                x = step(x, 3, 1)
        require((D - 1) // 2**40 >= 64 * b, "box floor domain")

        # Twelve distinct ordinary fertile predecessors with explicit paths
        # to b. The general boxed-floor cardinality is proved in L5400 and
        # is not inferred from these sample inputs.
        roots = [(b, [])]
        w = b
        return_codes = []
        for _ in range(11):
            w, s = child(w)
            return_codes = [s] + return_codes
            roots.append((w, return_codes.copy()))
        chosen_by_height = {A: set(), 2 * A: set()}
        for w, root_codes in roots:
            require(2**40 * w < D, "sample root fits the construction box")
            v, s = child(w)
            codes = [s]
            choices = [
                j
                for j in range(5)
                if Fraction(25, 16) <= mantissa(v, 3**j) <= Fraction(31, 16)
            ]
            require(bool(choices), "sample phase cover")
            for _ in range(choices[0]):
                v, s = child(v)
                codes = [s] + codes
            y = v
            while 2 * y < D:
                y *= 2
            require(3 * A <= 8 * y and 64 * y <= 31 * A, "supported entrance band")
            h, z = (A, y) if y % 3 == 2 else (2 * A, 2 * y)
            require(z % 3 == 2, "supported entrance residue")
            n = (8 * z - 1) // 3
            require(n >= h and n % 4 == 1 and 3 * n < 4 * h - 1, "new selected start")
            actual = [n]
            for _ in range(3):
                actual.append(step(actual[-1], 3, 1))
            require(actual == [n, 4 * z, 2 * z, z], "three-step first dip")
            require(
                all(h // 2 <= a < 2 * h for a in actual[:-1]) and z < h // 2,
                "exact first lower boundary",
            )
            x = z
            while x != v:
                require(x % 2 == 0 and x < h // 2, "top halves to output")
                x //= 2
            for s in codes + root_codes:
                for _ in range(s):
                    x = step(x, 3, 1)
                    require(x < D, "boxed return path")
            require(x == b, "supported entrance reaches Mersenne root")
            for _ in range(t):
                if x >= 2 * h:
                    break
                x = step(x, 3, 1)
            require(x >= 2 * h, "common finite upper exit")
            chosen_by_height[h].add(z)
            cases += 1
        outputs += sum(map(len, chosen_by_height.values()))
    require(cases == 48, "declared Mersenne construction domain")
    require(
        2**64 < 3**41 and 2**3 < 3**2 and 4**4 > 3**5,
        "annular exponent and operator-barrier comparisons",
    )
    return cases, outputs


def small_witnesses():
    row = check(128)
    require(check(2048)["tail_sup"] == 2914, "linear entrance-tail counterexample")
    require(
        (
            row["annular_energy"],
            row["surviving_diagonal"],
            row["cross_entrance"],
            row["U"],
        )
        == (13, 9, 18, 27),
        "annular partition witness",
    )
    require(
        row["surviving_entrance_groups"][350] == [[41, 1], [55, 1], [62, 1], [350, 2]],
        "three dipped classes and one direct upper class",
    )
    require(
        row["supported_low_operator_square"] == 3, "supported operator norm witness"
    )
    first = [41, 62, 31, 47]
    second = [97, 146, 73, 110, 55, 83, 125, 188, 94, 47]
    for path in [first, second]:
        require(
            all(step(a, 3, 1) == b for a, b in zip(path, path[1:])),
            "first-meeting path",
        )
    require(set(first) & set(second) == {47}, "first common vertex")
    labels, _ = boundary_graph(1, 256, 3, 1)
    require(labels[41] == labels[97] == 350, "complete common upper exit")
    return row
