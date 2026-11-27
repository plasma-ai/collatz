"""Paid two-place rational-center tests on complete integer words.

The search is constructive, not exhaustive: terminal candidates come from
exact ternary rational reconstruction and actual backward tolls; initial
candidates are real continued-fraction approximants. All ordering of the
charged margin and all claimed identities use exact arithmetic.
"""
import json
import math
import sys
from fractions import Fraction

sys.set_int_max_str_digits(0)
from checks import require
from chain import lg, out, v2, v3
from fractional_carry import toll
from positive_compression import actual, fixture


def height(q):
    return max(abs(q.numerator), q.denominator)


def approximants(x, bound):
    ans = {Fraction(0), Fraction(1), Fraction(-1)}
    if x == 0:
        return ans
    sign = 1 if x > 0 else -1
    a, b = abs(x.numerator), x.denominator
    pm, p, qm, q = 0, 1, 1, 0
    while b:
        digit, rest = divmod(a, b)
        pn, qn = digit * p + pm, digit * q + qm
        value = Fraction(sign * pn, qn)
        if height(value) > bound:
            caps = [digit]
            if p:
                caps.append((bound - pm) // p)
            if q:
                caps.append((bound - qm) // q)
            t = min(caps)
            if t >= 0 and t * q + qm > 0:
                ans.add(Fraction(sign * (t * p + pm), t * q + qm))
            break
        ans.add(value)
        pm, p, qm, q = p, pn, q, qn
        a, b = b, rest
    best = x.limit_denominator(bound)
    if height(best) <= bound:
        ans.add(best)
    require(all(height(q) <= bound for q in ans), "every real approximant pays numerator and denominator")
    return ans


def terminal_candidates(ch, bound, max_power):
    m = ch["banks"][-1]
    ans = {Fraction(0), Fraction(1), Fraction(-1), Fraction(1, bound), Fraction(-1, bound)}
    modulus = 1
    for power in range(1, max_power + 1):
        modulus *= 3
        r0, r1, t0, t1 = modulus, m % modulus, 0, 1
        if r1 == 0:
            ans.add(Fraction(0))
        while r1:
            require((r1 - t1 * m) % modulus == 0, "Euclidean reconstruction congruence")
            candidate = Fraction(-r1, t1)
            if height(candidate) <= bound:
                ans.add(candidate)
            quotient = r0 // r1
            r0, r1 = r1, r0 - quotient * r1
            t0, t1 = t1, t0 - quotient * t1
    for j in range(ch["k"]):
        K = sum(ch["Kl"][j:])
        q = Fraction(-toll(ch, j, ch["k"]), 1 << K)
        if height(q) <= bound:
            ans.add(q)
    for q in [Fraction(-m + 1), Fraction(-m + 1, 1) + Fraction(1, bound)]:
        if height(q) <= bound:
            ans.add(q)
    return {q for q in ans if m + q > 0}


def primitive(ch, q0, qk):
    M, m = ch["banks"][0], ch["banks"][-1]
    D, K = ch["D"], ch["K"]
    L = math.lcm(q0.denominator, qk.denominator)
    U, V = L * (M + q0), L * (m + qk)
    require(U.denominator == V.denominator == 1 and U > 0 and V > 0, "positive cleared boundaries")
    U, V = U.numerator, V.numerator
    A, Z = 3 ** D * U, V << K
    R = Z - A
    if R == 0:
        require((M + 1) * height(q0) * height(qk) >= 1 << K, "zero residual pays the boundary clock")
        return None
    g = math.gcd(A, R)
    P, Q = A // g, R // g
    cp, cq = out(P), out(Q)
    require(math.gcd(P, Q) == 1 and P + Q == Z // g, "full primitive signed pair")
    require(out(g) == math.gcd(out(U), out(V)), "exact outside common content")
    N = v2(Z // g)
    hu = max(abs(P) // cp, abs(Q) // cq)
    T = height(q0) * height(qk)
    d0 = ch["Dl"][0] - ch["o"][0]
    size_bound = 3 ** (K + d0) * (M + 1) * T
    require(U <= (M + 1) * T and V <= (m + 1) * T,
            "cleared rational boundaries pay only the product of their heights")
    require(max(A, Z) <= size_bound and max(abs(P), abs(Q)) <= size_bound,
            "complete positive integer word bounds the primitive pair height")
    require((1 << N) * U >= 1 << K and cp <= U,
            "exact height inputs for the fixed-pair coefficient floor")
    distance = abs(Fraction(toll(ch, 0, ch["k"]), 3 ** D)
                   + Fraction(1 << K, 3 ** D) * qk - q0)
    require(distance == abs(Fraction(R, L * 3 ** D)), "real carry approximation error")
    canonical = K > v2(U) and v3(V) < D + v3(U)
    if canonical:
        r = D + v3(U) - v3(V)
        require(v2(R) == v2(U) and v3(R) == v3(V), "unequal-valuation reduction")
        require(P == cp * 3 ** r and abs(Q) == cq, "canonical smooth point (3^r,1)")
        require(Fraction(cq, cp * 3 ** r) == distance / (M + q0), "exact residual/approximation budget")
        if qk == 0:
            b = q0.denominator
            source_integer = b * M + q0.numerator
            gs = out(g)
            approximation_quality = Fraction(1, b * b) / distance
            smooth_b = b // out(b)
            smooth_source = source_integer // out(source_integer)
            baseline = Fraction((1 << K) * 3 ** v3(m), 3 ** D) / (M + q0)
            require(Fraction(1 << N, cp * cq)
                    == baseline * approximation_quality * smooth_b * smooth_source * gs ** 2,
                    "continued-fraction gain pays both denominators, all smooth content and the full gcd")
    return dict(q0=str(q0), qk=str(qk), h0=lg(height(q0)), hk=lg(height(qk)),
                residual_clock=N, smooth_height=lg(hu), source_coefficient_height=lg(cp),
                residual_coefficient_height=lg(cq),
                coefficient_height=lg(max(cp, cq)),
                ternary_endpoint_valuation=v3(V), canonical=canonical,
                error_log=lg(distance.numerator)-lg(distance.denominator),
                ratio=Fraction(1 << N, cp * cq))


def mixed_search(name, ch):
    K, D = ch["K"], ch["D"]
    exponent = max(2, math.isqrt(K))
    bound = 1 << exponent
    terminals = terminal_candidates(ch, bound, min(D, 4 * exponent + 12))
    best = None
    count = zeros = 0
    E = toll(ch, 0, ch["k"])
    for qk in terminals:
        target = Fraction(E, 3 ** D) + Fraction(1 << K, 3 ** D) * qk
        for q0 in approximants(target, bound):
            if ch["banks"][0] + q0 <= 0:
                continue
            row = primitive(ch, q0, qk)
            if row is None:
                zeros += 1
                continue
            count += 1
            if best is None or row["ratio"] > best["ratio"]:
                best = row
    if best is not None:
        ratio = best.pop("ratio")
        best["phi"] = lg(ratio.numerator) - lg(ratio.denominator)
        best["residual_excess_over_raw_tolls"] = best["residual_coefficient_height"] - sum(lg(A) for A in ch["A"])
    print(json.dumps(dict(test="mixed_real_ternary_search", name=name, clock=K,
                          source_log=lg(ch["banks"][0]), center_height_cap=exponent,
                          raw_toll_height=sum(lg(A) for A in ch["A"]),
                          terminal_candidates=len(terminals), cases=count,
                          zeros=zeros, best=best)), flush=True)


def backward_test(name, ch):
    count = rigid = 0
    M, k = ch["banks"][0], ch["k"]
    E0 = toll(ch, 0, k)
    for j in range(1, k):
        Dt, Kt = sum(ch["Dl"][j:]), sum(ch["Kl"][j:])
        Ep, Et = toll(ch, 0, j), toll(ch, j, k)
        Dp, Kp = ch["D"] - Dt, ch["K"] - Kt
        qk = Fraction(-Et, 1 << Kt)
        require(qk.denominator == 1 << Kt, "a complete backward toll has full dyadic denominator")
        L = qk.denominator
        A = 3 ** ch["D"] * L * M
        R = L * E0 + ((L * qk.numerator // qk.denominator) << ch["K"])
        require(R == (1 << Kt) * 3 ** Dt * Ep, "backward center shifts exactly to the earlier residual")
        g = math.gcd(A, R)
        gp = math.gcd(3 ** Dp * M, Ep)
        require((A // g, R // g) == (3 ** Dp * M // gp, Ep // gp), "full primitive pair is exactly the earlier-prefix pair")
        require(v2((ch["banks"][j] << Kp) // gp) == Kp, "the surviving clock is the earlier prefix clock")
        # General word-specific rational reconstruction identity and size bound.
        for q in [Fraction(0), Fraction(1), Fraction(-1), Fraction(1, 5), qk,
                  qk + Fraction(1, 1 << Kt)]:
            c, d = q.numerator, q.denominator
            W = d * Et + (c << Kt)
            require(d * (ch["banks"][-1] << Kt) + (c << Kt)
                    == 3 ** Dt * d * ch["banks"][j] + W,
                    "complete suffix rational reconstruction identity")
            if W:
                require(3 ** v3(W) <= abs(W) <= height(q) * (Et + (1 << Kt)),
                        "nonzero reconstruction remainder has its full height bound")
            else:
                require(q == qk, "zero reconstruction remainder is precisely the backward toll center")
                rigid += 1
            count += 1
    print(json.dumps(dict(test="backward_center_and_reconstruction", name=name,
                          cases=count, zero_remainders=rigid)), flush=True)


def large_structured_centers():
    for k in [3, 4, 6, 8]:
        ch = fixture([1] * (k + 1), [[0]] * k, 1)
        K, D = ch["K"], ch["D"]
        J = 1 << (K - 2)
        q0 = Fraction(3 ** (J - D) - 1)
        qk = Fraction((3 ** J - 1) // (1 << K) - 1)
        require(v2(3 ** J - 1) == K, "large smooth source has exactly the prescribed dyadic clock")
        row = primitive(ch, q0, qk)
        require(row is not None and row["source_coefficient_height"] == 0
                and row["residual_coefficient_height"] == 0,
                "both primitive coefficients really are units")
        require(3 ** D * (1 + q0) == 3 ** J
                and (1 << K) * (1 + qk) == 3 ** J - 1,
                "the actual fixed-source cycle carries the structured-center construction")
        # The integer comparison is the claimed asymptotic mechanism; logs
        # merely display the point height.
        require(J > K, "the phase budget is already larger than the retained clock")
        print(json.dumps(dict(test="large_structured_center", clock=K,
                              phase=J, primitive_coefficients=[1, -1],
                              point_height=J * lg(3), residual_clock=K,
                              center_height_sum=lg(height(q0)) + lg(height(qk)))), flush=True)


def exact_positive_cycle_family():
    for k in [16, 64, 128]:
        K, h = 2 * k, math.isqrt(2 * k)
        N = K - h
        q0, qk = Fraction(1 << h), Fraction(1, 1 << h)
        ch = fixture([1] * (k + 1), [[0]] * k, 1)
        row = primitive(ch, q0, qk)
        c = (1 << N) - 3 ** k
        require(c > 0 and out(c) == c, "finite positive margin is a nonzero primitive ternary-unit remainder")
        require(row is not None and row["ratio"] == Fraction(1 << N, c),
                "the positive finite margin family has its exact charged ratio")
        print(json.dumps(dict(test="positive_margin_cycle_family", clock=K,
                              center_height_sum=2 * h, residual_clock=N,
                              residual_coefficient_bits=c.bit_length(),
                              ratio_greater_than_one=True)), flush=True)


if __name__ == "__main__":
    for name, ds, sts in [
        ("regular", list(range(5, 14)), [[0]] * 8),
        ("pd_burst", [7 + 6 * i for i in range(9)],
         [[0] + [1, 1, 0] * ((7 + 6 * i + 8) // 3) for i in range(8)])
    ]:
        base = fixture(ds, sts)
        for k in [4, 8]:
            ch = fixture(ds[:k + 1], sts[:k], base["banks"][0])
            mixed_search(name + "_prefix_" + str(k), ch)
        backward_test(name, base)
    for seed in [7, 27]:
        ch = actual(seed, 1, 12)
        mixed_search("seed" + str(seed), ch)
        backward_test("seed" + str(seed), ch)
    for k in [16, 64, 128]:
        ch = fixture([1] * (k + 1), [[0]] * k, 1)
        mixed_search("positive_1_cycle_" + str(k), ch)
    large_structured_centers()
    exact_positive_cycle_family()
