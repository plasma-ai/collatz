"""Exact terminal-power families and adapted affine-return checks."""

from fractions import Fraction as F


def need(condition, message):
    if not condition:
        raise AssertionError(message)


def step(x, q=3, c=1):
    need(isinstance(x, int) and x > 0, "nonpositive or nonintegral state")
    return (q * x + c) // 2 if x % 2 else x // 2


def depth(x):
    need(x + 1 != 0, "infinite negative fixed-point depth")
    return ((x + 1) & -(x + 1)).bit_length() - 1


def envelope(x):
    # T^h(x)+1 <= (3/2)^h*(x+1).  For b=bit_length(x+1),
    # 3*d(T^h(x))-2*h < 0 at h>=13*b, since 3^39<2^62.
    need(3**39 < 2**62, "invalid all-positive full-envelope cutoff")
    value, y = 0, x
    for h in range(13 * (x + 1).bit_length() + 1):
        value = max(value, 3 * depth(y) - 2 * h)
        y = step(y)
    return value


def carry(word, q=3, c=1):
    odds, value = 0, 0
    for i, bit in enumerate(word):
        if bit == "1":
            value = q * value + c * 2**i
            odds += 1
    return odds, value


def power_exponent(center, odds):
    """Unique even exponent modulo 2*3^odds with 2^e=-center mod 3^(odds+1)."""
    need(center % 3 == 2, "wrong initial ternary class")
    exponent, modulus, period = 0, 3, 1
    for _ in range(odds):
        modulus *= 3
        candidates = [exponent + a * period for a in range(3)
                      if (pow(4, exponent + a * period, modulus) + center)
                      % modulus == 0]
        need(len(candidates) == 1, "ternary lift not unique")
        exponent = candidates[0]
        period *= 3
    return 2 * exponent


