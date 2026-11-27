"""Exact finite native-return certificates and their scoped controls."""

from .obligations import require
from fractions import Fraction as Q
from math import ceil


def step(z, multiplier=3, sign=1):
    return multiplier * z // 2 if z % 2 == 0 else (z + sign) // 2


def depth(z):
    return (z & -z).bit_length() - 1


def orbit(start, multiplier=3, sign=1):
    out, seen = ([], {})
    z = start
    while z not in seen:
        require(len(out) < 200000 and z >= 2, 'len(out) < 200000 and z >= 2')
        seen[z] = len(out)
        out.append(z)
        z = step(z, multiplier, sign)
    return (out, seen[z])


def full_depths(values, cycle):
    out = [0] * len(values)
    period = len(values) - cycle
    for j in range(cycle, len(values)):
        out[j] = max(
            (
                3 * depth(values[cycle + (j - cycle + h) % period]) - 2 * h
                for h in range(period)
            )
        )
    for j in range(cycle - 1, -1, -1):
        out[j] = max(3 * depth(values[j]), out[j + 1] - 2)
    return out


def value_at(values, cycle, t):
    if t < len(values):
        return values[t]
    return values[cycle + (t - cycle) % (len(values) - cycle)]


def candidate(values, cycle, anchor, n, b, c, paid_tail=True, gamma=Q(4, 3)):
    """Default gamma=4/3; growth is paid by the endpoint product."""
    z = value_at(values, cycle, anchor)
    end = value_at(values, cycle, anchor + n)
    bound = ceil(36 + Q(21, 2) * (gamma + b + c))
    tail_budget = bound if paid_tail else 0
    if end % 2 == 0 or end**3 > 2 ** (2 * n + tail_budget):
        return None
    ones = 0
    greatest = None
    smallest = None
    for t in range(n):
        ones += int(value_at(values, cycle, anchor + t) % 2 == 0)
        if (t + 1) % 7 == 0:
            k = (t + 1) // 7
            deficit = 5 * k - ones
            greatest = (
                3 * deficit - 4 * k
                if greatest is None
                else max(greatest, 3 * deficit - 4 * k)
            )
            smallest = deficit if smallest is None else min(smallest, deficit)
            if deficit < -b or deficit > gamma * k + c:
                return None
    if 3**ones < 2 ** (n + 1):
        return None
    return dict(
        anchor=anchor,
        length=n,
        end_time=anchor + n,
        start=str(z),
        end=str(end),
        ones=ones,
        product=str(Q(3**ones, 2**n)),
        tail_ratio=str(Q(end**3, 2 ** (2 * n + tail_budget))),
        tail_budget=tail_budget,
        lower_count=smallest,
        upper_scaled_count=greatest,
        b=b,
        c=c,
        gamma=str(gamma),
        envelope_bound=bound,
    )


def find_first(values, cycle, anchor, b, c):
    for n in range(1, len(values) - anchor + 1):
        record = candidate(values, cycle, anchor, n, b, c)
        if record is not None:
            return record
    return None


def all_returns(values, cycle, anchor, b, c):
    records = []
    bound = 50 + ceil(Q(21, 2) * (b + c))
    ones = 0
    for n in range(1, cycle - anchor + 1):
        ones += int(values[anchor + n - 1] % 2 == 0)
        if n % 7 == 0:
            k = n // 7
            deficit = 5 * k - ones
            if deficit < -b or 3 * deficit > 4 * k + 3 * c:
                break
        end = values[anchor + n]
        if end % 2 == 0 or 3**ones < 2 ** (n + 1):
            continue
        if end**3 > 2 ** (2 * n + bound):
            continue
        record = candidate(values, cycle, anchor, n, b, c)
        require(record is not None, 'record is not None')
        records.append(record)
    return records


