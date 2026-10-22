"""Exact finite witnesses for ordered carry replacement.

From the repository root:
uv run --no-sync python \
wiki/research/spine_potential/reaching_one_iff_kills_l315/routes/\
keyhole_iff_program/keyhole_attack/carry_exchange/evidence/main.py

Check eight explicit joining controls, two progression lifts of each new
family, the 34-step prefix growth certificate and neighbor interpretation,
three successful and two obstructed different-prefix lifts, three monotone
and coordinated-insertion controls, terminal ternary valuations for no-00
prefixes of eligible odd seeds through 255 and length 24, the complete
initial-odd-prefix/inserted-zero filter at 27, a distributed odd-insertion
family and its exact affine state updates, the all-time one-step endpoint
failure at 9, the complete core-tracking failure at 495, affine reset
failures and boundary controls on odd-denominator rationals, the point-specific
111 -> 55 join, and negative-cycle shadows and their two exact resets,
the mixed no-00 same-count family and its inverse offset path,
the 111 -> 108 point join, a binary-cylinder lifting control,
129032 forward repetition cases, 23622 inverse endpoint cases,
1976 deep-run ternary separation cases, adaptive-pump joining controls,
and the complete terminating pd-reset control at 1263,
the earlier controls'
forward drops, three endpoint-order counterexamples, and all
seeds 1..27 through time 69 for the fixed-count obstruction.
Exact integer and rational arithmetic only; stdlib
and tools are the only dependencies. Default and --quick have the same
coverage and take a few seconds in the prepared environment. No files
are written. The proofs provide the all-parameter family identities and
the two-cycle continuation; this program tests no infinite H1 predicate.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def step(n: int) -> int:
    """Apply one actual shortcut Collatz step."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


def actual(n: int, length: int) -> tuple[str, int]:
    """Return the actual parity word and endpoint at the requested time."""
    bits = []
    for _ in range(length):
        bits.append(str(n % 2))
        n = step(n)
    return ''.join(bits), n


def carry(word: str) -> int:
    """Evaluate the carry sum independently of the orbit iteration."""
    positions = [i for i, bit in enumerate(word) if bit == '1']
    return sum(
        3 ** (len(positions) - j - 1) * 2**position
        for j, position in enumerate(positions)
    )


def rational_actual(seed: Fraction, length: int) -> tuple[str, Fraction]:
    """Follow actual branches of a rational with odd denominator."""
    bits = []
    value = seed
    for _ in range(length):
        if value.denominator % 2 == 0:
            raise ValueError('The rational branch domain needs an odd denominator')
        bit = value.numerator % 2
        bits.append(str(bit))
        value = (3**bit*value + bit)/2
    return ''.join(bits), value


def minus_one_completion(word: str) -> Fraction:
    """Compute the formal starting value ending at minus one."""
    return -Fraction(carry(word) + 2**len(word), 3**word.count('1'))


def first_drop(seed: int, length: int) -> tuple[int, int] | None:
    """Find the first strict drop within the specified finite prefix."""
    n = seed
    for time in range(1, length + 1):
        n = step(n)
        if n < seed:
            return time, n
    return None


def check_join(
    checks: Checker, n: int, m: int, w: str, v: str,
    source_carry: int, candidate_carry: int, endpoint: int,
) -> None:
    """Check a literal positive joining witness by sums and actual steps."""
    label = f'{n} -> {m}, lengths {len(w)},{len(v)}'
    checks.check(f'{label}: positive contraction', 0 < m < n)
    checks.check(f'{label}: binary words',
                 set(w) <= {'0', '1'} and set(v) <= {'0', '1'})
    checks.check(f'{label}: exact source word and endpoint',
                 actual(n, len(w)) == (w, endpoint))
    checks.check(f'{label}: exact candidate word and endpoint',
                 actual(m, len(v)) == (v, endpoint))
    checks.check(f'{label}: independent carry sums',
                 carry(w) == source_carry and carry(v) == candidate_carry)
    checks.check(f'{label}: both endpoint identities',
                 3**w.count('1') * n + source_carry == 2**len(w) * endpoint
                 and 3**v.count('1') * m + candidate_carry
                 == 2**len(v) * endpoint)


