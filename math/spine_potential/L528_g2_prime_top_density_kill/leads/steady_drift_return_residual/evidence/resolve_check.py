#!/usr/bin/env python3
"""RESOLVE 135.3 independent verifier (Claude Fable 5).

Written from theorem STATEMENTS alone:
  - OFFSET_WINDOW.md Lemmas S/T + Theorem W (converge, new work, no prior
    independent pass) -- section B;
  - CONVERGENCE.md C5-alpha collapse identity -- section C (own derivation:
    rho_t - rho_{t-K} = P*log2(3) - P - K);
  - the p_w <-> p_d conversion lemma (RESOLVE-authored, closing CONVERGE's
    open remainder item 1) -- section D;
  - certified integer power comparisons for every constant in the chain --
    section E;
  - Thue-Morse subsumption counts (C5-gamma) -- section F.

Shares no code with tmp/attack or tmp/converge drivers.  Exact int/Fraction
arithmetic, stdlib only.  Every search bounded up front.  Usage:

    python3 resolve_check.py <output.json>
"""
import json
import random
import sys
from fractions import Fraction as Fr

EIGHT_ELEVENTHS = Fr(8, 11)
FOUR = Fr(4)


def v2(n):
    assert n != 0
    n = abs(n)
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def block_next(z, d):
    """Unit-gap plus-lane block map z -> (3^d z + 2^d)/2^{d+1}; exact only."""
    num = 3 ** d * z + 2 ** d
    den = 2 ** (d + 1)
    assert num % den == 0, "block map not integral: v2(z) != d"
    return num // den


def simulate(z0, word, j):
    z = z0
    for i in range(j):
        z = block_next(z, word[i])
    return z


def build_realizer(word):
    """Greedy 2-adic lifting: positive integer z0 with v2(z_j)=d_j for all j.

    Independent of the C1 cylinder formula: block j is repaired by adding
    t*2^{N_j} (which cannot disturb blocks < j since their conditions depend
    on z0 mod 2^{N_{i+1}} | 2^{N_j}), and the result is re-simulated whole.
    """
    J = len(word)
    z0 = 2 ** word[0]
    N = 0
    D = 0
    for j in range(J):
        if j > 0:
            zj = simulate(z0, word, j)
            dj = word[j]
            mod = 2 ** (dj + 1)
            want = 2 ** dj
            r = zj % mod
            if r != want:
                inv = pow(3 ** D, -1, mod)
                t = ((want - r) * inv) % mod
                z0 += t * 2 ** N
                zj = simulate(z0, word, j)
                assert zj % mod == want
        N += word[j] + 1
        D += word[j]
    # full re-simulation: the constructed seed realizes the whole prefix
    z = z0
    for j in range(J):
        assert v2(z) == word[j], (j, v2(z), word[j])
        z = block_next(z, word[j])
    assert z0 > 0
    return z0


def prefix_clocks(word):
    Npos = [0]
    Dpos = [0]
    for d in word:
        Npos.append(Npos[-1] + d + 1)
        Dpos.append(Dpos[-1] + d)
    return Npos, Dpos


def parity_expand(word):
    w = []
    for d in word:
        w.extend([1] * d)
        w.append(0)
    return w


def T_step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


# ---------------------------------------------------------------- section A
def section_A(families, rep):
    """Realizers + the z-frame <-> T-orbit parity-word correspondence."""
    checks = 0
    for label, word in families.items():
        z0 = build_realizer(word)
        Npos, _ = prefix_clocks(word)
        zs = [z0]
        for d in word:
            zs.append(block_next(zs[-1], d))
        # T-orbit from x0 = z0 - 1: parity word must be the unit-gap
        # expansion 1^{d_0} 0 1^{d_1} 0 ..., and U = x+1 at block starts
        # must equal z_j.
        exp = parity_expand(word)
        x = z0 - 1
        block_starts = {Npos[j]: j for j in range(len(word) + 1)}
        for pos in range(Npos[len(word)]):
            if pos in block_starts:
                assert x + 1 == zs[block_starts[pos]], (label, pos)
                checks += 1
            assert x % 2 == exp[pos], (label, pos)
            checks += 1
            x = T_step(x)
        assert x + 1 == zs[len(word)]
        rep.setdefault("A_families", {})[label] = {
            "J": len(word), "z0_bits": z0.bit_length()}
    rep["A_correspondence_checks"] = checks
    print(f"PASS A: correspondence, {len(families)} families, "
          f"{checks} checks")


