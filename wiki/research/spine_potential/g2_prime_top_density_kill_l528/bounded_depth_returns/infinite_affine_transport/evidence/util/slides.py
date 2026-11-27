"""Exact disjoint zero-slide paths, ordinary paid banks, and fixed-debt formal controls."""

from fractions import Fraction

from .arithmetic import T, lift, v2
from .checks import require


def follow(n, m, H):
    x, y, b, t, minus, plus = n, m, n - m, 0, 0, 0
    while t < H:
        require(0 < b == x - y, 'slides invariant at source line 19')
        if b % 2 == 0:
            e = x & 1
            x, y = T(x), T(y)
            b = (3**e * b) // 2
            t += 1
        elif b % 4 == 3 and x % 4 == 1:
            x, y = T(T(x)), T(T(y))
            b = (3 * b - 1) // 4
            t += 2
            minus += 1
        elif b % 4 == 1 and x % 4 == 2:
            x, y = T(T(x)), T(T(y))
            b = (3 * b + 1) // 4
            t += 2
            plus += 1
        else:
            return t, minus, plus, [x, y, b]
    return t, minus, plus, None


def fixed_counter(b0, blocks=10000):
    """A formal source choice, never an ordinary-integer completion claim.

    When b is even choose common odd (greedy size growth); otherwise use
    the forced swap. Stop a periodic counter rather than expanding a cycle.
    """
    b, ex, ey, seen, states = b0, [], [], {}, []
    for j in range(blocks):
        if b in seen:
            result = {
                'b0': b0,
                'periodic': True,
                'entry_block': seen[b],
                'period_blocks': j - seen[b],
                'steps': len(ex),
                'max_b': max(states),
            }
            if seen[b] == 0:
                carry, multiplier = 0, 1
                for t, bit in enumerate(ex):
                    if bit:
                        carry = 3 * carry + (1 << t)
                        multiplier *= 3
                z = Fraction(carry, (1 << len(ex)) - multiplier)
                x, y = z, z - b0
                for a, c in zip(ex, ey):
                    require(
                        x.denominator % 2 and y.denominator % 2,
                        'slides invariant at source line 61',
                    )
                    require(
                        x.numerator % 2 == a and y.numerator % 2 == c,
                        'slides invariant at source line 62',
                    )
                    x, y = (3**a * x + a) / 2, (3**c * y + c) / 2
                require((x, y) == (z, z - b0), 'slides invariant at source line 64')
                result.update(
                    input_word=''.join(map(str, ex)),
                    output_word=''.join(map(str, ey)),
                    source=str(z),
                    output=str(z - b0),
                )
            return result
        seen[b] = j
        states.append(b)
        if b % 2 == 0:
            ex.append(1)
            ey.append(1)
            b = 3 * b // 2
        elif b % 4 == 3:
            ex.extend((1, 0))
            ey.extend((0, 1))
            b = (3 * b - 1) // 4
        else:
            ex.extend((0, 1))
            ey.extend((1, 0))
            b = (3 * b + 1) // 4
    k = lo = hi = 0
    for a, c in zip(ex, ey):
        k += c - a
        lo = min(lo, k)
        hi = max(hi, k)
    require(-1 <= lo <= hi <= 1, 'slides invariant at source line 83')
    r, modulus = lift(ex)
    # Both formal tapes are connected by ONE FIXED INTEGER b0, not chosen
    # independently. The source parity cylinder forces the output tape.
    n = r
    if n <= b0:
        n += modulus
    m = n - b0
    require(0 < m < n, 'slides invariant at source line 91')
    require(follow(n, m, len(ex))[0] == len(ex), 'slides invariant at source line 92')
    x, y = n, m
    for a, c in zip(ex, ey):
        require(x & 1 == a and y & 1 == c, 'slides invariant at source line 95')
        x, y = T(x), T(y)
    # A single head chosen from the first 32 bits is then held fixed.
    head, _ = lift(ex[:32])
    if head <= b0:
        head += 1 << 32
    held = follow(head, head - b0, len(ex))
    # Fixed b0, changing cylinder heads: integer completion is NOT inferred.
    return {
        'b0': b0,
        'periodic': False,
        'blocks': blocks,
        'steps': len(ex),
        'level_range': [lo, hi],
        'final_b_bits': b.bit_length(),
        'max_b_bits': max(z.bit_length() for z in states),
        'source_lift_bits': n.bit_length(),
        'fixed_32bit_head': head,
        'fixed_head_survival': held[0],
        'fixed_head_failure': held[3],
        'max_binary_credit': max(v2(z) for z in states),
    }


