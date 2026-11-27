"""Exact finite word, source and native-control checks."""

from fractions import Fraction as F
from itertools import product


def need(test, message):
    if not test:
        raise AssertionError(message)


def step(x, q=3, c=1):
    need(x > 0 and isinstance(x, int), "nonpositive or nonintegral state")
    return (q * x + c) // 2 if x % 2 else x // 2


def orbit(n, q=3, c=1):
    xs, seen = [], {}
    x = n
    while x not in seen:
        need(len(xs) < 20000 and x.bit_length() < 10000, "unclosed orbit")
        seen[x] = len(xs)
        xs.append(x)
        x = step(x, q, c)
    return xs, seen[x]


def lower_union(n, q=3, c=1):
    bank = set()
    for m in range(1, n):
        x, path, local = m, [], set()
        while x not in bank and x not in local:
            need(len(path) < 20000 and x.bit_length() < 10000, "unclosed lower source")
            path.append(x)
            local.add(x)
            x = step(x, q, c)
        bank.update(path)
    return bank


def depth(z):
    return ((z + 1) & -(z + 1)).bit_length() - 1


def envelope(z):
    # L9336's elementary all-positive ternary growth cutoff.
    need(3**200 < 2**317, "growth cutoff")
    bound = 13 * (z + 1).bit_length()
    ds, y = [], z
    for h in range(bound + 1):
        ds.append(3 * depth(y) - 2 * h)
        y = step(y)
    return max(ds)


def density_tests():
    need((3 * 206 + 1)**63 <= 2**100 * 206**63, "206 threshold fails")
    need((3 * 205 + 1)**63 > 2**100 * 205**63, "205 threshold not sharp")
    out = []
    for n in (77671, 94959):
        xs, cycle = orbit(n)
        bank = lower_union(n)
        join = next(i for i, x in enumerate(xs) if x in bank)
        descent = next(i for i, x in enumerate(xs) if x < n)
        need(join == descent, "fixture no longer clean before descent")
        odds = 0
        densities = []
        for t in range(1, descent):
            odds += xs[t - 1] % 2
            need(xs[t] >= n, "dirty prefix")
            need(100 * odds >= 63 * t, "running 0.63 floor fails")
            need(3**odds >= 2**t, "strong exact critical-density floor fails")
            # Direct integer form of x_t/n <= (3+1/n)^O / 2^t.
            need(xs[t] * 2**t * n**odds <= n * (3 * n + 1)**odds,
                 "finite no-descent product bound fails")
            densities.append(F(odds, t))
        checkpoints = [dict(t=t, x=x, d=depth(x), D=envelope(x))
                       for t, x in enumerate(xs[:descent])
                       if t >= n.bit_length() and depth(x) <= 2
                       and envelope(x) == 3 * depth(x)]
        out.append(dict(n=n, first_join=join, first_descent=descent,
                        complete_lower_union_size=len(bank),
                        minimum_running_odd_density=str(min(densities)),
                        exact_critical_density_at_every_clean_clock=True,
                        maximum_clean_gain=str(F(max(xs[:descent]), n)),
                        post_identification_pd_count=len(checkpoints),
                        sample_pd=checkpoints[-3:], cycle=xs[cycle:]))
    return dict(threshold=206, fixtures=out)


def affine_word(word):
    a, b = F(1), F(0)
    for bit in word:
        if bit:
            a, b = 3 * a / 2, (3 * b + 1) / 2
        else:
            a, b = a / 2, b / 2
    return a, b


def literal(x, word):
    if x.denominator != 1 or x <= 0:
        return None
    x = int(x)
    for bit in word:
        if x % 2 != bit:
            return None
        x = step(x)
    return x


def word_string(word):
    return ''.join(str(bit) for bit in word)


