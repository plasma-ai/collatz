"""Exact author diagnostics for the L527 source-interface audit.

No infinite integer orbit is asserted by finite parity realizers.
Uses exact arithmetic and no external inputs.
"""

from fractions import Fraction

from tools import Checker

checker = Checker(quiet=True)


def require(ok, name):
    if not checker.check(name, bool(ok)):
        raise RuntimeError(name)


def valuation2(x):
    require(x != 0, "x != 0")
    return (abs(x) & -abs(x)).bit_length() - 1


def schedule(count):
    return [
        (
            4 + (i + 1).bit_length() - 1 + i.bit_count() % 2,
            (4 + (i + 1).bit_length() - 1 + i.bit_count() % 2) // 2,
        )
        for i in range(1, count + 1)
    ]


def parity_word(blocks):
    return [bit for d, e in blocks for bit in [1] * d + [0] * e]


def affine(word, multiplier=3, constant=1):
    A, B, den = (1, 0, 1)
    for bit in word:
        if bit:
            B = multiplier * B + constant * den
            A *= multiplier
        den *= 2
    return (A, B, den)


def realizer(word, multiplier=3, constant=1):
    A, B, den = affine(word, multiplier, constant)
    n = -B * pow(A, -1, den) % den
    return n if n else den


def expansion(n, p=3):
    require(n >= 0, "n >= 0")
    digits = []
    while n:
        a = 2 * n % p
        digits.append(a)
        n = (2 * n - a) // p
    return digits


def evaluate(digits, p=3):
    return sum(
        (Fraction(a, 2) * Fraction(p, 2) ** i for i, a in enumerate(digits)),
        Fraction(0),
    )


def halve(digits, p=3):
    z, output, trace = (0, [], [])
    inv2 = pow(2, -1, p)
    for a in digits:
        b = (a - 2 * z) * inv2 % p
        zp = (2 * z + 2 * b - a) // p
        require(0 <= zp <= 2, "0 <= zp <= 2")
        require(2 * z + 2 * b == p * zp + a, "2 * z + 2 * b == p * zp + a")
        trace.append([z, a, b, zp])
        z = zp
        output.append(b)
    while output and output[-1] == 0:
        output.pop()
    return (output, z, trace)


def normalized_append_minus_one(digits):
    carry, output, trace = (0, [], [])
    for digit in [-1] + digits:
        total = 2 * carry + digit
        a = total % 3
        next_carry = (total - a) // 3
        trace.append([carry, digit, a, next_carry])
        carry = next_carry
        output.append(a)
    require(carry >= 0, "carry >= 0")
    output.extend(expansion(carry))
    while output and output[-1] == 0:
        output.pop()
    return (output, trace)


def orbit(n, count, multiplier=3, constant=1):
    values = [n]
    for _ in range(count):
        n = (multiplier * n + constant) // 2 if n % 2 else n // 2
        require(n > 0, "n > 0")
        values.append(n)
    return values


def check_word(word, n, multiplier=3, constant=1, rational_digits=True):
    A, B, den = affine(word, multiplier, constant)
    start, step_checks, half_checks = (n, 0, 0)
    for bit in word:
        require(n % 2 == bit, "n % 2 == bit")
        nxt = (multiplier * n + constant) // 2 if bit else n // 2
        if rational_digits:
            inp = expansion(n, multiplier)
            if bit:
                if constant == 1:
                    out = [1] + inp
                else:
                    require(
                        (multiplier, constant) == (3, -1),
                        "(multiplier, constant) == (3, -1)",
                    )
                    out, _ = normalized_append_minus_one(inp)
                require(
                    out == expansion(nxt, multiplier),
                    "out == expansion(nxt, multiplier)",
                )
            else:
                out, state, _ = halve(inp, multiplier)
                require(state == 0, "state == 0")
                require(
                    out == expansion(nxt, multiplier),
                    "out == expansion(nxt, multiplier)",
                )
                half_checks += 1
            step_checks += 1
        n = nxt
    require(den * n == A * start + B, "den * n == A * start + B")
    return {
        "steps_checked": len(word),
        "transducer_checks": step_checks,
        "halving_checks": half_checks,
        "end_bits": n.bit_length(),
    }


def fractional_parts(q):
    return {"numerator": str(q.numerator), "denominator": str(q.denominator)}


def periodic_pd(values, multiplier, constant, period_start, period):
    depths = [valuation2((multiplier - 2) * x + constant) for x in values]
    pd = []
    for k in range(period_start + period):
        lim = max(k, period_start) + period
        if all(
            (3 * depths[j] - 2 * (j - k) <= 3 * depths[k] for j in range(k, lim + 1))
        ):
            pd.append([k, values[k], depths[k]])
    return pd