def check_mixed_exchanges(checks: Checker) -> None:
    """Replay mixed offsets, the all-parameter family's controls and its limits."""
    pairs = (
        (1, 3), (2, 3), (2, 2), (2, 1), (2, 1), (2, 4), (2, 2), (2, 2),
        (2, 1), (1, 1), (1, 1), (2, 1), (1, 1), (2, 1), (1, 1), (2, 1),
        (1, 1), (2, 1), (1, 1), (2, 1), (1, 1), (1, 2),
    )
    source = '11101101101101101110101010101010101'
    inner = '101111111111111101010001110100100'
    source_carry, inner_carry = 127025778097, 55292239231
    delta, offset = 0, Fraction(0)
    states = []
    for a, b in pairs:
        delta += b-a
        offset = (Fraction(2)**delta + 2**b*offset-1)/3
        states.append((delta, offset))
    checks.check('mixed exchange: exact inverse word reconstruction',
                 ''.join('1'+'0'*(a-1) for a, _ in reversed(pairs)) == source
                 and ''.join('1'+'0'*(b-1) for _, b in reversed(pairs)) == inner
                 and all(a in (1, 2) for a, _ in pairs))
    checks.check('mixed exchange: positive-to-negative dyadic offset path',
                 states[15] == (-1, Fraction(5, 2))
                 and states[16:] == [
                     (-1, Fraction(3, 2)), (-2, Fraction(3, 4)),
                     (-2, Fraction(1, 4)), (-3, Fraction(-1, 8)),
                     (-3, Fraction(-3, 8)), (-2, Fraction(-3, 4)),
                 ]
                 and all(c.denominator & (c.denominator-1) == 0
                         for _, c in states))
    checks.check('mixed exchange: base carry identity and source factorization',
                 carry(source) == source_carry and carry(inner) == inner_carry
                 and 4*inner_carry-source_carry == 3**23
                 and source == '111'+'011'*4+'0111'+'01'*8
                 and len(source) == 35 and source.count('1') == 22
                 and len(inner) == 33 and inner.count('1') == 22)
    checks.check('mixed exchange: base cylinder has the claimed residue',
                 (3**22*172927655+source_carry) % 2**35 == 0
                 and 172927655 == 8*21615957-1)
    minima = {}
    for length in (0, 1, 2, 3, 8):
        w, v = '1'*length+source, '00'+'1'*length+inner
        count, total = 22+length, 35+length
        cw = 3**22*(3**length-2**length)+2**length*source_carry
        cv = 4*(3**22*(3**length-2**length)+2**length*inner_carry)
        z = 21615957*pow(3**length, -1, 2**32) % 2**32
        z += ((pow(2, length+3, 3)-z) % 3)*2**32
        checks.check(f'mixed exchange L={length}: exact classes and carries',
                     len(w) == len(v) == total
                     and w.count('1') == v.count('1') == count
                     and '00' not in w
                     and carry(w) == cw and carry(v) == cv
                     and cv-cw == 3**(count+1)
                     and 3**length*z % 2**32 == 21615957
                     and pow(2, length+3, 3)*z % 3 == 1
                     and Fraction(cw, 3**count)
                     == 1+Fraction(2, 3)**length
                     * (Fraction(source_carry, 3**22)-1))
        source_positions = [i for i, bit in enumerate(w) if bit == '1']
        candidate_positions = [i for i, bit in enumerate(v) if bit == '1']
        shifts = [b-a for a, b in zip(source_positions, candidate_positions,
                                      strict=True)]
        checks.check(f'mixed exchange L={length}: both displacement signs',
                     min(shifts) < 0 < max(shifts))
        multiplier = Fraction(1)
        prefix_multipliers = []
        for bit in w:
            multiplier *= Fraction(3 if bit == '1' else 1, 2)
            prefix_multipliers.append(multiplier)
        minima[length] = min(prefix_multipliers)
        for lift in (0, 1):
            core = z+3*2**32*lift
            n = 2**(length+3)*core-1
            endpoint = (3**count*n+cw)//2**total
            check_join(checks, n, n-3, w, v, cw, cv, endpoint)
            checks.check(f'mixed exchange L={length}, q={lift}: source phase',
                         n % 3 == 0 and core % 2 == 1
                         and (n+1) % 2**(length+3) == 0
                         and (n+1) % 2**(length+4) != 0)
            if length >= 2:
                checks.check(f'mixed exchange L={length}, q={lift}: no drop',
                             minima[length] > 1
                             and first_drop(n, total) is None)
            if length == 2 and lift == 0:
                checks.check('mixed exchange: literal least-seed-compatible control',
                             core == 8592336365 and n == 274954763679
                             and endpoint == 565017009356
                             and cw == 665008410433 and cv == 1512297019876)
    checks.check('mixed exchange: exact prefix minima and pumping boundary',
                 minima[0] == Fraction(3**21, 2**34)
                 and minima[1] == Fraction(3**22, 2**35) < 1
                 and minima[2] == Fraction(3**23, 2**36) > 1
                 and minima[3] == minima[8] == Fraction(3, 2))
    reference = (minus_one_completion(source)+1)/4-1
    checks.check('mixed exchange: full rational functional join',
                 rational_actual(reference, len(inner))
                 == (inner, Fraction(-1)))
    ramp_prefix = '111011110'
    ramp_reference = (minus_one_completion(ramp_prefix)+1)/4-1
    first_word, before_even = rational_actual(ramp_reference, 1)
    second_word, after_even = rational_actual(before_even, 1)
    checks.check('mixed exchange: ramp reference crosses the invariant boundary',
                 first_word == '1' and second_word == '0'
                 and -2 < before_even < -1 and after_even > -1)
    point_word = '0011011111010110111011110100'
    check_join(checks, 111, 108, '1', point_word, 1, 2987308340, 167)
    checks.check('mixed exchange: shift-three join uses unequal count and time',
                 len(point_word) == 28 and point_word.count('1') == 18
                 and Fraction(3**18, 2**28)*(Fraction(2*167-1, 3)-3)
                 + Fraction(carry(point_word), 2**28) == 167)
    cylinder_word, x = '1110', 7
    exponent = next(e for e in range(18)
                    if (2**(4+e)*x-carry(cylinder_word)) % 27 == 0)
    for e in (exponent, exponent+18):
        seed = (2**(4+e)*x-carry(cylinder_word))//27
        checks.check(f'binary-cylinder lift: exact actual word, e={e}',
                     seed > x and actual(seed, 4+e)
                     == (cylinder_word+'0'*e, x))


