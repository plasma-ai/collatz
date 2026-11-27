"""Exact carry, cancellation, forcing, recoding and ancestor-price controls."""

from .obligations import require
from fractions import Fraction as F
from itertools import product
from .periodic_scales import deposit, periodic_residues

p, q = (243, 128)
known = [[307, 387], [136, 216]]


def factor(n):
    out = {}
    k = 2
    while k * k <= n:
        while n % k == 0:
            out[k] = out.get(k, 0) + 1
            n //= k
        k += 1
    if n > 1:
        out[n] = 1
    return out


def order(a, n):
    phi = n
    for prime in factor(n):
        phi = phi // prime * (prime - 1)
    ans = phi
    for prime in factor(phi):
        while ans % prime == 0 and pow(a, ans // prime, n) == 1:
            ans //= prime
    require(pow(a, ans, n) == 1, "pow(a, ans, n) == 1")
    return ans


def periodic_evasion():
    modulus = 4545401105
    T = order(q, modulus)
    rows = []
    for j in range(1, 4):
        d = 1 + j * T
        checks = []
        for n in range(1, 4):
            D = p**n - q**n
            for word in product([0, 1], repeat=n):
                C = deposit([172 - 36 * s for s in word])
                E = deposit([known[word[i]][word[(i + 1) % n]] for i in range(n)])
                residue = (pow(q, d, D) * E - 68 * C) % D
                require(residue == 0, "residue == 0")
                checks.append(
                    dict(
                        word="".join(map(str, word)),
                        source_deposit=C,
                        output_deposit=E,
                        modulus=D,
                        residue=residue,
                    )
                )
        rows.append(
            dict(
                j=j,
                anticipation_denominator_exponent=d,
                slope_numerator=68,
                checks=checks,
            )
        )
    return dict(modulus=modulus, order=T, rows=rows)


def native(z):
    return 3 * z // 2 if z % 2 == 0 else (z + 1) // 2


def valuation(z):
    return (z & -z).bit_length() - 1


def peak(z):
    d = valuation(z)
    return (z >> d) * 3**d


def bounded_run_prices():
    for B in range(2, 1025):
        require(
            max((peak(z) for z in range(2, B + 1))) == 3 ** (B.bit_length() - 1),
            "max((peak(z) for z in range(2, B + 1))) == 3 ** (B.bit_length() - 1)",
        )
    rows = []
    for r in [28, 29, 30, 448]:
        bounds = [r - 1]
        for _ in range(4):
            bounds.append(3 ** (bounds[-1].bit_length() - 1))
        best = (0, None, None, None)
        all_states = set()
        for u in range(2, r):
            z = u
            seen = set()
            runs = 0
            was_even = False
            t = 0
            while z not in seen:
                seen.add(z)
                all_states.add(z)
                if z % 2 == 0 and (not was_even):
                    runs += 1
                if z > best[0]:
                    best = (z, u, t, runs)
                if runs <= 4:
                    require(z <= bounds[max(runs, 0)], "z <= bounds[max(runs, 0)]")
                was_even = z % 2 == 0
                z = native(z)
                t += 1
        rows.append(
            dict(
                r=r,
                bounds=bounds,
                complete_bank_states=len(all_states),
                maximum=best[0],
                witness_original=best[1],
                witness_time=best[2],
                runs_started_at_witness=best[3],
            )
        )
    return rows


def inverse_bridge_log(x, kmax):
    if x % 3 == 1:
        return []
    ell = 0 if x % 3 == 0 else 1
    period = 2
    rows = []
    for k in range(1, kmax + 1):
        mod = 3**k
        require(
            (pow(2, ell, mod) * (x - 1) + 1) % mod == 0,
            "(pow(2, ell, mod) * (x - 1) + 1) % mod == 0",
        )
        u = F(2**k * (2**ell * (x - 1) + 1), 3**k) if ell <= 100 else None
        if u is not None:
            require(u.denominator == 1, "u.denominator == 1")
            y = int(u)
            for _ in range(k):
                require(y % 2 == 0, "y % 2 == 0")
                y = native(y)
            for _ in range(ell):
                require(y % 2 == 1, "y % 2 == 1")
                y = native(y)
            require(y == x, "y == x")
        rows.append(
            dict(
                k=k,
                least_zero_bridge=ell,
                smaller_ancestor=None if u is None else int(u),
            )
        )
        candidates = [ell + j * period for j in range(3)]
        ell = next(
            (
                a
                for a in candidates
                if (pow(2, a, 3 * mod) * (x - 1) + 1) % (3 * mod) == 0
            )
        )
        period *= 3
    return rows


def source_short_bridges():
    rows = []
    for w in product([0, 1], repeat=3):
        M = q**3
        r = 0
        for s in reversed(w):
            r = (q * r - (172 - 36 * s)) * pow(p, -1, M) % M
        r += M
        z = r
        for s in w:
            nxt = (p * z + 172 - 36 * s) // q
            k = 3 if s == 0 else 2
            ancestor = F(2**k * (2 * nxt - 1), 3**k)
            expected = F(9 * z + 4, 8) if s == 0 else F(27 * z + 8, 16)
            require(
                ancestor == expected and ancestor.denominator == 1,
                "ancestor == expected and ancestor.denominator == 1",
            )
            require(ancestor > z, "ancestor > z")
            rows.append(
                dict(
                    source=z,
                    symbol=s,
                    endpoint=nxt,
                    inverse_ones=k,
                    returned_source_prefix=int(ancestor),
                )
            )
            z = nxt
    return rows


def forcing_price():
    rows = []
    for R in [14, 224, 47120, 58100, 4333054444307495012356700]:
        z = R
        seen = set()
        P = F(1)
        zero = ones = 0
        c = 0
        while 9**c * 4 < 2 * R**2:
            c += 1
        while z not in seen:
            seen.add(z)
            if z % 2:
                zero += 1
                P *= F(z + 1, z)
            else:
                ones += 1
            z = native(z)
            require(P**2 <= zero + 1, "P ** 2 <= zero + 1")
            N = zero + ones
            if N % 7 == 0:
                require(
                    3 * ones >= 11 * (N // 7) - 3 * c,
                    "3 * ones >= 11 * (N // 7) - 3 * c",
                )
            require(
                F(z, R) * F(2) ** N / F(3) ** ones == P,
                "F(z, R) * F(2) ** N / F(3) ** ones == P",
            )
        repeat_time = zero + ones
        first_violation = None
        for extra in range(1, 201):
            if z % 2:
                zero += 1
                P *= F(z + 1, z)
            z = native(z)
            if P**2 > zero + 1:
                first_violation = repeat_time + extra
                break
        require(first_violation is not None, "first_violation is not None")
        rows.append(
            dict(
                original=R,
                distinct_prefix_length=repeat_time,
                paid_lower_cone_c=c,
                first_repeat_scope_violation=first_violation,
            )
        )
    y = F(14, 5)
    P = F(1)
    seen = set()
    zero = 0
    rational_failure = None
    for t in range(20):
        require(y not in seen, "y not in seen")
        seen.add(y)
        if y.numerator % 2:
            zero += 1
            P *= 1 + 1 / y
            y = (y + 1) / 2
        else:
            y = 3 * y / 2
        if P**2 > zero + 1:
            rational_failure = dict(
                t=t + 1, output=str(y), forcing_product=str(P), zeros=zero
            )
            break
    require(rational_failure, "rational_failure")
    return dict(ordinary=rows, rational_control=rational_failure)


def deep_formal_word():
    runs = [m.bit_length() for m in range(1, 33)]
    word = "".join(("1" * (5 * j) + "0" * (2 * j) for j in runs))
    modulus = 2 ** len(word)
    z = 0
    inv3 = pow(3, -1, modulus)
    for bit in reversed(word):
        z = (2 * z * inv3 if bit == "1" else 2 * z - 1) % modulus
    R = z + modulus
    z = R
    ones = zero = 0
    M = F(1)
    G = F(R)
    positions = []
    for t, bit in enumerate(word):
        require(int(z % 2 == 0) == int(bit), "int(z % 2 == 0) == int(bit)")
        positions.append(z)
        if bit == "1":
            ones += 1
            M *= F(3, 2)
        else:
            zero += 1
            M /= 2
            G += F(1, 2) / M
        z = native(z)
        require(z == M * G, "z == M * G")
        require(7 * ones >= 5 * (t + 1), "7 * ones >= 5 * (t + 1)")
        require(M**7 >= F(243, 128) ** (t + 1), "M ** 7 >= F(243, 128) ** (t + 1)")
        require(G - R <= F(7 * 243, 2 * 115), "G - R <= F(7 * 243, 2 * 115)")
    d = [valuation(y) for y in positions]
    start = 0
    group_rows = []
    for i, j in enumerate(runs[:-1]):
        end = start + 7 * j
        for t in range(start, end):
            lower = max(3 * d[t], 3 * d[end] - 2 * (end - t))
            require(5 * lower >= 33 * j, "5 * lower >= 33 * j")
        group_rows.append(
            dict(
                group=i + 1,
                run_parameter=j,
                start=start,
                end=end,
                full_depth_lower_times5=33 * j,
            )
        )
        start = end
    coupled = []
    for first in [0, 1]:
        c0 = 172 - 36 * first
        shift = next((k for k in range(13) if (128 * (R + k * modulus) + c0) % 13 == 0))
        U = R + shift * modulus
        source = (128 * U + c0) // 13
        z = source
        actual = []
        for block in range(20):
            bits = ""
            for _ in range(7):
                bits += "1" if z % 2 == 0 else "0"
                z = native(z)
            actual.append(bits)
            if bits not in ["1101110", "1110110"]:
                break
        require(
            actual[0] == ["1101110", "1110110"][first],
            "actual[0] == ['1101110', '1110110'][first]",
        )
        require(
            actual[-1] not in ["1101110", "1110110"],
            "actual[-1] not in ['1101110', '1110110']",
        )
        coupled.append(
            dict(
                initial_symbol=first,
                source_blocks=actual,
                first_failed_block=len(actual),
            )
        )
    initial_depths = []
    for w in product([0, 1], repeat=2):
        source = 0
        M = q * q
        for s in reversed(w):
            source = (q * source - (172 - 36 * s)) * pow(p, -1, M) % M
        source += M
        U = (13 * source - (172 - 36 * w[0])) // 128
        initial_depths.append(
            dict(source_word=list(w), output_residue=U % 128, depth=valuation(U))
        )
    require(
        max((row["depth"] for row in initial_depths)) == 4,
        "max((row['depth'] for row in initial_depths)) == 4",
    )
    return dict(
        groups=len(runs),
        native_prefix_length=len(word),
        finite_lift_bit_length=R.bit_length(),
        normalized_forcing_paid_by=str(F(7 * 243, 2 * 115)),
        groups_tested=group_rows,
        coupled_source_first_test=coupled,
        virtual_remainder_depths=initial_depths,
    )


def coupled_cancellation():

    def source_exit(shadow, cap=100):
        value = shadow
        legal = ["1101110", "1110110"]
        for block in range(cap):
            prefix = ""
            for j in range(7):
                bit = "1" if value.numerator % 2 == 0 else "0"
                prefix += bit
                if not any((w.startswith(prefix) for w in legal)):
                    return (7 * block + j, prefix)
                value = 3 * value / 2 if bit == "1" else (value + 1) / 2
        return (None, None)

    rows = []
    for source, code in [
        (463964, "01"),
        (572072, "100"),
        (42663920682412258583204444, "000011101000"),
    ]:
        z = source
        R = (13 * z - (172 - 36 * int(code[0]))) // 128
        y = R
        O = 0
        states = []
        for i, s in enumerate(code):
            Ri = (13 * z - (172 - 36 * int(s))) // 128
            alpha = F(3) ** (O - 5 * i)
            b = y - alpha * Ri
            B = F(3) ** (5 * i - O) * y - Ri
            require(
                alpha * Ri + b == y and alpha * B == b,
                "alpha * Ri + b == y and alpha * B == b",
            )
            dY = valuation(y)
            dR = valuation(Ri)
            shadow = (F(172 - 36 * int(s)) - 128 * B) / 13
            length, failed_prefix = source_exit(shadow)
            require(length is not None, "length is not None")
            shadow_bound = length - 7
            if i + 1 < len(code):
                require(dR <= 4, "dR <= 4")
                if dY > 4:
                    require(
                        b and b.denominator % 2 == 1 and (B.denominator % 2 == 1),
                        "b and b.denominator % 2 == 1 and (B.denominator % 2 == 1)",
                    )
                    require(
                        valuation(abs(b.numerator)) == dR,
                        "valuation(abs(b.numerator)) == dR",
                    )
                    require(
                        valuation(abs(B.numerator)) == dR,
                        "valuation(abs(B.numerator)) == dR",
                    )
            known_guard = 7 * (len(code) - i)
            if length < known_guard:
                require(dY <= shadow_bound, "dY <= shadow_bound")
            states.append(
                dict(
                    i=i,
                    source_value=z,
                    virtual_remainder=Ri,
                    output=y,
                    ones=O,
                    alpha=str(alpha),
                    b=str(b),
                    B=str(B),
                    output_depth=dY,
                    virtual_depth=dR,
                    joint_B_height=max(abs(B.numerator), B.denominator),
                    source_shadow=str(shadow),
                    shadow_binary_length=length,
                    shadow_depth_bound=shadow_bound,
                    failed_shadow_prefix=failed_prefix,
                    two_symbol_guard=i + 1 < len(code),
                )
            )
            for _ in range(7):
                O += int(y % 2 == 0)
                y = native(y)
                z = native(z)
        rows.append(dict(source=source, output=R, code=code, states=states))
    return rows


def switched_carry_price(coupled):
    residues = {(0, 0): 92, (0, 1): 16, (1, 0): 116, (1, 1): 40}

    def transition(K, B, a, b):
        value = (residues[a, b] + B) * pow(3**K, -1, 128) % 128
        E = O = 0
        bits = ""
        for t in range(7):
            even = value % 2 == 0
            bits += "1" if even else "0"
            if even:
                O += 1
                E *= 3
            else:
                E += 2**t
            value = native(value)
        newK = K + 5 - O
        D = 2 * (172 - 36 * a) - (172 - 36 * b)
        newB = F(243 * B + F(3) ** newK * E - D, 128)
        return dict(K=newK, B=str(newB), word=bits, E=E, ones=O)

    initial = {(a, b): transition(0, 0, a, b) for a, b in product([0, 1], repeat=2)}
    require(
        [
            (initial[pair]["K"], initial[pair]["B"])
            for pair in [(0, 0), (0, 1), (1, 0), (1, 1)]
        ]
        == [(0, "0"), (1, "1"), (1, "4"), (0, "0")],
        "[(initial[pair]['K'], initial[pair]['B']) for pair in [(0, 0), (0, 1), (1, 0), (1, 1)]] == [(0, '0'), (1, '1'), (1, '4'), (0, '0')]",
    )
    exceptional = {b: transition(1, 1, 1, b) for b in [0, 1]}
    require(
        exceptional[0]["B"] == "22" and exceptional[1]["B"] == "85",
        "exceptional[0]['B'] == '22' and exceptional[1]['B'] == '85'",
    )
    prices = []
    for row in coupled:
        r = row["source"]
        code = row["code"]
        m = next((i for i, s in enumerate(code) if s != code[0]))
        original_integer = 115 * r + 172 - 36 * int(code[0])
        paid_m = valuation(original_integer) // 7
        require(m == paid_m, "m == paid_m")
        delta = F(252, 115) / F(243, 128) ** (m + 1)
        for state in row["states"]:
            i = state["i"]
            B = F(state["B"])
            require(B >= 0, "B >= 0")
            if i >= m + 1:
                require(B / F(243, 128) ** i > delta, "B / F(243, 128) ** i > delta")
        tau = m if code[0] == "1" else m + 1
        cross_clock = None
        if tau < len(row["states"]):
            state = row["states"][tau]
            source_ceiling = (F(state["virtual_remainder"]) + F(208, 115)) / F(
                243, 128
            ) ** tau
            G = F(state["output"]) * F(2) ** (7 * tau) / F(3) ** state["ones"]
            gap = G - source_ceiling
            require(gap > delta, "gap > delta")
            cross_clock = dict(
                literal_output_time=7 * tau,
                full_future_source_ceiling=str(source_ceiling),
                actual_gap_above_source_ceiling=str(gap),
            )
        prices.append(
            dict(
                source=r,
                first_switch=m,
                paid_by_valuation=paid_m,
                normalized_intercept_floor=str(delta),
                cross_clock_first_test=cross_clock,
            )
        )
    return dict(
        initial_transitions={str(k): v for k, v in initial.items()},
        exceptional_transitions=exceptional,
        original_prices=prices,
    )


def rational_lag_control():
    """The same rational originals have bounded lag but growing exact height."""
    z = F(28, 5)
    y = F(14, 5)
    source_ones = 0
    output_ones = 0
    rows = []
    for t in range(1, 125):
        source_ones += int(z.numerator % 2 == 0)
        z = 3 * z / 2 if z.numerator % 2 == 0 else (z + 1) / 2
        if t > 1:
            output_ones += int(y.numerator % 2 == 0)
            y = 3 * y / 2 if y.numerator % 2 == 0 else (y + 1) / 2
        if t >= 4 and (t - 4) % 15 == 0:
            j = (t - 4) // 15
            K = source_ones - output_ones
            B = F(3) ** K * y - z
            w = (B - F(1, 5)) / F(3) ** K
            require(
                (z, y, K) == (F(51, 5), F(9, 5), 4 * j + 2),
                "fixed rational pair and both literal clocks",
            )
            require(
                w == F(9 * 3**K - 52, 5 * 3**K) and w.denominator == 5 * 3**K,
                "bounded ratio retains growing joint height",
            )
            rows.append(
                dict(
                    time=t,
                    K=K,
                    source=str(z),
                    output=str(y),
                    terminal_rational=str(w),
                    height=max(abs(w.numerator), w.denominator),
                )
            )
    return rows
