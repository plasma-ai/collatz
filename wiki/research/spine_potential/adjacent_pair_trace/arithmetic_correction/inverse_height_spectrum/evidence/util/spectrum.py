"""Exact first tests for bounded inverse spectra and finite-conductor lifts."""

from collections import Counter
from fractions import Fraction as F


CHECKS = 0


def need(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise RuntimeError(message)


def step(x, multiplier=3, offset=1):
    return (multiplier * x + offset) // 2 if x % 2 else x // 2


def trace_to_repeat(m, multiplier=3, offset=1):
    seen, rows = {}, []
    x, odds, length = m, 0, 0
    while x not in seen:
        if length > 10000:
            raise RuntimeError("finite source certificate did not terminate")
        seen[x] = length
        rows.append((x, odds, length, F(2**length, multiplier**odds)))
        odds += x % 2
        x = step(x, multiplier, offset)
        length += 1
    return rows, seen[x], length, odds


def word_data(bits, multiplier=3):
    carry, odds = 0, 0
    for length, bit in enumerate(bits):
        if bit:
            carry = multiplier * carry + 2**length
            odds += 1
    return len(bits), odds, carry


def check_word(source, bits, multiplier=3, offset=1):
    x = source
    for bit in bits:
        need(x % 2 == bit, "actual word parity")
        x = step(x, multiplier, offset)
    length, odds, carry = word_data(bits, multiplier)
    need(2**length * x == multiplier**odds * source + offset * carry,
         "actual affine word")
    return x


def all_gain_words(max_odds, bound):
    """All word coefficients strictly below bound, with the stated odd cap."""
    # A coefficient bound bounds length once the odd count is capped.
    max_length = 0
    while F(2**(max_length + 1), 3**max_odds) < bound:
        max_length += 1
    out = []
    for length in range(max_length + 1):
        for mask in range(2**length):
            odds = mask.bit_count()
            if odds > max_odds or F(2**length, 3**odds) >= bound:
                continue
            bits = [(mask >> i) & 1 for i in range(length)]
            _, _, carry = word_data(bits)
            out.append((length, odds, carry))
    return out


def spectrum_from_finite_sources(y, budget, multiplier=3):
    """Complete here because every finitely bounded source is checked to cycle."""
    limit = (budget * y).numerator // (budget * y).denominator
    hits = []
    for m in range(1, limit + 1):
        rows, entry, end_time, end_odds = trace_to_repeat(m, multiplier)
        period = end_time - entry
        cycle_odds = end_odds - rows[entry][1]
        ratio = F(2**period, multiplier**cycle_odds)
        need(ratio > 1, "positive plus-cycle inverse cost increases")
        for x, odds, length, cost in rows:
            if x != y:
                continue
            while cost <= budget:
                hits.append((m, odds, length, str(cost)))
                if length < entry:
                    break
                odds += cycle_odds
                length += period
                cost *= ratio
    return hits


def run():
    global CHECKS
    CHECKS = 0
    # The actual 27 prefix: certify global coefficient optimality using the
    # finite physical-source bound, not a capped inverse-word search.
    rows27, _, _, _ = trace_to_repeat(27)
    first_dip = next(i for i, (_, _, _, c) in enumerate(rows27) if c > 1)
    need(first_dip == 59, "27 coefficient stopping time")
    max_height = max(c * y for y, _, _, c in rows27[:first_dip])
    cutoff = (max_height.numerator + max_height.denominator - 1) // max_height.denominator - 1
    sources = {m: trace_to_repeat(m) for m in range(1, cutoff + 1)}
    optimal = []
    for y, odds, length, cost in rows27[:first_dip]:
        height = cost * y
        smaller = []
        equal = []
        for m, (trajectory, entry, end_time, end_odds) in sources.items():
            if m >= height:
                continue
            cycle_ratio = F(2**(end_time-entry), 3**(end_odds-trajectory[entry][1]))
            need(cycle_ratio > 1, "later cycle hits cannot lower inverse cost")
            for z, alt_odds, alt_time, alt_cost in trajectory:
                if z == y:
                    if alt_cost < cost:
                        smaller.append((m, alt_time, alt_odds))
                    if alt_cost == cost:
                        equal.append((m, alt_time, alt_odds))
        need(not smaller, "27 prefix has no cheaper positive predecessor")
        optimal.append(dict(t=length, o=odds, y=y, cost=str(cost),
                            source_budget=str(height), equal=equal))

    # Lift the whole known 59-bit word. Every first 59 parities is exact,
    # and all prefixes t<59 retain their optimality through O_t+K odd steps.
    original_bits = [row[0] % 2 for row in rows27[:59]]
    lifted = []
    for K in (0, 1, 2, 4, 8, 16):
        source = 27 + 2**59 * 3**K
        x = source
        for t, bit in enumerate(original_bits):
            y0, odds, _, cost = rows27[t]
            need(x-y0 == 2**(59-t) * 3**(odds+K), "lifted endpoint difference")
            need((x-y0) % 3**(odds+K) == 0, "all competing conductors retained")
            need(x % 2 == bit, "complete lifted source prefix")
            x = step(x)
        need(x < source, "lift still has first ordinary descent at 59")
        lifted.append(dict(K=K, source=source, endpoint59=x,
                           scope="no cheaper word with P<=O_t+K at t<59"))

    # Small exhaustive inverse-word check of the endpoint-2 cylinder theorem.
    capped = []
    for K in range(1, 8):
        cap = K + 1
        words = all_gain_words(cap, F(2, 3))
        y = 2 + 3**cap
        for length, odds, carry in words:
            at2 = (2**length * 2 - carry) % 3**odds == 0
            at_y = (2**length * y - carry) % 3**odds == 0
            need(at2 == at_y, "full capped conductors agree")
            need(not at2, "no cheaper predecessor of endpoint 2")
        capped.append(dict(K=K, odd_cap=cap, gain_words=len(words), endpoint=y))

    # At one fixed endpoint, the critical coefficient budget gives finite
    # spectra. Repeated visits in a positive cycle are explicitly included.
    spectra = []
    for y, budget in ((2, F(1)), (2, F(2)), (5, F(1)), (23, F(1))):
        hits = spectrum_from_finite_sources(y, budget)
        need(bool(hits), "finite spectrum contains empty or original word")
        spectra.append(dict(endpoint=y, budget=str(budget), words=len(hits),
                            max_odd_count=max(h[1] for h in hits),
                            by_count=dict(sorted(Counter(h[1] for h in hits).items()))))

    # Ternary approximation can have arbitrarily good coefficients on genuine
    # positive words, while the required original source grows without bound.
    near_two = []
    for K in range(1, 7):
        for p in (2, 5, 10, 20, 40, 80):
            modulus = 2**(2*K-1)
            a = (2 * pow(3, -p, modulus)) % modulus
            if a == 0:
                a = modulus
            source = 2**p * a - 1
            bits = [1]*p + [b for _ in range(K-1) for b in (1, 0)] + [1]
            y = check_word(source, bits)
            length, odds, carry = word_data(bits)
            b = (3**p*a-2)//modulus
            cost = F(2**length, 3**odds)
            height = cost*y
            need(y == 2 + 3**K*b, "explicit endpoint in the fixed ternary cylinder")
            need((y-2) % 3**K == 0, "same K ternary digits as endpoint 2")
            need(height > source >= 2**(p+1)-1, "physical source budget escapes")
            if p == 80:
                need(cost < F(2, 3), "genuine gain beyond the capped odd count")
            near_two.append(dict(K=K, p=p, source=source, endpoint=y,
                                 coefficient=str(cost), physical_height=str(height)))

    # The positive +1 spectrum argument also holds for multiplier five; it
    # is not a three-specific divergence exclusion. The minus control fails.
    five = spectrum_from_finite_sources(2, F(16,25), multiplier=5)
    need(five == [(1, 2, 4, '16/25')], "five-map least-cost endpoint-2 word")
    for j in range(1, 13):
        bits = [1, 1, 0]*j
        need(check_word(5, bits, offset=-1) == 5, "minus-cycle repeated inverse words")
        need(F(2**(3*j), 3**(2*j)) == F(8,9)**j < 1,
             "minus endpoint admits infinitely many bounded-cost words")

    result = dict(checks=CHECKS, first_dip=first_dip,
                  optimal_prefix_source_cutoff=cutoff,
                  optimal_prefixes=optimal, lifted=lifted, capped=capped,
                  finite_spectra=spectra, near_two=near_two,
                  scope="Finite tests of exact inverse-spectrum identities and scoped failed suppliers; no no-divergence theorem.")
    return result