def complete_paid_candidates(n, node_cap=2000000, source_start=None):
    """Enumerate every paid output with an admissible prefix of log2(n) bits.

    Each source block is either retained or an alternating pair is swapped.
    Prefix residues >=n are impossible paid completions and are removed.
    At the stopping precision every remaining positive residue IS the whole
    ordinary source; no higher binary digit can be purchased below n.
    """
    cut = n.bit_length()
    source_start = n if source_start is None else source_start
    x = source_start
    source = []
    for _ in range(cut + 2):
        source.append(x & 1)
        x = T(x)

    def extend(state, word):
        t, r, z, a, mod = state
        for bit in word:
            digit = bit ^ (z & 1)
            if digit:
                r += mod
                z += a
            if r >= n:
                return None
            z = T(z)
            if bit:
                a *= 3
            mod *= 2
            t += 1
        return t, r, z, a, mod

    stack = [(0, 0, 0, 1, 1)]
    candidates = set()
    visited = 0
    while stack:
        state = stack.pop()
        visited += 1
        if visited > node_cap:
            return {'n': n, 'complete': False, 'visited': visited}
        t = state[0]
        if t >= cut:
            if state[1] > 0:
                candidates.add(state[1])
            continue
        one = extend(state, [source[t]])
        if one is not None:
            stack.append(one)
        if source[t] != source[t + 1]:
            two = extend(state, [source[t + 1], source[t]])
            if two is not None:
                stack.append(two)
    best = (-1, None, None)
    survivors = []
    for m in sorted(candidates):
        ret = follow(source_start, m, 2000)
        if ret[0] > best[0]:
            best = (ret[0], m, ret[3])
        if ret[3] is None:
            survivors.append(m)
    return {
        'n': n,
        'complete': True,
        'visited': visited,
        'precision': cut,
        'candidate_count': len(candidates),
        'best_steps': best[0],
        'best_m': best[1],
        'failure_state': best[2],
        'survived_2000_steps': survivors[:20],
        'survivor_count': len(survivors),
    }


def shifted_bank_tests():
    rows = []
    for n in (31, 703, 1023, 2368882799):
        x = n
        for offset in range(1, 7):
            x = T(x)
            require(x >= n, 'slides invariant at source line 166')
            row = complete_paid_candidates(n, source_start=x)
            row['source_offset'] = offset
            row['source_start'] = x
            rows.append(row)
    return rows


def collect():
    literal = []
    for n in (27, 31, 255, 703, 871, 1023, 4095):
        best = (-1, 0, 0, None, None)
        for m in range(1, n):
            t, minus, plus, state = follow(n, m, 400)
            if t > best[0]:
                best = (t, minus, plus, m, state)
        literal.append(
            {
                'n': n,
                'best_steps': best[0],
                'minus': best[1],
                'plus': best[2],
                'm': best[3],
                'failure_state': best[4],
            }
        )
    runs = [fixed_counter(b) for b in (1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024)]
    bank = [
        complete_paid_candidates(n)
        for n in (31, 255, 1023, 2368882799, 1576009775, 3515874303)
    ]
    # The small complete bank results agree with direct enumeration.
    for row in bank[:3]:
        direct = next(z for z in literal if z['n'] == row['n'])
        if row['candidate_count']:
            require(
                row['best_steps'] == direct['best_steps'],
                'slides invariant at source line 189',
            )
        else:
            require(
                direct['best_steps'] < row['precision'],
                'slides invariant at source line 191',
            )
    out = {
        'literal': literal,
        'fixed_counter': runs,
        'complete_paid_banks': bank,
        'shifted_banks': shifted_bank_tests(),
    }
    return out