def valuation_nonzero(value: int, prime: int) -> int:
    """Return a valuation, refusing the separate zero-defect case."""
    if value == 0:
        raise ValueError('Zero defects describe the periodic exception')
    value = abs(value)
    count = 0
    while value % prime == 0:
        value //= prime
        count += 1
    return count


def pump_period_bound(seed_bound: int) -> int:
    """Least positive L with 4^L >= 3^L times the strict seed bound."""
    length = 1
    while 4**length < 3**length * seed_bound:
        length += 1
    return length


def check_adaptive_pumping(checks: Checker) -> None:
    """Check exact pump guards, their boundary cases and retained controls."""
    traces = {m: actual(m, 28)[0] for m in range(1, 128)}
    period_bounds = {m: pump_period_bound(m+1) for m in traces}
    repetition_cases = 0
    repetition_failures = []
    budget_failures = []
    cycle_exceptions = set()
    terminal_cases = 0
    terminal_failures = []
    zero_sum_failures = []
    for length in range(1, 8):
        for bits in product('01', repeat=length):
            word = ''.join(bits)
            ones, constant = word.count('1'), carry(word)
            delta = 2**length-3**ones
            zero_sum = sum(2**j * 3**word[j+1:].count('1')
                           for j, bit in enumerate(word) if bit == '0')
            if delta+constant != zero_sum:
                zero_sum_failures.append(word)
            for seed in traces:
                defect = delta*seed-constant
                for repeats in range(1, 5):
                    size = length*repeats
                    is_actual = traces[seed][:size] == word*repeats
                    divisibility = defect % 2**size == 0
                    repetition_cases += 1
                    if divisibility != is_actual:
                        repetition_failures.append((seed, word, repeats))
                    if not is_actual:
                        continue
                    if defect == 0:
                        cycle_exceptions.add((seed, word))
                        continue
                    valid = 2**size <= abs(defect) < 3**length*(seed+1)
                    if repeats >= 2:
                        valid = (valid and length < period_bounds[seed]
                                 and size < 2*period_bounds[seed])
                    if not valid:
                        budget_failures.append((seed, word, repeats))
            if '0' not in word:
                continue
            if not 0 < zero_sum < 3**length:
                zero_sum_failures.append(word)
                continue
            beta = valuation_nonzero(zero_sum, 3)
            for depth in (length, length+1):
                for core in (1, 3, 5, 9):
                    endpoint = 3**depth*core-1
                    defect = delta*endpoint-constant
                    terminal_cases += 1
                    if (defect == 0 or beta >= length
                            or valuation_nonzero(defect, 3) != beta):
                        terminal_failures.append((word, depth, core))
    checks.check('adaptive pumps: complete forward grid has 129032 cases',
                 repetition_cases == 129032)
    checks.check('adaptive pumps: exact binary guard equals actual repetition',
                 not repetition_failures, str(repetition_failures[:5]))
    checks.check('adaptive pumps: all noncycle forward budgets hold',
                 not budget_failures, str(budget_failures[:5]))
    checks.check('adaptive pumps: cycle exceptions in the stated finite grid',
                 cycle_exceptions == {
                     (1, '10'), (1, '1010'), (1, '101010'),
                     (2, '01'), (2, '0101'), (2, '010101'),
                 })
    checks.check('adaptive pumps: positive zero sums equal D+C',
                 not zero_sum_failures, str(zero_sum_failures[:5]))
    checks.check('adaptive pumps: complete terminal grid has 1976 cases',
                 terminal_cases == 1976)
    checks.check('adaptive pumps: actual deep endpoints have the fixed valuation',
                 not terminal_failures, str(terminal_failures[:5]))

    endpoint_cases = 0
    endpoint_failures = []
    for length in range(1, 6):
        for bits in product('01', repeat=length):
            word = ''.join(bits)
            ones, constant = word.count('1'), carry(word)
            delta = 2**length-3**ones
            for repeats in range(1, 4):
                candidate = word*repeats
                size, count = len(candidate), candidate.count('1')
                candidate_carry = carry(candidate)
                for endpoint in range(1, 128):
                    numerator = 2**size*endpoint-candidate_carry
                    denominator = 3**count
                    is_integral = numerator % denominator == 0
                    phase = (delta*endpoint-constant) % denominator == 0
                    valid = is_integral == phase
                    if is_integral:
                        seed = numerator//denominator
                        valid = (valid and seed > 0 and actual(seed, size)
                                 == (candidate, endpoint))
                    endpoint_cases += 1
                    if not valid:
                        endpoint_failures.append((word, repeats, endpoint))
    checks.check('adaptive pumps: complete inverse grid has 23622 cases',
                 endpoint_cases == 23622)
    checks.check('adaptive pumps: ternary guard gives integral actual inverses',
                 not endpoint_failures, str(endpoint_failures[:5]))
    checks.check('adaptive pumps: literal period-bound values',
                 pump_period_bound(27) == 12 and pump_period_bound(111) == 17)
    long_word, _ = actual(3, 30)
    checks.check('adaptive pumps: one copy escapes the two-copy length bound',
                 len(long_word) > pump_period_bound(4)
                 and (2**30-3**long_word.count('1'))*3-carry(long_word) != 0)
    checks.check('adaptive pumps: the carry sign matters to the binary guard',
                 (-3-1) % 4 == 0 and (-3+1) % 4 != 0
                 and actual(3, 2) == ('11', 8))

    period = '111110100'
    word = period*2
    checks.check('adaptive pumps: retained mixed-period coefficients',
                 len(period) == 9 and period.count('1') == 6
                 and carry(period) == 697 and 2**9-3**6 == -217
                 and carry(word) == 864977)
    for parameter in (0, 1, 2, 3652):
        source = 97959+354294*parameter
        seed = 72479+262144*parameter
        endpoint = 146939+531441*parameter
        check_join(checks, source, seed, '1', word, 1, 864977, endpoint)
        checks.check(f'adaptive pump family: source interface q={parameter}',
                     source % 3 == 0 and first_drop(source, 1) is None
                     and 177147*seed == 131072*source-244635)
    checks.check('adaptive pumps: literal depth-twelve source in the family',
                 valuation_nonzero(1293979647+1, 2) == 12
                 and 1293979647 == 97959+354294*3652)
    for source in (9, 27, 81, 117):
        endpoint = step(source)
        checks.check(f'adaptive pumps: fixed period rejects source {source}',
                     valuation_nonzero(-217*endpoint-697, 3) == 2)

    states = []
    value = 1263
    while value not in states and len(states) < 1000:
        states.append(value)
        value = step(value)
    cycle_ok = (len(states) == 113 and states[111:] == [2, 1]
                and value == 2 and step(1) == 2)
    checks.check('adaptive switches: reset witness reaches its exact two-cycle',
                 cycle_ok)
    checks.check('adaptive switches: exact replenishing reset and source growth',
                 states[:6] == [1263, 1895, 2843, 4265, 6398, 3199]
                 and all(y > states[0] for y in states[1:6])
                 and 81*79+1 == 256*25)
    depths = [valuation_nonzero(y+1, 2) for y in states]
    for time in (0, 5):
        scores = [3*depths[j]-2*(j-time) for j in range(time, len(states))]
        checks.check(f'adaptive switches: complete pd decision at time {time}',
                     cycle_ok and max(scores) == 3*depths[time]
                     and depths[time] == (4 if time == 0 else 7))
    checks.check('adaptive switches: both depth and bit length increase',
                 depths[5] > depths[0]
                 and states[5].bit_length() > states[0].bit_length())


