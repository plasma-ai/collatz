"""Finite checks of the return-count assembly and its explicit screen witnesses."""

from collections import Counter
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd, isqrt


def load(name, path):
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def need(condition, detail):
    if not condition:
        raise RuntimeError(detail)


def valuation(n, p):
    need(n > 0, "positive valuation argument")
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def hop(d, m):
    g = valuation(3**d * m - 1, 2)
    x = (3**d * m - 1) >> g
    dp = valuation(x + 1, 2)
    return g, dp, (x + 1) >> dp


def matrix_rank(rows):
    mat = [[Fraction(x) for x in row] for row in rows]
    pivot = 0
    for j in range(len(mat[0])):
        source = next((i for i in range(pivot, len(mat)) if mat[i][j]), None)
        if source is None:
            continue
        mat[pivot], mat[source] = mat[source], mat[pivot]
        divisor = mat[pivot][j]
        mat[pivot] = [x / divisor for x in mat[pivot]]
        for i in range(pivot + 1, len(mat)):
            factor = mat[i][j]
            mat[i] = [x - factor * y for x, y in zip(mat[i], mat[pivot])]
        pivot += 1
    return pivot


def count_assembly(original, quick):
    control = load("return_control", original / "independent_census_control.py")
    ranks = []
    for W in range(1, 9):
        # Exponent vectors for z_0 and z_{i+1}, with fixed gap powers
        # absorbed into the ESS coefficients. Each coordinate has 2/3 rows.
        rows = [[0] + [-1] * W, [1] * W + [0]]
        for i in range(W):
            rows.append([-(j >= i + 1) for j in range(W + 1)])
            rows.append([int(i + 1 <= j < W) for j in range(W + 1)])
        rank = matrix_rank(rows)
        need(rank == W + 1, ("rank", W, rank))
        ranks.append(rank)
    checked = dropped = 0
    for seed in range(1, 100 if quick else 2000):
        xs, hit = control.orbit(seed, 500000)
        anchors = control.anchors_of(xs, hit)
        for start in range(len(anchors) - 1):
            for W in range(1, min(5, len(anchors) - start)):
                seg = anchors[start:start + W + 1]
                if any(b["r"] - a["e"] != 1 for a, b in zip(seg, seg[1:])):
                    break
                ds = [a["d"] for a in seg]
                m0, mW = seg[0]["m"], seg[-1]["m"]
                z = [Fraction(3**sum(ds[:-1]), 2**sum(ds[1:]))]
                z += [Fraction(3**sum(ds[i + 1:W]), 2**sum(ds[i + 1:])) for i in range(W)]
                coef = [Fraction(m0, mW * 2**W)]
                coef += [Fraction(1, mW * 2**(W - i)) for i in range(W)]
                terms = [a * b for a, b in zip(coef, z)]
                need(sum(terms) == 1 and all(t > 0 for t in terms), "positive ESS normalization")
                # Recover every depth from ratios, independently of rank elimination.
                need(z[0] / z[1] == 3**ds[0], "source recovery")
                for i in range(1, W):
                    need(z[i + 1] / z[i] == Fraction(2, 3)**ds[i], "interior recovery")
                need(z[-1] == Fraction(1, 2**ds[-1]), "landing recovery")
                dropped += sum(terms[:-1]) != 1
                checked += 1
    need(checked > 0 and dropped == checked, "inactive bridge mutation")
    C1 = 12**6 * 3
    need(C1 == 8957952 and 8 * C1 == 71663616, "entry constants")
    # Exhaustive packing lemma, including the two endpoint remainders.
    packings = 0
    for N in range(1, 11):
        for mask in range(1 << N):
            low = [i for i in range(N) if mask >> i & 1]
            for K in range(1, 5):
                close = sum(0 < b - a <= K for a in low for b in low)
                need(len(low) <= (N + K) // (K + 1) + close, "packing")
                packings += 1
    return {"rank_list": ranks, "bridge_windows": checked,
            "dropped_term_mutations": dropped, "packing_cases": packings,
            "C1": C1, "first_nonzero_K_clearance_parameter": 8 * C1}


def screen_witnesses(original):
    probe = load("exit_schedules", original / "exit_price_probe.py")
    control = load("schedule_control", original / "independent_census_control.py")
    schedules = probe.mandatory_schedules(Counter(), Counter(), [])
    margin = schedules["record_margin"]
    need(not margin["backward_separation"]["H1_guard"], "backward H1")
    need(margin["backward_separation"]["nonzero_clearance_blocks"] == 0, "backward Q")
    need(margin["forward_separation"]["all_checks_pass"], "forward H1")
    for name in ("g1_escape", "near_critical_staircase", "record_margin_forward_coupled_prefix"):
        need(schedules[name]["parity_exact"] and not schedules[name]["coupling_failures"], name)
    need(schedules["g1_escape"]["expected_Q_identity"], "escape Q")
    need(schedules["g1_escape"]["generalized_exits"] > 0, "zero-prelude escape")
    need(schedules["near_critical_staircase"]["generalized_exits"] == 0, "staircase exits")
    depths = [3]
    for _ in range(8):
        depths.append((3**depths[-1] - 1).bit_length())
    word = [bit for d in depths for bit in ([1] * d + [0])]
    seed = probe.crt_lift(word)
    need(seed == 843393050505139948110705631655527276322471540324082955203111147248413205183188461869233908154316855146894093671, "staircase seed")
    xs, hit = control.orbit(seed, 500000)
    rows = control.anchors_of(xs, hit)
    need(hit == 3003 and len(word) == 370 and seed.bit_length() == 369, "staircase size")
    need([r["d"] for r in rows[:9]] == depths, "staircase depths")
    need([r["Q"] for r in rows[:8]] == [13, 22, 37, 61, 100, 160, 256, 409], "staircase Q")
    need(all(r["pd"] for r in rows[:9]), "global pd staircase")
    need(all(b["m"] < a["m"] < 4 * b["m"] for a, b in zip(rows[:8], rows[1:9])), "staircase bank")
    saturated = 0
    for d in range(1, 81):
        g = next(g for g in (2, 3, 4) if (d + g) % 3 == 0)
        dp = (5 * d + 2 * g) // 3
        A = dp + g
        s = 2**g - 1
        b = pow(2**A, -1, 3**d)
        if b % 2 == 0:
            b += 3**d
        a = (2**A * b - 1) // 3**d
        m, mp = s * a, s * b
        need(hop(d, m) == (g, dp, mp), "saturated actual hop")
        need(gcd(m, mp) == s and mp < m and 3 * dp - 2 * g == 5 * d, "saturated payment")
        saturated += 1
    # Retouch is not continuous persistence: 7 disappears and returns.
    need(hop(1, 49) == (1, 1, 37) and hop(1, 37) == (1, 3, 7), "retouch seed 97")
    need(49 % 7 == 0 and 37 % 7 != 0 and 7 % 7 == 0 and (1 + 1) % 3 != 0, "ord extension mutation")
    # A g=1 structural DIV* word with unbounded pd Q and infinitely many Q=4.
    # Pulse n: depths n+4,n+5, then n+4 copies of depth 2; n=1,2,... .
    ds, pulse_indices = [], []
    for n in range(1, 41):
        pulse_indices.append(len(ds))
        ds.extend([n + 4, n + 5] + [2] * (n + 4))
    times = [0]
    for d in ds[:-1]:
        times.append(times[-1] + d + 1)
    scores = [3 * d - 2 * t for d, t in zip(ds, times)]
    suffix = scores.copy()
    for i in range(len(ds) - 2, -1, -1):
        suffix[i] = max(suffix[i], suffix[i + 1])
    for n, i in enumerate(pulse_indices[:-1], 1):
        for j, q in ((i, 3 * n + 13), (i + 1, 4)):
            need(scores[j] == suffix[j], "H2 pulse pd")
            need(suffix[j + 1] + 2 * (times[j] + ds[j]) == q, "H2 pulse Q")
    return {"mandatory_schedules": schedules, "staircase_seed": seed,
            "staircase_steps": hit, "saturated_hops": saturated,
            "retouch_seed": 97, "H2_pulses_checked": 39}


def certify_prime_probe(original):
    probe = load("prime_probe", original / "newprime_rate_probe.py")
    mantissas = set()
    for seed in list(range(3, 20002, 2)) + probe.EXTRAS:
        for row in probe.anchors(probe.orbit(seed)):
            mantissas.add(row["m"])
    support = {m: probe.support(m) for m in mantissas}
    factors = set().union(*support.values())
    # Independent deterministic trial division, rather than a probable-prime claim.
    for p in factors:
        need(p >= 2 and all(p % q for q in range(2, isqrt(p) + 1)), ("composite", p))
    for m, ps in support.items():
        n = m
        for p in ps:
            while n % p == 0:
                n //= p
        need(n == 1, ("incomplete support", m, ps))
    rows = probe.anchors(probe.orbit(10087))
    seen, run, longest = {3}, 0, 0
    witness = []
    current = []
    for a, b in zip(rows, rows[1:]):
        primes = support[a["m"]] | support[b["m"]]
        if primes - seen:
            run, current = 0, []
        else:
            run += 1
            current.append([a["d"], a["m"], b["d"], b["m"]])
            if run > longest:
                longest, witness = run, current.copy()
        seen |= primes
    need(longest == 13, "recharge witness")
    return {"distinct_mantissas": len(mantissas), "certified_primes": len(factors),
            "largest_prime": max(factors), "recharge_seed": 10087,
            "recharge_run": witness}