def carry_prefix(binary_source, remainder, code, chain, values):
    source_states = [binary_source]
    for digit in code:
        z = source_states[-1]
        letters = ''
        for _ in range(7):
            letters += str(int(z % 2 == 0))
            z = step(z)
        require(
            letters == ('1101110' if digit == '0' else '1110110'),
            "letters == ('1101110' if digit == '0' else '1110110')",
        )
        require(
            128 * z == 243 * source_states[-1] + 172 - 36 * int(digit),
            '128 * z == 243 * source_states[-1] + 172 - 36 * int(digit)',
        )
        source_states.append(z)
    rs = [2 * x - y for x, y in zip(source_states, source_states[1:])]
    require(
        rs[0] == remainder and 2 <= remainder < binary_source,
        'rs[0] == remainder and 2 <= remainder < binary_source',
    )
    a, b = (Q(1), Q(0))
    records = []
    for i, edge in enumerate(chain[: len(rs) - 1]):
        n = edge['length']
        o = edge['ones']
        start = edge['anchor']
        deposit = 0
        word = ''
        for t in range(n):
            bit = int(values[start + t] % 2 == 0)
            word += str(bit)
            deposit = 3 * deposit if bit else deposit + 2**t
        require(
            int(edge['end']) * 2**n == 3**o * int(edge['start']) + deposit,
            "int(edge['end']) * 2 ** n == 3 ** o * int(edge['start']) + deposit",
        )
        innovation = 172 - 36 * (2 * int(code[i]) - int(code[i + 1]))
        require(
            128 * rs[i + 1] == 243 * rs[i] + innovation,
            '128 * rs[i + 1] == 243 * rs[i] + innovation',
        )
        next_a = a * Q(3**o, 3**5) * Q(2**7, 2**n)
        next_b = Q(3**o, 2**n) * b + Q(deposit, 2**n) - next_a * Q(innovation, 128)
        require(
            next_a * rs[i + 1] + next_b == int(edge['end']),
            "next_a * rs[i + 1] + next_b == int(edge['end'])",
        )
        require(next_a / a >= Q(256, 243), 'next_a / a >= Q(256, 243)')
        records.append(
            dict(
                source_pair=code[i : i + 2],
                native_word=word,
                length=n,
                ones=o,
                native_deposit=str(deposit),
                innovation=innovation,
                a=str(next_a),
                b=str(next_b),
                encoded_value=edge['end'],
            )
        )
        a, b = (next_a, next_b)
    return records


def test_source(binary_source, remainder, code):
    values, cycle = orbit(remainder)
    ds = full_depths(values, cycle)
    require(sorted(values[cycle:]) == [2, 3], 'sorted(values[cycle:]) == [2, 3]')
    b = c = (binary_source.bit_length() + 1) // 2
    first_stronger = None
    for n in range(1, len(values) + 1):
        candidate_stronger = candidate(
            values, cycle, 0, n, b, c, paid_tail=False, gamma=Q(1, 3)
        )
        if candidate_stronger is not None:
            first_stronger = candidate_stronger
            break
    chain = []
    anchor = 0
    while anchor < cycle:
        record = find_first(values, cycle, anchor, b, c)
        if record is None:
            break
        require(
            ds[anchor] <= record['envelope_bound'],
            "ds[anchor] <= record['envelope_bound']",
        )
        require(
            int(record['end']) >= 2 * int(record['start']),
            "int(record['end']) >= 2 * int(record['start'])",
        )
        record['actual_full_envelope'] = ds[anchor]
        chain.append(record)
        anchor = record['end_time']
    anywhere = []
    all_edges = {}
    for a in range(cycle):
        records = all_returns(values, cycle, a, b, c)
        all_edges[a] = records
        if records:
            anywhere.append(records[0])
        for record in records:
            require(
                ds[a] <= record['envelope_bound'], "ds[a] <= record['envelope_bound']"
            )
    best = [[] for _ in values]
    for a in range(cycle - 1, -1, -1):
        for edge in all_edges[a]:
            proposed = [edge] + best[edge['end_time']]
            if len(proposed) > len(best[a]):
                best[a] = proposed
    return dict(
        binary_source=str(binary_source),
        remainder=str(remainder),
        lifetime_max=str(max(values)),
        cycle_start=cycle,
        trial_b=b,
        trial_c=c,
        greedy_chain=chain,
        stronger_first_return=first_stronger,
        stalled_anchor=anchor,
        stalled_value=str(values[anchor]),
        successful_anchor_count=len(anywhere),
        first_anywhere=anywhere[0] if anywhere else None,
        all_return_edges=sum(map(len, all_edges.values())),
        longest_chain_from_initial=best[0],
        longest_chain_anywhere=max(map(len, best)),
        binary_carry_prefix=carry_prefix(binary_source, remainder, code, chain, values),
    )


def packing_endpoint_tests():
    successful = 0
    tested = 0
    for z in range(2, 302):
        values, cycle = orbit(z)
        ds = full_depths(values, cycle)
        for n in range(1, len(values) + 1):
            if value_at(values, cycle, n) % 2 == 0:
                continue
            record = candidate(values, cycle, 0, n, 4, 4)
            tested += 1
            if record is not None:
                require(
                    ds[0] <= record['envelope_bound'],
                    "ds[0] <= record['envelope_bound']",
                )
                successful += 1
    require(successful > 0, 'successful > 0')
    return dict(zero_endpoints_tested=tested, successful_certificates=successful)