def main() -> int:
    """Replay the retained witnesses and finite parts of the scope proofs."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    check_mixed_exchanges(checks)
    check_adaptive_pumping(checks)
    controls = (
        (5, 4, '100', '001', 1, 4, 2),
        (3, 2, '11000', '01010', 5, 14, 1),
        (13, 10, '100100', '010001', 11, 38, 2),
        (75, 68, '11010000', '00101001', 23, 212, 8),
        (1901874043, 633958015,
         '110110101110110101010110110101',
         '111111101111111101011000100100',
         6218214599, 3893691665, 2058665195),
        (9203023867, 1022558207,
         '110110110110110101010110110101',
         '111111111111111101011000100100',
         6014141255, 10663187123, 9961724306),
        (29023002619, 9674334207,
         '1101101101101011010110110110110101',
         '1111111111111011101101011000100100',
         160921024637, 98158905419, 53013941237),
        (11843133435, 5921566719,
         '1101101101101011010110110110110101',
         '111111111111011101101011000100100',
         160921024637, 33388922905, 21632881628),
    )
    for row in controls:
        check_join(checks, *row)

    for q in (1, 2):
        check_join(checks, 75 + 256*q, 68 + 256*q,
                   '11010000', '00101001', 23, 212, 8 + 27*q)
        check_join(checks, 1901874043 + 3*2**30*q, 633958015 + 2**30*q,
                   controls[4][2], controls[4][3],
                   6218214599, 3893691665, 2058665195 + 3**20*q)
        check_join(checks, 9203023867 + 9*2**30*q, 1022558207 + 2**30*q,
                   controls[5][2], controls[5][3],
                   6014141255, 10663187123, 9961724306 + 3**21*q)
        check_join(checks, 29023002619 + 3*2**34*q, 9674334207 + 2**34*q,
                   controls[6][2], controls[6][3],
                   160921024637, 98158905419, 53013941237 + 3**23*q)
        check_join(checks, 11843133435 + 2**34*q, 5921566719 + 2**33*q,
                   controls[7][2], controls[7][3],
                   160921024637, 33388922905, 21632881628 + 3**22*q)

    w, v = controls[4][2:4]
    checks.check('count increase escapes the rightward no-00 class',
                 '00' not in w and w.startswith('110')
                 and w.count('1') == 19 and v.count('1') == 20
                 and carry(v) - carry(w) == -2 * 3**19
                 and 1901874043 % 3 == 1)
    w, v = controls[5][2:4]
    checks.check('positive carry and two extra ones without source 00',
                 '00' not in w and w.startswith('110')
                 and w.count('1') == 19 and v.count('1') == 21
                 and carry(v) - carry(w) == 4 * 3**19
                 and 9203023867 % 9 == 4)

    for seed, length, expected in (
        (75, 8, (5, 64)),
        (1901874043, 30, (8, 1805294503)),
        (9203023867, 30, (21, 6996437371)),
    ):
        checks.check(f'earlier control {seed} has the named forward drop',
                     first_drop(seed, length) == expected)
    predecessor = (8*9203023867 - 5) // 9
    checks.check('positive-carry base already has a smaller direct ancestor',
                 0 < predecessor < 9203023867
                 and actual(predecessor, 3) == ('110', 9203023867))

    n, _, w, v, _, _, endpoint = controls[6]
    odd_count = 0
    multipliers_ok = True
    equality_times = []
    for time, bit in enumerate(w, 1):
        odd_count += int(bit)
        comparison = 3**odd_count * 524288 - 531441 * 2**time
        multipliers_ok &= comparison >= 0
        if comparison == 0:
            equality_times.append(time)
    checks.check('34-step family: exact lower multiplier at every prefix',
                 multipliers_ok and equality_times == [19]
                 and 531441 > 524288)
    checks.check('34-step base: no forward drop and no source 00',
                 first_drop(n, len(w)) is None and '00' not in w
                 and w.startswith('110') and n % 9 == 7)
    checks.check('34-step base: equal-count join with the larger neighbor n+3',
                 actual(n + 3, len(w)) == ('0' + v[1:], endpoint)
                 and ('0' + v[1:]).count('1') == w.count('1')
                 and carry(v) - carry(w) == -2 * 3**22)

    n, m, w, v, _, _, endpoint = controls[7]
    checks.check('shorter replacement: equal counts and carry deficit three',
                 len(w) == 34 and len(v) == 33
                 and w.count('1') == v.count('1') == 22
                 and carry(w) - 2*carry(v) == 3 * 3**22
                 and 2*m == n + 3)
    checks.check('shorter replacement: divisible-by-three source with no drop',
                 n % 3 == 0 and n.bit_length() == 34
                 and w == controls[6][2] and first_drop(n, 34) is None)
    checks.check('shorter replacement: inserting the even step recovers neighbor',
                 actual(n + 3, 34) == ('0' + v, endpoint))

    prefix_lifts = (
        (1, 59240086186, 236960344743, 105315708775,
         353223108883, 1130462899051, 649254073808),
        (3, 766314224602, 12261027593631, 4305655780479,
         1883608329667, 774518302652587, 75587224420100),
        (5, 149599638658954, 9574376874173055, 2656549487822847,
         11770876365883, 502582931426344051, 132805042470884936),
    )
    base_n, base_m, base_w, base_v, _, _, base_x = controls[7]
    for d, z, n, m, source_carry, candidate_carry, endpoint in prefix_lifts:
        w = '1' * d + base_w
        v = '1' * (2*d) + '10' * d + base_v
        check_join(checks, n, m, w, v, source_carry, candidate_carry, endpoint)
        label = f'different prefix lift d={d}'
        q, remainder = divmod(1 + 3**d*z - base_m, 2**33)
        checks.check(f'{label}: exact binary and ternary congruences',
                     q >= 0 and remainder == 0
                     and (4**d*z + 2) % 3**(2*d) == 0)
        checks.check(f'{label}: exact parameter formulas',
                     n == 2**(d+1)*z - 1
                     and m + 1 == 2**(2*d)*(4**d*z + 2) // 3**(2*d)
                     and endpoint == base_x + 3**22*q
                     and actual(n, d) == ('1'*d, base_n + 2**34*q))
        h, a = 3*d - 1, 2*d
        t = 3**(2*d) - 2**(3*d-1) - 2**(2*d+1)
        checks.check(f'{label}: count-time scaling and sign',
                     len(v) - len(w) == h
                     and v.count('1') - w.count('1') == a
                     and candidate_carry - 2**h*source_carry
                     == 3**w.count('1')*t
                     and 3**a*m == 2**h*n - t
                     and (t == -3 if d == 1 else t > 0))
        checks.check(f'{label}: long initial odd run and hard source phase',
                     (n + 1) % 2**(d+2) == 0
                     and (n + 1) % 2**(d+3) != 0
                     and n % 3 == 0 and '00' not in w
                     and first_drop(n, len(w)) is None)
        checks.check(f'{label}: normalized carry identity',
                     source_carry == 3**22*(3**d - 2**d)
                     + 2**d*carry(base_w))
        if d >= 2:
            checks.check(f'{label}: normalized carry below three',
                         source_carry < 3**(w.count('1') + 1))

    for d, z, n, candidate in (
        (3, 44759718874, 716155501983, 1909748005291),
        (5, 57467346826, 3677910196863, 39231042099883),
    ):
        q, remainder = divmod(1 + 3**d*z - base_m, 2**33)
        w, v = '1'*d + base_w, '1' + '10'*d + base_v
        endpoint = base_x + 3**22*q
        checks.check(f'prefix-lift obstruction d={d}: exact source',
                     q >= 0 and remainder == 0
                     and n == 2**(d+1)*z - 1 and n % 3 == 0
                     and actual(n, len(w)) == (w, endpoint)
                     and first_drop(n, len(w)) is None)
        checks.check(f'prefix-lift obstruction d={d}: ternary valuation one',
                     (4**d*z + 2) % 9 == 3)
        checks.check(f'prefix-lift obstruction d={d}: no contraction at k=d',
                     candidate == 2*(4**d*z + 2)//3 - 1
                     and candidate > n
                     and actual(candidate, len(v)) == (v, endpoint))
        checks.check(f'prefix-lift obstruction d={d}: no contraction for k<d',
                     1 + 3**d*z > n and 3**d > 2**(d+1))

    comparisons = (
        (249, 248, '10110110', '00011111', 238, 242),
        (505, 504, '10110110', '00011111', 481, 485),
        (679, 677, '1110110110', '1000111111', 1453, 1457),
    )
    for n, m, w, v, x, y in comparisons:
        checks.check(f'endpoint-order failure at {n},{m}',
                     n > m and x < y and '00' not in w
                     and len(w) == len(v) and w.count('1') == v.count('1')
                     and actual(n, len(w)) == (w, x)
                     and actual(m, len(v)) == (v, y))

    for row in (
        (13, 3, '100', '1', 1, 1, 5),
        (298935, 147455, '11', '1'*14 + '0'*6,
         5, 3**14-2**14, 672605),
        (20701287, 18153471, '111', '1'*16 + '00' + '1' + '0'*6,
         19, 129205699, 69866846),
    ):
        check_join(checks, *row)
    checks.check('one insertion: exact intermediate state and both guards',
                 64*298935 + 36 == 3**12*36
                 and 147455 + 1 == 2**12*36
                 and (2**6-1) % 3**2 == 0
                 and 3**12 > 2**18 and 2**12 <= 298935)
    a, b, source_length, q, r, g, h = 5, 1, 2, 2, 1, 2, 6
    defect = (2**(g+h)-1)*3**r*a + 2**(source_length+g)*(2**h-1)*b
    half_defect = (2**h-1)//3**r
    checks.check('two insertions: exact coupled defect and earlier-site failure',
                 defect == 179*3**(q+r)
                 and (2**g-1) % 3**q != 0
                 and (2**h-1) % 3**r == 0
                 and (2**g*(2**h*a + 2**source_length*half_defect)-a)
                 % 3**q == 0)
    checks.check('two insertions: initial contraction and exact intermediate state',
                 256*20701287 + 180 == 3**14*1108
                 and 18153471 + 1 == 2**14*1108
                 and 3**14 > 2**22 and 2**14 <= 20701287)
    checks.check('insertion controls: divisible sources and no displayed forward drop',
                 298935 % 3 == 0 and 20701287 % 3 == 0
                 and first_drop(298935, 2) is None
                 and first_drop(20701287, 3) is None)

    insertion_survivors = []
    no_insertion_hits = []
    for e in range(1, (27).bit_length()):
        for m in range(1, 27):
            initial_word, y = actual(m, e)
            if initial_word != '1'*e:
                continue
            if y == 27:
                no_insertion_hits.append((m, e))
            for inserted in range(1, e):
                if 3**e > 2**(e+inserted) and y >= 2**inserted*27:
                    insertion_survivors.append((m, e, inserted, y))
    checks.check('27 initial-odd-prefix family: no direct all-odd ancestor',
                 not no_insertion_hits)
    checks.check('27 initial-odd-prefix family: complete size-filter survivors',
                 insertion_survivors == [(23, 3, 1, 80), (15, 4, 1, 80)])
    checks.check('27 initial-odd-prefix family: every survivor needs two zeros',
                 all(inserted == 1 and y != 27 and y//2 != 27
                     and y % 2 == 0 and (y//2) % 2 == 0
                     for _, _, inserted, y in insertion_survivors))

    valuation_cases = 0
    valuation_ok = True
    for seed in range(1, 256, 2):
        if seed % 3 == 2:
            continue
        for length in range(1, 25):
            w, endpoint = actual(seed, length)
            if '00' in w:
                break
            terminal_run = len(w) - len(w.rstrip('1'))
            value, valuation = endpoint + 1, 0
            while value % 3 == 0:
                value //= 3
                valuation += 1
            valuation_ok &= valuation == terminal_run
            valuation_cases += 1
    checks.check('monotone edit boundary: every specified terminal valuation',
                 valuation_ok and valuation_cases == 520)

    distributed_word = '111110111110000'
    for q in (0, 1, 2):
        check_join(checks, 19875 + 39366*q, 16543 + 32768*q,
                   '1', distributed_word, 1, 64777, 29813 + 59049*q)
    checks.check('distributed insertion: exact scaling and source phase',
                 carry(distributed_word) - 2**14 == 3*16131
                 and 3**9*16543 == 2**14*19875 - 16131
                 and (19875 - 192) % 3**9 == 0
                 and 19875 % 3 == 0 and 3**9 > 2**14)
    checks.check('distributed insertion: new ones do not fit in one initial run',
                 distributed_word.count('1') - 1 == 9
                 and distributed_word.count('0') == 5
                 and len(distributed_word) - len(distributed_word.lstrip('1'))
                 == 5 < 9)

    # Match the source's sole 1 at candidate position six. Compare the
    # incremental affine state with independent carry sums at every cut.
    slope, offset = Fraction(1), Fraction(0)
    source_prefix = candidate_prefix = ''
    inserted_ones = inserted_zeros = 0
    insertion_slopes = {slope}
    affine_ok = True
    for position, letter in enumerate(distributed_word):
        bit = int(letter)
        if position == 6:
            source_prefix += letter
            offset = (3**bit*offset + (1-slope)*bit)/2
        else:
            slope, offset = 3**bit*slope/2, (3**bit*offset + bit)/2
            inserted_ones += bit
            inserted_zeros += 1-bit
            insertion_slopes.add(slope)
        candidate_prefix += letter
        source_scale = Fraction(3**source_prefix.count('1'), 2**len(source_prefix))
        candidate_scale = Fraction(3**candidate_prefix.count('1'),
                                   2**len(candidate_prefix))
        source_shift = Fraction(carry(source_prefix), 2**len(source_prefix))
        candidate_shift = Fraction(carry(candidate_prefix), 2**len(candidate_prefix))
        affine_ok &= slope == candidate_scale/source_scale
        affine_ok &= offset == candidate_shift-slope*source_shift
        affine_ok &= slope == Fraction(3**inserted_ones,
                                       2**(inserted_ones+inserted_zeros))
    checks.check('distributed insertion: every affine alignment cut', affine_ok)
    checks.check('distributed insertion: exact terminal state and distinct slopes',
                 (slope, offset) == (Fraction(19683, 16384), Fraction(22547, 16384))
                 and len(insertion_slopes) == 15)
    checks.check('distributed insertion: the first extra odd inverse leaves its shadow',
                 29813 == 3*9938-1 and 9938 % 3 != 0
                 and (2*(16*29813)-1)//3 == 318005 == 2**5*9938-11
                 and 318005 % 3 == 2 and (-11) % 3 != 2
                 and actual(212003, 6) == ('110000', 29813))

    small_states = list(range(1, 9))
    avoids_endpoint = True
    for time in range(12):
        avoids_endpoint &= 14 not in small_states
        if time < 11:
            small_states = [step(value) for value in small_states]
    checks.check('9 one-step endpoint: complete smaller-seed comparison through 11',
                 step(9) == 14 and avoids_endpoint
                 and all(value in (1, 2) for value in small_states))

    core_source_word = '1111011101110'
    checks.check('core-tracking control: exact three deep runs and no forward drop',
                 actual(495, len(core_source_word)) == (core_source_word, 3577)
                 and first_drop(495, len(core_source_word)) is None
                 and 495 % 9 == 0)
    checks.check('core-tracking control: actual run starts and integer cores',
                 actual(495, 5)[1] == 1255 == 2**3*157-1
                 and actual(495, 9)[1] == 2119 == 2**3*265-1)
    checks.check('core-tracking control: half-neighbor reaches the first core',
                 247 == (495-1)//2
                 and actual(247, 7) == ('1110010', 157)
                 and actual(1256, 3) == ('000', 157))
    core_future = [247]
    for _ in range(32):
        core_future.append(step(core_future[-1]))
    checks.check('core-tracking control: complete future never reaches the next core',
                 core_future[-1] == 1 and 1 not in core_future[:-1]
                 and 265 not in core_future and 157 in core_future
                 and step(1) == 2 and step(2) == 1)

    # These are finite controls of the rational reset argument. The
    # all-length failure and the infinite H1 word are proved in prose.
    for word, a, h in (
        ('1110', 0, -1),
        ('11111110', 2, -4),
        ('11101110', 0, -1),
        ('111011110111110', 0, -1),
    ):
        depth = len(word) - len(word.lstrip('1'))
        slope = Fraction(2)**h * Fraction(3)**a
        reference = slope*(minus_one_completion(word)+1)-1
        bits, before_even = rational_actual(reference, depth+h)
        even_bit, after_even = rational_actual(before_even, 1)
        checks.check(f'affine reset: forced escape for {word}, {a},{h}',
                     bits == '1'*(depth+h) and even_bit == '0'
                     and -2 < before_even < -1 and after_even > -1)
    checks.check('affine reset: consecutive-zero boundary admits a reset',
                 minus_one_completion('100') == -3
                 and rational_actual((minus_one_completion('100')-1)/2, 1)
                 == ('0', Fraction(-1)))
    checks.check('affine reset: zero exponent-sum boundary admits a join',
                 rational_actual(Fraction(2, 3)*(minus_one_completion('110')+1)-1, 4)
                 == ('1110', Fraction(-1))
                 and actual(11, 3) == ('110', 13)
                 and actual(7, 4) == ('1110', 13))

    point_word = '111001111010110111011110100'
    check_join(checks, 111, 55, '1', point_word, 1, 1106233681, 167)
    point_scale = Fraction(3**point_word.count('1'), 2**len(point_word))
    point_slope = point_scale/3
    point_offset = Fraction(carry(point_word), 2**len(point_word))-2*point_scale/3
    checks.check('point join: actual positive fixed point without minus-one reset',
                 point_word.count('1') == 18 and len(point_word) == 27
                 and point_slope == Fraction(129140163, 134217728)
                 and point_offset == Fraction(847953355, 134217728)
                 and point_slope*167 + point_offset == 167
                 and point_offset-point_slope == Fraction(89851649, 16777216)
                 and 111 % 3 == 0 and 112 % 16 == 0 and 112 % 32 != 0)

    checks.check('negative cycle: exact reference word',
                 rational_actual(Fraction(-5), 3) == ('110', Fraction(-5)))
    for r, core in ((1, 1), (2, 3), (3, 5)):
        n = 2**(3*r)*core-1
        x, y = 27**r*core-1, 9**r*core-5
        checks.check(f'negative-cycle shadow: actual paths at {r},{core}',
                     0 < n-4 < n
                     and actual(n, 3*r) == ('1'*(3*r), x)
                     and actual(n-4, 3*r) == ('110'*r, y)
                     and x > y > 0 and y+5 == Fraction(x+1, 3**r))
    for r, word, endpoint in ((1, '0001', 0), (2, '1010', -1)):
        reference = -(5+Fraction(1, 3**r))/2
        checks.check(f'negative-cycle reset: rational phase {r}',
                     rational_actual(reference, 4) == (word, Fraction(endpoint)))
    for n, source, candidate, x, y in (
        (615, '1110', '11000001', 1039, 65),
        (3519, '1111110', '11011001010', 20047, 1252),
    ):
        checks.check(f'negative-cycle reset: actual distinct endpoints at {n}',
                     actual(n, len(source)) == (source, x)
                     and actual(n-4, len(candidate)) == (candidate, y)
                     and 0 < y < x and n % 3 == 0
                     and (x+1) % 16 == 0 and (x+1) % 32 != 0
                     and first_drop(n, len(source)) is None)
    checks.check('negative-cycle reset: the two affine identities',
                 carry('1110') == 19 and carry('11000001') == 143
                 and carry('1111110') == 665 and carry('11011001010') == 1661
                 and 27*(-4)+143 == 19+16
                 and 729*(-4)+1661 == 665+128-2048)
    translated_completion = minus_one_completion('111111011111110')-4
    checks.check('negative-cycle relay: deferred reference exits above minus one',
                 rational_actual(translated_completion, 15)
                 == ('110110010101110', Fraction(-41, 81)))

    states = list(range(1, 28))
    counts = [0] * 27
    no_match = True
    times_checked = 0
    for time in range(70):
        no_match &= all(
            (states[i], counts[i]) != (states[26], counts[26])
            for i in range(26)
        )
        times_checked += 1
        if time == 69:
            break
        for i in range(27):
            counts[i] += states[i] % 2
            states[i] = step(states[i])
    checks.check('27: every smaller seed, every time 0..69',
                 no_match and times_checked == 70)
    checks.check('27: all 27 endpoints lie on the two-cycle',
                 all(n in (1, 2) for n in states))
    checks.check('27: terminal state and count are 2,41',
                 (states[26], counts[26]) == (2, 41))
    checks.check('two-cycle swaps phase and adds one odd step per two steps',
                 step(1) == 2 and step(2) == 1
                 and 1 % 2 + step(1) % 2 == 1
                 and 2 % 2 + step(2) % 2 == 1)
    print('27 comparison at time 69 (seed, state, one-count):')
    print(list(zip(range(1, 28), states, counts, strict=True)))
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