def palette_tests(bound=5):
    palette = ((F(1, 2), F(-1, 2)), (F(2, 5), F(3, 5)))
    words = [(w, *affine_word(w)) for length in range(1, bound + 1)
             for w in product((0, 1), repeat=length)]
    exceptions, identities = [], []
    for i, (a, b) in enumerate(palette):
        for j, (a_next, b_next) in enumerate(palette):
            for u, A, B in words:
                for v, C, D in words:
                    # F_v(f_i(x)) - f_j(F_u(x)).
                    slope = C * a - a_next * A
                    offset = C * b + D - a_next * B - b_next
                    if slope == 0:
                        if offset == 0:
                            identities.append(dict(i=i, j=j,
                                                   u=word_string(u), v=word_string(v)))
                        continue
                    x = -offset / slope
                    if x.denominator != 1 or x <= 0:
                        continue
                    y = a * x + b
                    x_next, y_next = literal(x, u), literal(y, v)
                    if x_next is None or y_next is None:
                        continue
                    need(y_next == a_next * x_next + b_next, "palette endpoint")
                    exceptions.append(dict(i=i, j=j, x=int(x), y=int(y),
                                           x_next=x_next, y_next=y_next,
                                           u=word_string(u), v=word_string(v)))
    witness = next(row for row in exceptions
                   if row['i'] == 0 and row['j'] == 1 and row['x'] == 7
                   and row['u'] == row['v'] == '1')
    need(witness['y'] == 3 and witness['x_next'] == 11
         and witness['y_next'] == 5, "cross-coset witness")
    witness['source_full_envelope'] = envelope(7)
    witness['next_source_full_envelope'] = envelope(11)
    witness['next_output_full_envelope'] = envelope(5)
    # Every identity necessarily preserves the multiplicative slope coset.
    need(all(row['i'] == row['j'] for row in identities), "cross-coset identity")
    cross = [row for row in exceptions if row['i'] != row['j']]
    return dict(bound=bound, word_count=len(words),
                tested_edges=len(palette)**2 * len(words)**2,
                literal_exception_count=len(exceptions),
                max_literal_exception=max(row['x'] for row in exceptions),
                cross_coset_count=len(cross),
                max_cross_coset_exception=max(row['x'] for row in cross),
                largest_cross_coset=max(cross, key=lambda row: row['x']),
                witness=witness, identities=identities)


def native_tests():
    result = []
    for q, c, n in ((3, -1, 5), (3, -1, 17), (5, 1, 5)):
        xs, start = orbit(n, q, c)
        bank = lower_union(n, q, c)
        need(not bank.intersection(xs), "control has a smaller joined original")
        guards = []
        for x in xs:
            y = step(x, q, c)
            if x % 2:
                need((2 * y - c) % q == 0 and (2 * y - c) // q == x,
                     "native inverse guard")
                guards.append([x, y, (2 * y - c) % q])
            else:
                need(2 * y == x, "native even inverse")
        result.append(dict(q=q, c=c, grand_orbit_minimum=n,
                           cycle=xs[start:], cycle_minimum=min(xs[start:]),
                           complete_smaller_union=sorted(bank), odd_guards=guards))
    return result


def carry(word):
    c, odds = 0, 0
    for i, bit in enumerate(word):
        if bit:
            c = 3 * c + 2**i
            odds += 1
    return odds, c