# ---------------------------------------------------------------- section B
def section_B(families, rep):
    """Theorem W from its statement, with EXACT extremal continuations.

    For each realized J-block prefix and each of the two exact infinite
    continuations (all-2 tail: Sigma^{(J)} = 4; all-3 tail: Sigma^{(J)} =
    8/11 -- the fixed points of Lemma T's recursion, computed here from the
    direct series, not from the recursion), check W(1), Lemma T's closed
    range, W(2)'s unique-multiple-of-4 claim, and W(3)'s residue identity.
    The upper endpoint Sigma^{(j)} = 4 is a probe: W(3) as stated must fail
    there, and exactly on the j whose suffix (word[j:] + tail) is all-2.
    """
    checks = 0
    w2_fails = 0
    w3_endpoint_fails = []
    for label, word in families.items():
        J = len(word)
        z0 = build_realizer(word)
        Npos, Dpos = prefix_clocks(word)
        zs = [z0]
        for d in word:
            zs.append(block_next(zs[-1], d))
        S = [Fr(0)]
        for i, d in enumerate(word):
            S.append(S[-1] + Fr(2 ** (Npos[i] + d), 3 ** Dpos[i + 1]))
        for tail_val, tail_all2 in ((FOUR, True), (EIGHT_ELEVENTHS, False)):
            Sinf = S[J] + tail_val * Fr(2 ** Npos[J], 3 ** Dpos[J])
            Theta = z0 + Sinf
            for j in range(J + 1):
                Rj = Fr(3 ** Dpos[j], 2 ** Npos[j])
                Theta_j = Rj * Theta
                Sig_j = Rj * (Sinf - S[j])
                # W(1): z_j = Theta_j - Sigma^{(j)}  (exact)
                assert Theta_j - Sig_j == zs[j], (label, j)
                checks += 1
                # Lemma T closed range
                assert EIGHT_ELEVENTHS <= Sig_j <= FOUR, (label, j, Sig_j)
                checks += 1
                if j == J:
                    # the finite prefix does not constrain v2(z_J), so the
                    # depth-dependent clauses W(2)/W(3) apply only to j < J
                    continue
                # W(2): unique multiple of 4 in [Theta_j - 4, Theta_j - 8/11]
                lo = Theta_j - FOUR
                hi = Theta_j - EIGHT_ELEVENTHS
                k_lo = -((-lo) // 4)
                k_hi = hi // 4
                mults = k_hi - k_lo + 1
                if mults != 1 or 4 * k_lo != zs[j]:
                    w2_fails += 1
                checks += 1
                # W(3) as stated: Theta_j mod 4 == Sigma^{(j)},
                # residue not in [0, 8/11)
                resid = Theta_j - 4 * (Theta_j // 4)
                w3_ok = (resid == Sig_j) and not (resid < EIGHT_ELEVENTHS)
                suffix_all2 = tail_all2 and all(d == 2 for d in word[j:])
                if not w3_ok:
                    w3_endpoint_fails.append((label, j, tail_all2))
                    # must be EXACTLY the Sigma = 4 endpoint
                    assert Sig_j == FOUR and resid == 0, (label, j)
                    assert suffix_all2, (label, j)
                else:
                    assert not suffix_all2, (label, j)
                    # off the endpoint the range is strict above
                    assert Sig_j < FOUR
                checks += 1
    # Lemma T-prime facts: the extremal tails' unique 2-adic realizers are
    # the fixed points -4 and -8/11 -- not positive integers.
    assert Fr(9 * -4 + 4, 8) == -4
    assert (3 ** 3 * Fr(-8, 11) + 2 ** 3) / 2 ** 4 == Fr(-8, 11)
    # monotone facts making "Sigma=4 => all-2 suffix" (and dually) work:
    f2 = lambda x: Fr(4, 9) + Fr(8, 9) * x
    f3 = lambda x: Fr(8, 27) + Fr(16, 27) * x
    assert f3(FOUR) < FOUR and f2(EIGHT_ELEVENTHS) > EIGHT_ELEVENTHS
    assert f2(FOUR) == FOUR and f3(EIGHT_ELEVENTHS) == EIGHT_ELEVENTHS
    checks += 4
    rep["B_checks"] = checks
    rep["B_w2_failures"] = w2_fails
    rep["B_w3_endpoint_failures"] = len(w3_endpoint_fails)
    print(f"PASS B: theorem W, {checks} checks, W2 failures={w2_fails}, "
          f"W3 endpoint failures={len(w3_endpoint_fails)} "
          f"(all at Sigma=4, all on all-2 suffixes, as predicted)")


# ---------------------------------------------------------------- section C
def section_C(rng, rep, trials=500):
    """C5-alpha collapse identity, exact (1, log2 3)-basis pairs.

    two-sided excess at (s,t;K,L)  =  (F + N_t,  P - D_t)
    one-sided excess at (s-K,t-K; window K+L) = (F' + N_{t-K}, -D_{t-K})
    Identity requires only the PAST context equality.  Mutation control:
    dropping the +K from F_past must break the identity whenever K > 0.
    """
    eq = 0
    mut_detected = 0
    mut_applicable = 0
    for _ in range(trials):
        n = 600
        word = [rng.choice((2, 3)) for _ in range(n)]
        K = rng.randint(0, 6)
        L = rng.randint(1, 8)
        s = rng.randint(K, 200)
        t = s + K + L + 1 + rng.randint(0, 300)
        assert t + L <= n
        word[t - K:t + L] = word[s - K:s + L]  # plant both contexts
        Npos, Dpos = prefix_clocks(word)
        P = sum(word[s - K:s])
        F = sum(d + 1 for d in word[s:s + L])
        Fp = sum(d + 1 for d in word[s - K:s + L])
        two_sided = (F + Npos[t], P - Dpos[t])
        one_sided = (Fp + Npos[t - K], -Dpos[t - K])
        if two_sided == one_sided:
            eq += 1
        if K > 0:
            mut_applicable += 1
            bad = (Fp - K + Npos[t - K], -Dpos[t - K])
            if bad != two_sided:
                mut_detected += 1
    assert eq == trials, f"collapse identity failed: {eq}/{trials}"
    assert mut_detected == mut_applicable
    rep["C_trials"] = trials
    rep["C_equal"] = eq
    rep["C_mutation_detected"] = f"{mut_detected}/{mut_applicable}"
    print(f"PASS C: collapse identity, {eq}/{trials} exact pair equalities, "
          f"mutation detected {mut_detected}/{mut_applicable}")


# ---------------------------------------------------------------- section D
def section_D(rng, rep):
    """Conversion lemma p_w(N) <= 4 * p_d(ceil(N/3) + 1), exact windows.

    Counted w-starts are restricted to blocks j <= J - m so every counted
    parity factor is covered by an in-window depth factor of length m --
    the inequality is then EXACT (no edge effects).  Control: the phase
    factor is load-bearing -- p_w(N) <= p_d(m) alone must fail somewhere.
    """
    words = {}
    Jw = 3000
    words["random"] = [rng.choice((2, 3)) for _ in range(Jw)]
    tm = [2 + (bin(i).count("1") & 1) for i in range(Jw)]
    words["thue_morse"] = tm
    fib = "2"
    while len(fib) < Jw:
        fib = fib.replace("2", "x").replace("3", "2").replace("x", "23")
    words["fibonacci"] = [int(c) for c in fib[:Jw]]
    words["periodic_233"] = [(2, 3, 3)[i % 3] for i in range(Jw)]
    total = 0
    phase_needed = 0
    max_ratio = 0.0
    for label, word in words.items():
        Npos, _ = prefix_clocks(word)
        w = bytes(parity_expand(word))
        dstr = "".join(str(d) for d in word)
        for N in range(1, 25):
            m = -(-N // 3) + 1
            limit = Npos[Jw - m + 1]
            wfacts = {w[l:l + N] for l in range(limit)}
            dfacts = {dstr[j:j + m] for j in range(Jw - m + 1)}
            assert len(wfacts) <= 4 * len(dfacts), (label, N)
            if len(wfacts) > len(dfacts):
                phase_needed += 1
            max_ratio = max(max_ratio, len(wfacts) / len(dfacts))
            total += 1
    assert phase_needed > 0, "phase-factor control never fired"
    rep["D_windows"] = total
    rep["D_phase_control_fired"] = phase_needed
    rep["D_max_ratio_pw_over_pd"] = round(max_ratio, 4)
    print(f"PASS D: conversion inequality, {total} (word,N) windows, "
          f"phase control fired {phase_needed}x, max p_w/p_d ratio "
          f"{max_ratio:.3f} (<= 4)")


# ---------------------------------------------------------------- section E
def section_E(rep):
    """Every constant in the chain, certified by exact integer comparison."""
    # kappa* identity: (3/4)/((3/4)x - 1) == 3/(3x - 4) as rational functions:
    # cross-multiplied both are (9/4)x - 3.
    lhs = (Fr(3, 4) * Fr(3) , Fr(3, 4) * Fr(-4))  # (3/4)*(3x-4) coeffs
    rhs = (Fr(3) * Fr(3, 4), Fr(3) * Fr(-1))      # 3*((3/4)x-1) coeffs
    assert lhs == rhs == (Fr(9, 4), Fr(-3))
    # integer power comparisons
    assert 2 ** 28 > 3 ** 15            # TM excess coefficient (attack)
    assert 2 ** 35 > 3 ** 22            # LC1 coefficient (attack)
    assert 2 ** 35 > 3 ** 15            # converge's sharpened TM optimum
    assert 3 ** 1875 < 2 ** 2972        # B2 table row A=3: G < 1888/10^4,
    #   since (3/4)*(2972/1875) - 1 == 1888/10000 exactly:
    assert Fr(3, 4) * Fr(2972, 1875) - 1 == Fr(1888, 10000)
    assert 3 ** 10000 > 2 ** 15849      # log2(3) > 1.5849
    # certified two-sided bracket for kappa* = 3/(3 log2 3 - 4):
    #   log2 3 < 2972/1875  =>  kappa* > 5625/1416 = 3.9724...
    #   log2 3 > 15849/10^4 =>  kappa* < 30000/7547 = 3.9750...
    ko_lo = Fr(3) / (3 * Fr(2972, 1875) - 4)
    ko_hi = Fr(3) / (3 * Fr(15849, 10000) - 4)
    assert Fr(39724, 10000) < ko_lo < ko_hi < Fr(39751, 10000)
    # (10/3) < kappa*: 30 log2 3 < 49  <=>  3^30 < 2^49
    assert 3 ** 30 < 2 ** 49
    rep["E_constants"] = "all certified"
    print("PASS E: constants -- kappa* identity exact; "
          "2^28>3^15, 2^35>3^22, 2^35>3^15, 3^1875<2^2972, 3^30<2^49; "
          f"kappa* in ({float(ko_lo):.5f}, {float(ko_hi):.5f})")


# ---------------------------------------------------------------- section F
def section_F(rep):
    """C5-gamma: TM depth-word complexity sits under the kappa* floor.

    p_d = p_theta (d = 2 + theta is a bijective letter recode).  Exact
    counts at n <= 512 on a 2^15-letter window, then the exact comparison
    p_d(n) < kappa* n  <=>  3^{3 p} < 2^{3n + 4p}.
    """
    n_letters = 1 << 15
    theta = [bin(i).count("1") & 1 for i in range(n_letters)]
    dstr = "".join(str(2 + t) for t in theta)
    tstr = "".join(str(t) for t in theta)
    rows = {}
    for n in (16, 64, 256, 512):
        pd = len({dstr[i:i + n] for i in range(n_letters - n + 1)})
        pt = len({tstr[i:i + n] for i in range(n_letters - n + 1)})
        assert pd == pt  # bijective recode
        # exact: p_d(n) < kappa* * n  <=>  3^{3 pd} < 2^{3n + 4 pd}
        assert 3 ** (3 * pd) < 2 ** (3 * n + 4 * pd), n
        rows[n] = {"p_d": pd, "ratio": round(pd / n, 4)}
    rep["F_tm_complexity"] = rows
    print("PASS F: TM subsumption, p_d(n)/n = "
          + ", ".join(f"{n}:{rows[n]['ratio']}" for n in rows)
          + " -- all under kappa* (exact comparison)")


def main():
    out = sys.argv[1]
    rng = random.Random(1353)
    rep = {"iteration": "135.3", "seat": "RESOLVE",
           "arithmetic": "exact int/Fraction, stdlib only"}
    J = 120
    rng2 = random.Random(9902)
    families = {
        "all_2": [2] * J,
        "all_3": [3] * J,
        "alternating_23": [2 + (i % 2) for i in range(J)],
        "tm_depths": [2 + (bin(i).count("1") & 1) for i in range(J)],
        "sparse_3s": [3 if i % 7 == 0 else 2 for i in range(J)],
        "random_a": [rng2.choice((2, 3)) for _ in range(J)],
        "random_b": [rng2.choice((2, 3)) for _ in range(J)],
    }
    section_A(families, rep)
    section_B(families, rep)
    section_C(rng, rep)
    section_D(rng, rep)
    section_E(rep)
    section_F(rep)
    with open(out, "w") as fh:
        json.dump(rep, fh, indent=2, sort_keys=True)
    print(f"PASS resolve_check: report -> {out}")


if __name__ == "__main__":
    main()