def terminal_family(center, word, j, output_center, witness_time):
    K, A = len(word) * j, word.count("1") * j
    e = power_exponent(center, A)
    need(0 < e < 8_000_000, "finite first-test allocation exceeded")
    power = 2**e
    u, remainder = divmod(power + center, 3**A)
    need(remainder == 0 and u % 2 == 1 and u % 3 == 0,
         "terminal congruence or odd positive multiplier")
    n = 2**K * u - center
    need(n % 12 == 7, "source minimum necessary residues")
    x, source_depths = n, []
    for bit in word * j:
        source_depths.append(depth(x))
        need(x % 2 == int(bit) and x >= n, "literal rising source prefix")
        x = step(x)
    need(x == power and x >= n, "unproved terminal power of two")
    # In the known tail it suffices to consider the endpoint (depth zero)
    # and the first state 1 (depth one); later repetitions are discounted.
    full_D = max([3 * d - 2 * t for t, d in enumerate(source_depths)]
                 + [-2 * K, 3 - 2 * (K + e)])
    need(full_D == 3 * depth(-center), "source full envelope changed")
    m = (n - output_center) // 2
    need(2 * m == n - output_center and 0 < m < n, "original output price")
    y, prefix = m, []
    for _ in range(witness_time):
        prefix.append(y % 2)
        y = step(y)
    expected_depth = K - witness_time - 1
    need(depth(y) == expected_depth, "delayed full-output lower bound")
    need(y == 3 * 2**expected_depth * u - 1, "explicit deep output state")
    row = dict(center=center, word=word, j=j, K=K, A=A, e=e,
               source_bits=n.bit_length(), source_full_D=full_D,
               source_prefix_depths=source_depths, no_forward_descent=True,
               output_center=output_center, output_prefix=prefix,
               witness_time=witness_time, output_depth=expected_depth,
               output_full_D_lower_bound=3 * expected_depth - 2 * witness_time,
               source_reaches_one_at=K + e)
    if center == 5:
        # This is a finite check, not an all-j assertion for the adapted map.
        row["adapted_center_5_full_D"] = envelope((n - 5) // 2)
        need(row["adapted_center_5_full_D"] == 6, "adapted first test changed")
    return row


def family_tests():
    return dict(
        fixed_half=[terminal_family(5, "110", j, 1, 3) for j in range(2, 7)],
        adapted_half=[terminal_family(17, "11110111000", j, 5, 5)
                      for j in (1, 2)])


def center_return_tests():
    counts, first = [], {1: None, 5: None, 17: None}
    for L in range(1, 17):
        groups = {}
        for mask in range(2**L):
            word = "".join(str((mask >> i) & 1) for i in range(L))
            A, C = carry(word)
            groups.setdefault(A, {})[C] = word
        row = dict(length=L)
        for center in first:
            count = 0
            for A, words in groups.items():
                for C, u in words.items():
                    Cv, rem = divmod(C + center * (3**A - 2**L), 2)
                    if rem or Cv not in words:
                        continue
                    v = words[Cv]
                    count += 1
                    if u != v and first[center] is None:
                        first[center] = dict(length=L, odds=A, u=u, v=v,
                                             cu=C, cv=Cv)
            row[str(center)] = count
        counts.append(row)
    need(first[5]["u"] == "11001110110"
         and first[5]["v"] == "11101110010", "first mixed offset-five return")
    return dict(complete_counts=counts, first_different_word_return=first)


def mixed_center_five_tests():
    base_u, base_v = "11001110110", "11101110010"
    A, C = carry(base_u)
    B, E = carry(base_v)
    need(A == B == 7 and 2 * E - C == 5 * (3**7 - 2**11),
         "mixed offset-five affine identity")
    need(3**7 > 2**11, "mixed block is not expanding")
    fixtures = []
    for code in ((5,), (6,), (5, 6), (6, 5)):
        u = "".join("110" * r + base_u for r in code)
        v = "".join("110" * r + base_v for r in code)
        extended = u + "1"
        odds, c = carry(extended)
        modulus = 2**len(extended)
        n = (-c * pow(3**odds, -1, modulus)) % modulus
        m = (n - 5) // 2
        need(n > 5 and 0 < m < n and 2 * m == n - 5, "ordinary strict price")
        x, y, xs, ys = n, m, [n], [m]
        for p, q in zip(u, v):
            need(x % 2 == int(p) and y % 2 == int(q), "literal output word")
            x, y = step(x), step(y)
            xs.append(x)
            ys.append(y)
        need(min(xs) >= n, "finite source descends")
        times, total = [], 0
        for r in code:
            total += 3 * r + 11
            times.append(total)
        returns = []
        for t in times:
            need(xs[t] - 2 * ys[t] == 5, "changed original at a return")
            returns.append(dict(t=t, input=xs[t], output=ys[t],
                                actual_full_D=envelope(ys[t])))
        fixtures.append(dict(code=list(code), n=n, m=m, price=str(F(m, n)),
                             input_word=u, output_word=v, returns=returns))
    for r in (5, 6):
        u = "110" * r + base_u
        need(all(3**u[:t].count("1") >= 2**t for t in range(1, len(u) + 1)),
             "homogeneous no-descent guard")
    return dict(u=base_u, v=base_v, cu=C, cv=E,
                multiplier=str(F(3**7, 2**11)), fixtures=fixtures,
                whole_language=["110", base_u], output_depth_bound=3,
                output_envelope_bound=9, arbitrary_H2_coverage=False)


def two_offset_counterexample():
    n = 43687
    m1, m5 = (n - 1) // 2, (n - 5) // 2
    values = [envelope(n), envelope(m1), envelope(m5)]
    need(values == [9, 28, 23], "two-offset envelope witness")
    x, delay = step(n), 1
    while x >= n:
        need(delay < 100, "first-descent witness not reached")
        x, delay = step(x), delay + 1
    need(delay == 21 and delay >= n.bit_length(), "finite rising-prefix witness")
    return dict(n=n, m1=m1, m5=m5, full_envelopes=values,
                first_forward_descent=delay, source_bitlength=n.bit_length(),
                refuted_bound="min(D((n-1)/2),D((n-5)/2)) <= D(n)+3")


def native_tests():
    rows = []
    for q, c, n in ((3, -1, 5), (3, -1, 17), (5, 1, 5)):
        x, xs, seen = n, [], {}
        while x not in seen:
            need(len(xs) < 100, "native cycle not closed")
            seen[x] = len(xs)
            xs.append(x)
            y = step(x, q, c)
            if x % 2:
                need((2 * y - c) % q == 0 and (2 * y - c) // q == x,
                     "native odd inverse congruence")
            else:
                need(2 * y == x, "native even inverse")
            x = y
        cycle = xs[seen[x]:]
        center = min(cycle)
        # A half map centered at a positive cycle minimum does not pay there;
        # at the smaller plus-five grand minimum it costs even more.
        trial = F(n + center, 2)
        need(trial >= n, "native fixed-center output improperly paid")
        rows.append(dict(q=q, c=c, n=n, cycle=cycle,
                         cycle_center=center, proposed_half_output=str(trial)))
    need(F(-7, 34).denominator == 34, "quinary 110-center calculation")
    for n in range(34):
        need(F(17 * n - 7, 34).denominator != 1,
             "quinary 110 half map unexpectedly integral")
    return rows