def mixed_return_tests(max_length=16):
    """Complete carry membership, not a pairwise quadratic word search."""
    counts = []
    first_nonpure = None
    for length in range(1, max_length + 1):
        groups = {}
        for mask in range(2**length):
            w = tuple((mask >> i) & 1 for i in range(length))
            odds, c = carry(w)
            groups.setdefault(odds, {})[c] = w
        count = 0
        for odds, words in groups.items():
            for cu, u in words.items():
                cv, rem = divmod(cu + 3**odds - 2**length, 2)
                if rem or cv not in words:
                    continue
                v = words[cv]
                count += 1
                if 0 in u and first_nonpure is None:
                    first_nonpure = dict(length=length, odds=odds,
                                         u=word_string(u), v=word_string(v),
                                         cu=cu, cv=cv)
        counts.append([length, count])
    need(first_nonpure == dict(length=12, odds=4, u='101000000011',
                               v='000111010000', cu=5183, cv=584),
         "first mixed f-return changed")
    base_u = tuple(map(int, first_nonpure['u']))
    base_v = tuple(map(int, first_nonpure['v']))
    fixtures = []
    for code in ((12,), (13,), (12, 13), (13, 12)):
        u = tuple(bit for run in code for bit in (1,) * run + base_u)
        v = tuple(bit for run in code for bit in (1,) * run + base_v)
        # The next input block begins odd. This supplies the required final
        # integer of f=(x-1)/2 without inventing an output parity tape.
        extended = u + (1,)
        odds, c = carry(extended)
        modulus = 2**len(extended)
        n = (-c * pow(3**odds, -1, modulus)) % modulus
        m = (n - 1) // 2
        need(0 < m < n and n % 2, "strict ordinary price")
        x, y = n, m
        xs, ys = [x], [y]
        for input_bit, output_bit in zip(u, v):
            need(x % 2 == input_bit and y % 2 == output_bit, "literal recoding")
            x, y = step(x), step(y)
            xs.append(x)
            ys.append(y)
        times, running = [], 0
        for run in code:
            running += run + 12
            times.append(running)
        for t in times:
            need(2 * ys[t] == xs[t] - 1, "same original at block returns")
        need(min(xs) >= n, "chosen long-run fixture descends")
        fixtures.append(dict(code=list(code), n=n, m=m, price=str(F(m, n)),
                             input_word=word_string(u), output_word=word_string(v),
                             returns=[dict(t=t, x=xs[t], y=ys[t],
                                           D_output=envelope(ys[t])) for t in times],
                             minimum_source_value=min(xs),
                             minimum_output_value=min(ys),
                             actual_join_not_asserted=True))
    for run in (12, 13):
        u = (1,) * run + base_u
        v = (1,) * run + base_v
        A, B = affine_word(u)
        C, D = affine_word(v)
        need(A == C and A > 1 and 2 * D - C == B - 1,
             "block affine identity or expansion")
        # Every homogeneous prefix multiplier is >=1. Positive carry then
        # proves non-descent for any positive actual source in this block.
        need(all(3**sum(u[:t]) >= 2**t for t in range(1, len(u) + 1)),
             "non-descent prefix multiplier")
    # Input alternatives not covered by this word family: arbitrary blocks
    # 1110 / 11110 are expanding with bounded runs and contain no 00. The
    # finite prefixes checked here are formal controls, not ordinary outputs.
    avoiding = tuple(map(int, '111011110' * 8))
    need('00' not in word_string(avoiding) and '0000000' in first_nonpure['u'],
         "symbolic language exclusion")
    return dict(complete_counts=counts, first_nonpure=first_nonpure,
                fixtures=fixtures,
                conditional_infinite_input_runs=[12, 13],
                conditional_output_depth_bound=13,
                conditional_output_envelope_bound=39,
                arbitrary_H2_coverage=False)


def depth_transfer_tests():
    rows = []
    for k in (5, 6, 10, 20, 40, 80, 160):
        n = 2**(k + 6) - 63
        m = (n - 1) // 2
        Din, Dout = envelope(n), envelope(m)
        need(Din == 3 and Dout == 3 * k - 10, "finite depth counterfixture")
        y = m
        for _ in range(5):
            need(y % 2 == 0, "five initial even output steps")
            y = step(y)
        need(y == 2**k - 1 and depth(y) == k, "delayed output depth")
        rows.append(dict(k=k, n=n, m=m, D_source=Din, D_output=Dout,
                         output_depth_witness_clock=5,
                         output_depth_witness=k))
    # The odd-step commutator of h=(x-1)/2 has constant error
    # T(h(x))-h(T(x))=(c-q+2)/4; only the positive-three native map here
    # has zero error. The signed counterpart h=(x+1)/2 does intertwine;
    # this is not by itself a positive-sign distinction.
    native = []
    for q, c in ((3, 1), (3, -1), (5, 1)):
        native.append(dict(q=q, c=c, same_f_odd_commutator=str(F(c - q + 2, 4)),
                           native_half_offset=str(F(-c, 2 * (q - 2)))))
    need(all(F(3 * x - 1, 6).denominator != 1 for x in range(6)),
         "quinary native half map must fail integral residues")
    return dict(finite_rows=rows, all_k_claim=False,
                refuted_test='D((x-1)/2) <= D(x)+3 for every odd x>1',
                native_half_maps=native)
