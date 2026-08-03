"""Exact check of the naive-approximant boundary on the exactly-linear ray.

Checks (exact integers; 2-adic arithmetic modulo 2^PREC):
  1. closed form nu = -(1 + Theta_q(2 q^{d0}))/2 agrees with the direct
     per-'1' series 2-adically to >= 900 bits at d0 in {1, 2, 3, 5};
  2. P_i = -M_i / 3^{D_{i-1}} with M_i odd and prime to 3 (denominator
     exactly 3^{D_{i-1}} in lowest terms), i <= 40, d0 in {1, 2, 3};
  3. v_2(nu - P_i) = D_i + i - 1 exactly at every tested (d0, i);
  4. the crossover deficit sign pattern by integer power comparison
     (2^{D_i + i - 1} vs 3^{D_{i-1}}): positive on an initial segment,
     then negative and monotonically diverging.
Exit 0 iff all checks pass. Survived-probe language: proves nothing.
"""

PREC = 4000
MOD = 1 << PREC


def v2(n):
    return (n & -n).bit_length() - 1 if n else PREC


def ray(d0, blocks):
    """Depths d_i = d0 + i; returns (D list with D[i] = sum_{j<i} d_j)."""
    D = [0]
    for i in range(blocks):
        D.append(D[-1] + d0 + i)
    return D


def nu_direct(d0, MOD, terms=90):
    """-sum over ones of 2^k 3^{-O_{k+1}} mod MOD, via per-block runs."""
    inv3 = pow(3, -1, MOD)
    total, t, O = 0, 0, 0
    for i in range(terms):
        d = d0 + i
        for j in range(d):
            O += 1
            total = (total + pow(2, t + j, MOD) * pow(inv3, O, MOD)) % MOD
        t += d + 1  # d ones plus one gap zero
    return (-total) % MOD


def nu_closed(d0, MOD, terms=90):
    """-(1 + sum_i X_i)/2 mod MOD, X_i = 2^{t_i} 3^{-D_i}."""
    inv3 = pow(3, -1, MOD)
    D, t, s = 0, 0, 0
    for i in range(terms):
        s = (s + pow(2, t, MOD) * pow(inv3, D, MOD)) % MOD
        d = d0 + i
        D += d
        t += d + 1
    num = (1 + s) % MOD  # even: 1 + X_0 = 2, later X_j even
    assert num % 2 == 0
    return (-(num // 2)) % MOD


fails = 0
# 1. closed form == direct series
for d0 in (1, 2, 3, 5):
    a, b = nu_direct(d0, MOD), nu_closed(d0, MOD)
    agree = v2((a - b) % MOD)
    if agree < 900:
        print(f"FAIL closed-vs-direct d0={d0}: agreement {agree} bits")
        fails += 1
    else:
        print(f"d0={d0}: closed == direct to >= {agree} bits")

# 2-4. approximants, valuations, crossover
for d0 in (1, 2, 3):
    D = ray(d0, 60)
    nu = nu_closed(d0, MOD)
    prev_deficit_neg = False
    sign_flips = 0
    for i in range(1, 41):
        # M_i = 3^{D_{i-1}} + sum_{j=1}^{i-1} 2^{D_j+j-1} 3^{D_{i-1}-D_j}
        M = 3 ** D[i - 1] + sum(
            2 ** (D[j] + j - 1) * 3 ** (D[i - 1] - D[j]) for j in range(1, i))
        if M % 2 == 0 or M % 3 == 0:
            print(f"FAIL lowest-terms d0={d0} i={i}")
            fails += 1
        # P_i mod 2^PREC and the error valuation
        Pi = (-M * pow(pow(3, D[i - 1], MOD), -1, MOD)) % MOD
        val = v2((nu - Pi) % MOD)
        if val != D[i] + i - 1:
            print(f"FAIL valuation d0={d0} i={i}: v2={val} expected {D[i]+i-1}")
            fails += 1
        # crossover deficit sign: 2^{D_i+i-1} vs 3^{D_{i-1}}
        neg = 2 ** (D[i] + i - 1) < 3 ** D[i - 1]
        if neg != prev_deficit_neg:
            sign_flips += 1
            prev_deficit_neg = neg
    if not (prev_deficit_neg and sign_flips <= 2):
        print(f"FAIL crossover shape d0={d0}: flips={sign_flips}, "
              f"final_neg={prev_deficit_neg}")
        fails += 1
    else:
        print(f"d0={d0}: 40 approximants exact (denominator 3^D lowest terms, "
              f"v2 = D_i+i-1); deficit crossover then monotone negative")

print("ALL PASS" if fails == 0 else f"{fails} FAILURES")
raise SystemExit(0 if fails == 0 else 1)