def control_tests():
    minus, cm = orbit(9, 3, -1)
    five, cf = orbit(40, 5, 1)
    require(minus == [9, 4, 6] and cm == 0, 'minus == [9, 4, 6] and cm == 0')
    require(
        five == [40, 100, 250, 625, 313, 157, 79] and cf == 0,
        'five == [40, 100, 250, 625, 313, 157, 79] and cf == 0',
    )
    minus_length = 3 * 7
    ones = 14
    require(Q(3**ones, 2**minus_length) >= 2, 'Q(3 ** ones, 2 ** minus_length) >= 2')
    require(
        value_at(minus, cm, minus_length) == 9, 'value_at(minus, cm, minus_length) == 9'
    )
    minus_certificate = candidate(minus, cm, 0, minus_length, 0, 0)
    require(minus_certificate is not None, 'minus_certificate is not None')
    require(
        int(minus_certificate['end']) < 2 * int(minus_certificate['start']),
        "int(minus_certificate['end']) < 2 * int(minus_certificate['start'])",
    )
    require(27 < 32 and 125 > 32, '27 < 32 and 125 > 32')
    start = 2**17
    n = 6
    endpoint = 3**6 * 2**11
    require(endpoint**3 <= 2 ** (2 * n + 50), 'endpoint ** 3 <= 2 ** (2 * n + 50)')
    require(
        3**6 >= 2**7 and 3 * depth(start) == 51 > 50,
        '3 ** 6 >= 2 ** 7 and 3 * depth(start) == 51 > 50',
    )
    require(endpoint % 2 == 0, 'endpoint % 2 == 0')
    plus, cp = orbit(3)
    require(plus == [3, 2] and cp == 0, 'plus == [3, 2] and cp == 0')
    require(
        value_at(plus, cp, 2) == 3 and 3**3 <= 2 ** (4 + 50),
        'value_at(plus, cp, 2) == 3 and 3 ** 3 <= 2 ** (4 + 50)',
    )
    require(
        candidate(plus, cp, 0, 2, 0, 0) is None,
        'candidate(plus, cp, 0, 2, 0, 0) is None',
    )
    return dict(
        minus_product_at_21=str(Q(3**ones, 2**minus_length)),
        minus_endpoint=9,
        minus_certificate=minus_certificate,
        plus_three_tail_base='27/32',
        five_tail_base='125/32',
        missing_gain_counterexample=dict(source=3, length=2, endpoint=3, product='3/4'),
        missing_zero_counterexample=dict(
            source=start,
            length=6,
            endpoint=endpoint,
            initial_depth_score=51,
            claimed_bound=50,
        ),
    )


def exhaustive_word_packing(horizon=140):
    """DP over every finite word, closing its last run at the endpoint zero.

    For fixed (ones, current run), retain the largest score already closed.
    This dominance is exact: every future continuation has the same guards
    and newly closed scores from that state. No random words or orbit sample.
    """
    results = []
    for b, c in [(0, 0), (1, 0), (0, 1), (2, 3), (4, 4)]:
        states = {(0, 0): 0}
        maximum = 0
        visited = 0
        bound = 50 + ceil(Q(21, 2) * (b + c))
        for t in range(horizon):
            following = {}
            for (ones, run), peak in states.items():
                for bit in (0, 1):
                    next_ones = ones + bit
                    if (t + 1) % 7 == 0:
                        k = (t + 1) // 7
                        deficit = 5 * k - next_ones
                        if deficit < -b or 3 * deficit > 4 * k + 3 * c:
                            continue
                    next_run = run + 1 if bit else 0
                    next_peak = peak if bit else max(peak, 5 * run - 2 * t)
                    key = (next_ones, next_run)
                    following[key] = max(following.get(key, 0), next_peak)
            states = following
            visited += len(states)
            for (_, run), peak in states.items():
                maximum = max(maximum, peak, 5 * run - 2 * (t + 1))
            require(maximum <= bound, 'maximum <= bound')
        results.append(
            dict(
                b=b,
                c=c,
                horizon=horizon,
                finite_score_max=maximum,
                bound=bound,
                visited_states=visited,
            )
        )
    return results
