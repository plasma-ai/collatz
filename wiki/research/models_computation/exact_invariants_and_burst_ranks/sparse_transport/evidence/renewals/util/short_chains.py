"""Exact short-chain, primitive-grouping and scope checks.

All inequality decisions use integer or rational arithmetic. Floating log
ratios are diagnostic output only. The infinite statements have written proofs.
"""
from fractions import Fraction
import json
import math
from pathlib import Path

from util import source_transfer as a
from util.common import require as need

HERE = Path(__file__).resolve().parents[1]


def native(x, multiplier=3, offset=1):
    return (multiplier * x + offset) // 2 if x % 2 else x // 2


def short_chain(r):
    """The word (OOE)^(r-1) OOEE after the actual r2 boundary.

    The first r-1 bursts have k=2,e=1; the r-th has k=2,e=2.
    The subsequent odd state has k=1,s=1.  t=7 mod8 makes this exact.
    """
    pars = a.r2_parameters(1, 1, 4)
    aa, b, L, M, v0 = pars
    modulus = 9 * M
    residue = (9 * v0 + 1) * pow(2, -(3 * r + 1), modulus) % modulus
    t0 = residue + modulus * ((7 - residue) * pow(modulus, -1, 8) % 8)
    need(0 < t0 < 8 * modulus and t0 % 8 == 7 and t0 % 3, "bounded positive unit parameter")
    group = 9 ** (r - 1) - 8 ** (r - 1)
    t = t0
    attempts = 0
    first_gcd = math.gcd(18 * 8 ** (r - 1) * t - 1, group)
    while math.gcd(18 * 8 ** (r - 1) * t - 1, group) != 1:
        t += 8 * modulus
        attempts += 1
        need(attempts < 64, "finite primitive-source first-test window")
    v, rem = divmod(2 ** (3 * r + 1) * t - 1, 9)
    need(rem == 0 and (v - v0) % (2 * M) == 0, "full original ternary guard")
    n, R, X, Y, z = a.r2_rebuild(1, 1, 4, v, pars)
    m = (3 * n + 11) // 4
    x0 = 9 * 8**r * t - 5
    need((81 * v - 1) // 2 == x0 and a.v2(81 * v - 1) == 1, "r2 e1 endpoint")
    need(a.word(m, L)[3] == Y, "unchanged prescribed companion")

    x = n
    min_rank = R
    prefix = []
    for clock in range(1, L + 9):
        x = native(x)
        rr = a.rank(x)
        min_rank = min(min_rank, rr)
        need(rr >= R, "entire original prefix unpaid")
        prefix.append({"clock": clock, "k3": a.v3((x >> a.v2(x)) + 1)})
    need(x == x0 and L + 8 == 86, "literal original boundary clock")

    u0 = (x0 + 1) // 4
    for j in range(r):
        expected = 9 ** (j + 1) * 8 ** (r - j) * t - 5
        need(x == expected and a.v2(x + 1) == 2, "entire literal short-burst formula")
        need(a.v3(x + 1) == 0 and a.rank(x) == x + 1, "short-burst canonical rank")
        after_odds = native(native(x))
        even_tail = a.v2(after_odds)
        need(even_tail == (1 if j < r - 1 else 2), "exact complete even tail")
        for _ in range(2 + even_tail):
            x = native(x)
            need(a.rank(x) >= R, "short chain and exit unpaid at every literal state")

    exit_odd = (9 ** (r + 1) * t - 5) // 2
    exit_rank = 3 * 9**r * t - 1
    need(x == exit_odd and a.rank(x) == exit_rank, "exact completed-period boundary")
    need(a.v2(x + 1) == 1 and a.v3(x + 1) == 1, "completed-period k1 s1")
    need(exit_rank > R, "completed-period exit does not pay original")
    need(4 * exit_rank**2 * 64**r > 81 * R**2 * 81**r,
         "source/destination weight ratio exceeds (81/4)*(81/64)^r")

    denom = 8 ** (r - 1)
    need(group % 2 == 1 and group % 3, "grouping coefficient has no 2 or 3 content")
    vend = 2 * 9**r * t - 1
    need(9 ** (r - 1) * u0 + group == denom * vend, "grouped actual numerator identity")
    need(math.gcd(9 ** (r - 1) * u0, group) == 1, "primitive grouped vector; no hidden gcd cancellation")
    ungrouped = Fraction(u0, denom)
    grouped = ungrouped * group
    need(ungrouped == 18 * t - Fraction(1, denom), "exact ungrouped form product")
    if r <= 16:
        offsets = [8**j * 9 ** (r - 2 - j) for j in range(r - 1)]
        need(sum(offsets) == group, "independent offset summation")
        for u, w in zip(offsets, offsets[1:]):
            need(9 * w == 8 * u, "bounded-gap exceptional relation")

    # Continuing the SAME source after reserve exhaustion is only a finite
    # diagnostic.  Its first rank payment is not inferred from a local drop.
    tail_clock = 0
    first_payment = None
    while tail_clock < 20 * R.bit_length():
        x = native(x)
        tail_clock += 1
        if a.rank(x) < R:
            first_payment = tail_clock
            break

    return {
        "r": r, "t": str(t), "t0": str(t0), "primitive_lift": attempts,
        "gcd_before_lift": str(first_gcd), "source_bits": n.bit_length(),
        "boundary_bits": x0.bit_length(), "source": str(n) if r <= 64 else None,
        "R": str(R) if r <= 64 else None, "companion": str(m) if r <= 64 else None,
        "original_clock_at_boundary": L + 8,
        "completed_chain_clock": 3 * r + 1,
        "exit_bits": exit_odd.bit_length(),
        "group_coefficient_bits": group.bit_length(),
        "log_group_over_log_R": math.log2(group) / math.log2(R),
        "group_exceeds_sqrt_R": group * group > R,
        "group_exceeds_R": group > R,
        "grouped_product_bits": grouped.numerator.bit_length() - grouped.denominator.bit_length(),
        "first_payment_after_exit": first_payment,
        "prefix_max_ternary": max(row["k3"] for row in prefix),
    }


def scope_checks():
    rows = []
    source_file = HERE / "assets/original_sources.json"
    for row in json.loads(source_file.read_text())["r2"]:
        if row.get("source") is None:
            continue
        n = int(row["source"])
        x, steps, odd = n, 0, 0
        while x >= n:
            odd += x % 2
            x = native(x)
            steps += 1
            need(steps < 100000, "finite retained witness limit")
        need(100 * steps <= 159 * odd + 200, "Proposition S finite check")
        # H <= bitlength, so a bound q <= 1.1 H + C requires at least
        # the following integral lower bound on C at this one witness.
        lower_C_tenths = 10 * odd - 11 * (n + 1).bit_length()
        rows.append({"J": row["J"], "lift": row["lift"], "steps": steps,
                     "odd": odd, "lower_C_tenths_at_lambda_1_1": lower_C_tenths})

    # A literal map countermodel to dropping the finite base: a native
    # 3x-1 cycle is retained, and all other large inputs halve.
    cycle_edges = {1: 1, 5: 7, 7: 10, 10: 5}
    def countermap(x):
        return cycle_edges.get(x, max(1, x // 2))
    for n in range(101, 10001):
        x = n
        for _ in range(100):
            if x * x <= n:
                break
            x = countermap(x)
        need(x * x <= n, "eventual square-root descent in finite-base countermodel")
    need(countermap(countermap(countermap(5))) == 5, "nonterminal control cycle survives")

    # All-depth minimality test: below m=28 every literal smaller source
    # terminates, so its complete forward closure is finite.  Any larger
    # x than its maximum has NO ancestor below m at ANY inverse depth.
    m = 28
    closure = {1, 2}
    for n in range(1, m):
        x = n
        pending = set()
        while x not in closure:
            need(x not in pending, "smaller original reaches an already terminating path")
            pending.add(x)
            x = native(x)
        closure.update(pending)
    need(all(native(x) in closure for x in closure), "complete forward-invariant small-source closure")
    return {"proposition_S": rows, "finite_base_countermodel": [5, 7, 10],
            "minimality": {"m": m, "closure_size": len(closure), "max": max(closure)}}


def prefix_profile():
    """Finite rational certificate for the entire fixed source prefix.

    v = -1/9 mod128 and v=v0 modM imply n=A mod3*2^92.
    Every odd shifted prefix has fixed ternary valuation on this whole
    progression, and its canonical rank has slope at least one in n.
    """
    pars = a.r2_parameters(1, 1, 4)
    aa, carry, L, M, v0 = pars
    binary = 128
    vstar = v0 + M * ((-pow(9, -1, binary) - v0) * pow(M, -1, binary) % binary)
    need(0 < vstar < binary * M, "least positive full v residue")
    n0, R0, _, _, _ = a.r2_rebuild(1, 1, 4, vstar, pars)
    delta_n = 3 * 2**92
    need(n0 > 0 and n0 < delta_n, "least source progression member")
    q = B = 0
    x = n0
    rows = []
    for t in range(87):
        need(2**t * x == 3**q * n0 + B, "independent prefix affine identity")
        if x % 2:
            s = a.v3(x + 1)
            need(s < q + 1, "whole-class exact ternary normalization")
            slope = Fraction(3**q, 2**t) * Fraction(2**s, 3**s)
            intercept = Fraction(B + 2**t, 2**t) * Fraction(2**s, 3**s)
            need(slope >= 1 and slope * n0 + intercept >= R0, "whole-class source-rank guard")
            rows.append({"clock": t, "odd_count": q, "ternary": s,
                         "slope": str(slope), "intercept": str(intercept)})
        if t == 86:
            break
        if x % 2:
            B = 3 * B + 2**t
            q += 1
        x = native(x)
    return {"source_seed": str(n0), "source_step": str(delta_n), "odd_profiles": rows}


def renewal(r, s):
    """Two complete short chains, keeping one original and its companion.

    t obeys the old ternary guard and 9^r*t+1 = 8^(s+1)*w,
    with w=5 mod8.  After the first exit and one burst the next boundary
    is 9*8^s*(3w)-5.  For r=32,s=33 both reserve and unit grow.
    """
    pars = a.r2_parameters(1, 1, 4)
    aa, B, L, M, v0 = pars
    mod3 = 9 * M
    a3 = (9 * v0 + 1) * pow(2, -(3 * r + 1), mod3) % mod3
    mod2 = 8 ** (s + 2)
    a2 = (5 * 8 ** (s + 1) - 1) * pow(9, -r, mod2) % mod2
    t = a3 + mod3 * ((a2 - a3) * pow(mod3, -1, mod2) % mod2)
    w, rem = divmod(9**r * t + 1, 8 ** (s + 1))
    need(rem == 0 and w % 8 == 5 and w % 3, "both-prime renewal condition")
    tnext = 3 * w
    need(t % 8 == tnext % 8 == 7, "next reserve has the same exit guard")
    v, rem = divmod(2 ** (3 * r + 1) * t - 1, 9)
    need(rem == 0 and (v - v0) % (2 * M) == 0, "original renewal source guard")
    n, R, _, Y, _ = a.r2_rebuild(1, 1, 4, v, pars)
    m = (3 * n + 11) // 4
    need(a.word(m, L)[3] == Y, "renewal companion preserved")
    x = n
    for _ in range(86):
        x = native(x)
        need(a.rank(x) >= R, "renewal source prefix unpaid")
    need(x == 9 * 8**r * t - 5, "renewal first boundary")
    for _ in range(3 * r + 1):
        x = native(x)
        need(a.rank(x) >= R, "first complete short chain unpaid")
    need(x == (9 ** (r + 1) * t - 5) // 2, "renewal first exit")
    need(x % 2 and native(x) % 2 == 0, "connecting odd step")
    x = native(native(x))
    nxt = 9 * 8**s * tnext - 5
    need(x == nxt and a.rank(x) >= R, "exact two-letter connecting burst")
    for _ in range(3 * s + 1):
        x = native(x)
        need(a.rank(x) >= R, "second complete short chain unpaid")
    need(x == (9 ** (s + 1) * tnext - 5) // 2, "second chain exit")
    if r >= 32 and s == r + 1:
        need(s > r and tnext > t, "reserve and unit grow together")
    return {"r": r, "s": s, "t": str(t), "tnext": str(tnext),
            "unit_grows": tnext > t, "source_bits": n.bit_length(),
            "source": str(n), "R": str(R), "companion": str(m),
            "literal_clock_after_two_chains": 86 + 3 * r + 1 + 2 + 3 * s + 1}


def conditional_group_test():
    """Do not mistake a nonviolating family for a conditional budget test.

    Use the existing J4096 actual source whose first two adaptive blocks
    have odd excess.  Complete its last burst, then test the full group
    with its primitive content retained.  This is one finite witness,
    not an asymptotic refutation of every unspecified multiplicative C.
    """
    data = json.loads((HERE / "assets/original_sources.json").read_text())
    old = next(row for row in data["r2"] if row["J"] == 4096 and row["lift"] == 1)
    n = int(old["source"])
    x = n
    for _ in range(86):
        x = native(x)
    boundary = x
    first_length = x.bit_length()
    for _ in range(first_length):
        x = native(x)
    window = first_length + x.bit_length()
    need(window == 10760, "retained two-block clock")
    x = boundary
    phases = []
    clock = 0
    while clock < window:
        k = a.v2(x + 1)
        v = (x + 1) >> k
        top = 3**k * v - 1
        e = a.v2(top)
        phases.append((k, v, e))
        x = top >> e
        need(a.rank(x) >= n + 1, "completed conditional test remains unpaid")
        clock += k + e
    k_last = a.v2(x + 1)
    v_last = (x + 1) >> k_last
    last_value = x
    for _ in range(k_last):
        last_value = native(last_value)
        need(a.rank(last_value) >= n + 1, "last counted odd run remains unpaid")
    ks = [row[0] for row in phases] + [k_last]
    es = [row[2] for row in phases]
    N = sum(ks[:-1])
    D = sum(ks[1:]) + sum(es)
    v_start = phases[0][1]
    X = 3**N * v_start
    C = 2**D * v_last - X
    need(C > 0 and C % 2, "actual positive grouped carry")
    raw_offsets = 1
    for e in es:
        c = 2**e - 1
        raw_offsets *= c // 3 ** a.v3(c)
    raw = Fraction(v_start // 3 ** a.v3(v_start) * raw_offsets, 2**D)
    grouped = Fraction(v_start // 3 ** a.v3(v_start) * (C // 3 ** a.v3(C)), 2**D)
    divisor = math.gcd(X, C)
    outside_three = divisor // 3 ** a.v3(divisor)
    primitive = grouped / outside_three**2
    ratio = primitive / raw
    need(10 * sum(ks) > 11 * (n + 1).bit_length(), "actual conditional odd-budget violation")
    # Exact coarse exponent bounds for the two products.
    def log_bounds(value):
        shift = value.numerator.bit_length() - value.denominator.bit_length()
        return [shift - 1, shift + 1]
    return {"source_bits": n.bit_length(), "boundary_bits": boundary.bit_length(),
            "completed_clock": clock, "last_odd_clock": clock + k_last,
            "odd_runs": len(ks), "sum_k": sum(ks),
            "sum_even": sum(es), "max_connecting_gap": max(e + k for e, k in zip(es, ks[1:])),
            "final_k": k_last, "final_e": es[-1], "v3_group": a.v3(C),
            "initial_unit_bits": v_start.bit_length(), "primitive_divisor_bits": outside_three.bit_length(),
            "log2_ungrouped_interval": log_bounds(raw),
            "log2_primitive_grouped_interval": log_bounds(primitive),
            "log2_loss_interval": log_bounds(ratio)}


def controls():
    rows = []
    for multiplier, offset, seed in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x, cycle = seed, []
        while x not in cycle:
            cycle.append(x)
            x = native(x, multiplier, offset)
            need(len(cycle) < 100, "native finite cycle")
        need(x == seed, "native cycle closes at source")
        p = len(cycle)
        N = 4 * p
        energy = p * (N // p) ** 2
        need(energy * p == N * N, "positive-atom quadratic cycle energy")
        rows.append({"a": multiplier, "c": offset, "seed": seed, "period": p, "cycle": cycle})
    return rows


def run():
    result = {"standing": "author finite checks; universal formulas require the written proof",
              "scopes": scope_checks(), "controls": controls(),
              "prefix_profile": prefix_profile(),
              "conditional_group_test": conditional_group_test(),
              "renewals": [renewal(r, s) for r, s in ((2, 3), (8, 9), (32, 33), (64, 65), (32, 64))],
              "short_chains": [short_chain(r) for r in (2, 3, 4, 8, 16, 32, 64, 128, 512, 1024, 4096)]}
    return result