def run():
    result = {
        "standing": "author diagnostics; finite realizers are not one infinite integer orbit"
    }
    translation_rows = []
    for j in [4, 8, 16, 32, 64, 128]:
        time = (1 << j) - 2
        value = time + 1
        require(valuation2(value + 1) == j, "valuation2(value + 1) == j")
        require(value.bit_length() == j, "value.bit_length() == j")
        translation_rows.append(
            {
                "j": j,
                "time": str(time),
                "value": str(value),
                "depth": j,
                "height_bits": value.bit_length(),
            }
        )
    result["degree_one_translation_control"] = translation_rows
    blocks = schedule(257)
    for (d, e), (dn, en) in zip(blocks, blocks[1:]):
        require(d >= 4 and e == d // 2, "d >= 4 and e == d // 2")
        require(-1 <= dn - d <= 2, "-1 <= dn - d <= 2")
        require(3 * (dn - d) - 2 * (d + e) < 0, "3 * (dn - d) - 2 * (d + e) < 0")
        require(3 * dn - 2 * e > 0, "3 * dn - 2 * e > 0")
        require(3 ** (2 * d) > 2 ** (3 * d), "3 ** (2 * d) > 2 ** (3 * d)")
    rows = []
    for block_count in [4, 8, 16, 32, 64, 128, 256]:
        word = parity_word(blocks[:block_count])
        n = realizer(word)
        A, B, den = affine(word)
        check_word(word, n, rational_digits=False)
        if block_count <= 16:
            check_word(word, n)
        i = block_count - 1
        K = sum((d + e for d, e in blocks[:i]))
        values = orbit(n, K)
        xi = values[-1]
        d, e = blocks[i]
        dn = blocks[i + 1][0]
        min_pd = (3 * dn - 2 * e + 4) // 5
        require(valuation2(xi + 1) == d, "valuation2(xi + 1) == d")
        exit_value = 3**d * (xi + 1) // (1 << d) - 1
        exit_digits = expansion(exit_value)
        require(exit_digits[:d] == [1] * d, "exit_digits[:d] == [1] * d")
        half_digits, half_state, carry_trace = halve(exit_digits)
        require(half_state == 0, "half_state == 0")
        require(
            half_digits == expansion(exit_value // 2),
            "half_digits == expansion(exit_value // 2)",
        )
        require(carry_trace[0] == [0, 1, 2, 1], "carry_trace[0] == [0, 1, 2, 1]")
        require(
            all((t == [1, 1, 1, 1] for t in carry_trace[1:d])),
            "all((t == [1, 1, 1, 1] for t in carry_trace[1:d]))",
        )
        rows.append(
            {
                "blocks": block_count,
                "N": len(word),
                "odd_steps": sum(word),
                "seed": str(n),
                "seed_bits": n.bit_length(),
                "last_anchor_time": K,
                "last_anchor_depth": d,
                "last_anchor_value_bits": xi.bit_length(),
                "min_pd_depth_in_last_run": min_pd,
                "carry_selfloops_at_last_exit": d - 1,
                "depth_over_height_bits": fractional_parts(
                    Fraction(d, xi.bit_length())
                ),
                "degree": 1,
                "ramification_index": 1,
                "multiplier_numerator_bits": A.bit_length(),
            }
        )
    result["irregular_h1"] = {
        "formula": "d_i=4+floor(log2(i+1))+popcount(i)%2; e_i=floor(d_i/2); i>=1",
        "initial_blocks": blocks[:20],
        "rows": rows,
    }
    seed_samples = []
    for N in [16, 32, 64, 128, 256, 512]:
        word = parity_word(blocks)[:N]
        n = realizer(word)
        seed_samples.append([N, str(n), n.bit_length()])
    for (N, a, _), (M, b, _) in zip(seed_samples, seed_samples[1:]):
        require(
            int(b) % (1 << N) == int(a) % (1 << N),
            "int(b) % (1 << N) == int(a) % (1 << N)",
        )
    result["compatible_prefix_seeds"] = seed_samples
    transducers = {}
    for p in [3, 5]:
        table = []
        for z in range(3):
            for a in range(p):
                b = (a - 2 * z) * pow(2, -1, p) % p
                zp = (2 * z + 2 * b - a) // p
                require(zp in [0, 1, 2], "zp in [0, 1, 2]")
                table.append([z, a, b, zp])
        transducers[str(p)] = table
        for n in range(1, 513):
            inp = expansion(n, p)
            require(evaluate(inp, p) == n, "evaluate(inp, p) == n")
            out, z, _ = halve(inp, p)
            require(z == 0, "z == 0")
            require(
                evaluate(out, p) == Fraction(n, 2), "evaluate(out, p) == Fraction(n, 2)"
            )
            if n % 2 == 0:
                require(out == expansion(n // 2, p), "out == expansion(n // 2, p)")
    result["halving_transducers"] = transducers
    result["finite_normalization_nonintegral_witness"] = {
        "input_msd": "2",
        "input_value": "1",
        "output_msd": "1",
        "output_value": "1/2",
        "terminal_state": 0,
    }
    suffix_rows = []
    for p, anchor in [(3, 27), (5, 7)]:
        for radius in [1, 2, 4, 8, 16]:
            first, second = (anchor, anchor + p**radius)
            w1, w2 = (expansion(first, p), expansion(second, p))
            padded1 = w1 + [0] * max(0, radius - len(w1))
            padded2 = w2 + [0] * max(0, radius - len(w2))
            require(
                padded1[:radius] == padded2[:radius],
                "padded1[:radius] == padded2[:radius]",
            )
            require(first % 2 != second % 2, "first % 2 != second % 2")
            out1, z1, _ = halve(w1, p)
            out2, z2, _ = halve(w2, p)
            require(z1 == z2 == 0, "z1 == z2 == 0")
            require(
                evaluate(out1, p).denominator == 2, "evaluate(out1, p).denominator == 2"
            )
            require(
                evaluate(out2, p).denominator == 1, "evaluate(out2, p).denominator == 1"
            )
            suffix_rows.append(
                {
                    "p": p,
                    "radius": radius,
                    "odd_input": str(first),
                    "even_input": str(second),
                    "same_padded_suffix": padded1[:radius],
                    "terminal_states": [z1, z2],
                    "output_denominators": [2, 1],
                }
            )
    result["boundary_sensitive_first_test"] = suffix_rows
    carry_rows = []
    for d in [2, 4, 8, 16, 32, 64, 128]:
        n = (1 << d) - 1
        even = 3**d - 1
        inp = [1] * d + expansion(n)
        require(inp == expansion(even), "inp == expansion(even)")
        out, z, trace = halve(inp)
        require(
            z == 0 and out == expansion(even // 2),
            "z == 0 and out == expansion(even // 2)",
        )
        require(trace[0] == [0, 1, 2, 1], "trace[0] == [0, 1, 2, 1]")
        require(
            all((t == [1, 1, 1, 1] for t in trace[1:d])),
            "all((t == [1, 1, 1, 1] for t in trace[1:d]))",
        )
        carry_rows.append(
            {
                "d": d,
                "seed": str(n),
                "nonzero_bulk_selfloops": d - 1,
                "successful_terminal_state": z,
            }
        )
    result["unbounded_carry_propagation"] = carry_rows
    potential_rows = []
    for radius in [1, 2, 4, 8]:
        d = radius + 4
        inp = [1] * d + expansion((1 << d) - 1)
        out, z, trace = halve(inp)
        require(z == 0, "z == 0")
        j = radius + 1
        before = (trace[j][0], tuple(inp[j - radius : j]), tuple(out[j - radius : j]))
        after = (
            trace[j][3],
            tuple(inp[j - radius + 1 : j + 1]),
            tuple(out[j - radius + 1 : j + 1]),
        )
        require(before == after, "before == after")
        potential_rows.append(
            {
                "radius": radius,
                "state_and_windows": before,
                "closed_edge": before == after,
                "strict_positive_coboundary_possible": before != after,
            }
        )
    result["local_potential_test"] = potential_rows
    n27 = orbit(27, 180)
    first_one = n27.index(1)
    actual_word = [n % 2 for n in n27[:-1]]
    result["actual_27"] = {
        "seed": 27,
        "first_one": first_one,
        "checks": check_word(actual_word, 27),
        "infinite_pd_through_first_cycle": periodic_pd(n27, 3, 1, first_one, 2),
    }
    controls = []
    for a, c, n, period in [(3, -1, 5, 3), (5, 1, 1, 5)]:
        values = orbit(n, 2 * period + 1, a, c)
        require(values[period] == n, "values[period] == n")
        word = [x % 2 for x in values[:period]]
        controls.append(
            {
                "a": a,
                "c": c,
                "seed": n,
                "cycle": values[:period],
                "clock": f"({a}-2)*x+({c})",
                "clock_depths": [valuation2((a - 2) * x + c) for x in values[:period]],
                "pd_in_cycle": periodic_pd(values, a, c, 0, period),
                "checks": check_word(word, n, a, c),
                "H1": False,
            }
        )
    control_word = parity_word(blocks[:8])
    for a, c in [(3, -1), (5, 1)]:
        n = realizer(control_word, a, c)
        check_word(control_word, n, a, c)
        vals = orbit(n, len(control_word), a, c)
        K = 0
        for d, e in blocks[:8]:
            require(
                valuation2((a - 2) * vals[K] + c) == d,
                "valuation2((a - 2) * vals[K] + c) == d",
            )
            K += d + e
        controls.append(
            {
                "a": a,
                "c": c,
                "irregular_prefix_seed": str(n),
                "prefix_length": len(control_word),
                "seed_bits": n.bit_length(),
                "status": "finite realizer only",
            }
        )
    five_prefix = orbit(7, 256, 5, 1)
    controls.append(
        {
            "a": 5,
            "c": 1,
            "seed": 7,
            "prefix_steps": 256,
            "last_value_bits": five_prefix[-1].bit_length(),
            "checks": check_word([x % 2 for x in five_prefix[:-1]], 7, 5, 1),
            "status": "actual finite orbit prefix; no divergence claim",
        }
    )
    result["controls"] = controls
    return result
