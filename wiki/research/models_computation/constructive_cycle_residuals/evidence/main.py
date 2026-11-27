"""Exact finite tests for literal rounding and seeded ternary reset.

Rebuild full conductors and literal coordinates, check every rounding vector
on the declared finite word cell and one-block range, verify two fixed large
witnesses, and run native controls and exact reset counterexamples. Infinite
claims rest on L5530/L5532, not on these finite tests. No gcd or reduced
denominator is used to select a residual.
"""

from __future__ import annotations

import json
import heapq
from collections import deque
from itertools import combinations, product
from pathlib import Path

from tools import Checker, evidence_parser
from util import geometric

checker = Checker(quiet=True)
HERE = Path(__file__).resolve().parent
WIKI = HERE.parents[3]


def require(condition: object, label: str) -> None:
    """Record an exact obligation under normal and optimized Python."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def blocks(word):
    """Maximal blocks 1^(k-1),ell+1, indexed by starting rotation."""
    ends = [j for j, e in enumerate(word) if e > 1]
    result = {}
    for j, end in enumerate(ends):
        start = (ends[j - 1] + 1) % len(word)
        result[start] = (end - start) % len(word) + 1
    return result


def build(word, p=3, offset=1, selected=None):
    """Stream the whole exact cycle, retaining only requested rotations."""
    require(bool(word) and all(e >= 1 for e in word), 'positive word')
    raw_d = (1 << sum(word)) - p ** len(word)
    require(raw_d != 0, 'nonzero full conductor')
    d = abs(raw_d)
    require(d % 2 == 1 and d % p != 0, 'full conductor prime to native bases')
    numerator = exponent = 0
    for e in word:
        numerator = p * numerator + (1 << exponent)
        exponent += e
    numerator *= offset * (1 if raw_d > 0 else -1)
    first = numerator
    nums = {}
    for j, e in enumerate(word):
        require(numerator > 0 and numerator % 2 == 1, 'positive odd rotation numerator')
        if selected is None or j in selected:
            nums[j] = numerator
        step = p * numerator + offset * d
        require(step % (1 << e) == 0, 'literal recurrence division exact')
        numerator = step >> e
    require(numerator == first, 'full cyclic recurrence closes')
    sizes = blocks(word)
    for start, k in sizes.items():
        if start not in nums:
            continue
        raw = (p - 2) * nums[start] + offset * d
        require(raw % (1 << k) == 0, 'native block division exact')
        q = raw >> k
        require(q > 0 and q % 2 == 1, 'positive odd full block numerator')
        nums[len(word) + start] = q
    return d, nums, sizes


def independent_rotations(word, d, nums, p=3, offset=1):
    """Rebuild each small rotation directly, independently of propagation."""
    sign = 1 if (1 << sum(word)) > p ** len(word) else -1
    for start in range(len(word)):
        exponent = numerator = 0
        for h in range(len(word)):
            numerator += p ** (len(word) - 1 - h) * (1 << exponent)
            exponent += word[(start + h) % len(word)]
        require(nums[start] == sign * offset * numerator, 'direct rotated numerator')
    require(d == abs((1 << sum(word)) - p ** len(word)), 'unreduced conductor retained')


def transfer(word, start, depth, p):
    """Compose the exact backward segment without assuming no wraparound."""
    exponent = addition = 0
    for h in range(start - depth, start):
        addition = p * addition + (1 << exponent)
        exponent += word[h % len(word)]
    return exponent, addition


def add(vector, index, coefficient):
    """Merge equal literal coordinates and drop zero coefficients."""
    vector[index] = vector.get(index, 0) + coefficient
    if vector[index] == 0:
        del vector[index]


def evaluate(vector, nums):
    """Evaluate a literal vector over its common full conductor."""
    return sum(coefficient * nums[index] for index, coefficient in vector.items())


def compile_one(word, d, nums, sizes, index, p=3, offset=1):
    """Construct and verify the exact four-coordinate residual."""
    a = nums[index]
    modulus = 1
    depth = 0
    while 2 * modulus * d <= a:
        modulus *= p
        depth += 1
    r = (a * pow(d, -1, modulus)) % modulus
    if r % 2 == 0:
        r += modulus
    require(0 < r < 2 * modulus and r % 2 == 1, 'unique odd representative')
    difference = a - r * d
    require(difference % modulus == 0, 'rounding congruence exact')
    residual = difference // modulus
    require(residual % 2 == 0 and abs(residual) < 2 * d, 'even strict residual bound')

    start = index % len(word)
    previous = (start - depth) % len(word)
    exponent, addition = transfer(word, start, depth, p)
    if index >= len(word):
        power = exponent + sizes[start]
        constant = offset * ((1 << exponent) + (p - 2) * addition)
        previous_factor = p - 2
    else:
        power = exponent
        constant = offset * addition
        previous_factor = 1
    require(
        modulus * previous_factor * nums[previous] == (1 << power) * a - constant * d,
        'independently rebuilt backward segment',
    )
    if depth:
        u = pow(pow(2, power, modulus), -1, modulus)
        if 2 * u > modulus:
            u -= modulus
    else:
        u = 0
    v_numerator = 1 - u * (1 << power)
    c_numerator = u * constant - r
    require(
        v_numerator % modulus == 0 and c_numerator % modulus == 0,
        'integer coefficients',
    )
    v = v_numerator // modulus
    c = c_numerator // modulus
    edge = min(range(len(word)), key=lambda h: word[h])
    unit = {}
    add(unit, edge, -offset * p)
    add(unit, (edge + 1) % len(word), offset * (1 << word[edge]))
    require(evaluate(unit, nums) == d, 'literal unit edge')
    vector = {}
    add(vector, previous, u * previous_factor)
    add(vector, index, v)
    for h, coefficient in unit.items():
        add(vector, h, c * coefficient)
    require(evaluate(vector, nums) == residual, 'compiled residual identity')
    require(sum(vector.values()) % 2 == 0, 'even coefficient sum')
    require(len(vector) <= 4, 'at most four literal coordinates')
    mass = sum(map(abs, vector.values()))
    cost = abs(u * previous_factor) + abs(v) + (p + (1 << word[edge])) * abs(c)
    require(mass <= cost, 'explicit coefficient mass accounting')
    odd = {}
    if residual:
        sign = 1 if residual > 0 else -1
        odd = {h: -sign * coefficient for h, coefficient in vector.items()}
        for h, coefficient in unit.items():
            add(odd, h, coefficient)
        value = evaluate(odd, nums)
        require(value == d - sign * residual, 'literal odd conversion')
        require(sum(odd.values()) % 2 == 1 and value % 2 == 1, 'odd coefficient parity')
        require(0 < abs(value) < d, 'nonzero odd residual strictly below one')
        require(
            sum(map(abs, odd.values())) <= mass + p + (1 << word[edge]),
            'odd conversion cost',
        )
    return {
        'depth': depth,
        'exponent': exponent,
        'addition': addition,
        'mass': mass,
        'vector': vector,
        'odd': odd,
        'residual': residual,
        'representative': r,
    }


def check_word(word, p=3, offset=1, direct=False):
    """Check every coordinate; a collision is never reported as a success."""
    word = tuple(word)
    d, nums, sizes = build(word, p, offset)
    if direct:
        independent_rotations(word, d, nums, p, offset)
    results = [compile_one(word, d, nums, sizes, j, p, offset) for j in nums]
    collisions = sum(result['residual'] == 0 for result in results)
    require(collisions in (0, len(nums)), 'collision propagates to complete word')
    if collisions:
        require(
            all(value % d == 0 for value in nums.values()),
            'collision coordinates integral',
        )
    if p == 3 and offset == 1 and all(nums[j] > d for j in range(len(word))):
        maximum = max(range(len(word)), key=lambda j: nums[j])
        result = compile_one(word, d, nums, sizes, maximum)
        t = result['depth']
        require(result['exponent'] <= 2 * t, 'maximum rotation backward exponent bound')
        require(result['addition'] <= 6**t - 4**t, 'maximum rotation additive bound')
        require(result['mass'] <= 3 * 6**t + 11, 'height coefficient bound')
        require(2 * 3**t * d <= 3 * nums[maximum], 'minimal depth height comparison')
    return d, nums, sizes, collisions


def check_fixed(word, selected, index, vector, odd, mass, odd_mass):
    """Verify a retained exact witness without rerunning its search."""
    d, nums, sizes = build(word, selected=selected)
    result = compile_one(word, d, nums, sizes, index)
    require(
        result['vector'] == vector and result['odd'] == odd,
        'fixed literal witness reproduced',
    )
    require(sum(map(abs, vector.values())) == mass, 'fixed even mass')
    require(sum(map(abs, odd.values())) == odd_mass, 'fixed odd mass')
    return result


def reset(d, correction):
    """Run the full proven bound, including integral boundary cases."""
    require(
        d > 0
        and d % 2
        and d % 3
        and correction > 0
        and correction % 2 == 0
        and correction % 3,
        'reset hypotheses',
    )
    epsilon = (-d * pow(correction, -1, 3)) % 3
    if epsilon == 2:
        epsilon = -1
    n = (d + epsilon * correction) // 3
    alpha, power = 1, 3
    bound = 1 + (abs(n) + d + 1).bit_length()
    states = []
    for depth in range(1, bound + 1):
        states.append(n)
        require(n % 2 == 1, 'reset keeps odd nonzero numerator')
        require(
            power * n == alpha * d + epsilon * correction, 'reset coefficient identity'
        )
        if abs(n) <= d:
            require(
                (abs(n) < d) == (correction % d != 0), 'exact reset escape criterion'
            )
            return depth, states
        eta = (-n * pow(2 * d, -1, 3)) % 3
        if eta == 2:
            eta = -1
        require((n + 2 * eta * d) % 3 == 0, 'reset division exact')
        n = (n + 2 * eta * d) // 3
        alpha += 2 * eta * power
        power *= 3
    raise ValueError('proved reset bound exceeded')


def check_carries(word, d, nums, p=3, offset=1, zero_from=None):
    """Compare carry lifts to literal residues at every depth through 20."""
    modulus = 1
    previous = None
    first_zero = None
    for depth in range(21):
        reps = []
        for j in range(len(word)):
            residue = (nums[j] * pow(d, -1, modulus)) % modulus
            reps.append(residue if residue % 2 else residue + modulus)
        carries = []
        for j, e in enumerate(word):
            raw = (1 << e) * reps[(j + 1) % len(word)] - p * reps[j] - offset
            require(raw % (2 * modulus) == 0, 'native carry is integral')
            carries.append(raw // (2 * modulus))
        if depth == 0:
            require(
                carries == [((1 << e) - p - offset) // 2 for e in word],
                'native initial carry row',
            )
        if p == 3 and offset == 1:
            require(
                all(-2 <= k < 1 << e for e, k in zip(word, carries, strict=True)),
                'positive-unit carry range',
            )
        if previous is not None:
            old_reps, old_carries = previous
            digits = [
                (r - old) // (2 * (modulus // p))
                for r, old in zip(reps, old_reps, strict=True)
            ]
            require(
                all(0 <= digit < p for digit in digits), 'native lift digits in range'
            )
            for j, e in enumerate(word):
                nxt = (j + 1) % len(word)
                require(
                    digits[nxt] == (-old_carries[j] * pow(pow(2, e, p), -1, p)) % p,
                    'carry determines next lift digit',
                )
                raw = old_carries[j] + (1 << e) * digits[nxt]
                require(
                    raw % p == 0 and carries[j] == raw // p - digits[j],
                    'exact native carry update',
                )
        if all(k == 0 for k in carries):
            if first_zero is None:
                first_zero = depth
            require(
                all(nums[j] == d * reps[j] for j in range(len(word))),
                'zero carry row equals complete integer cycle',
            )
        previous = reps, carries
        modulus *= p
    require(
        first_zero == zero_from, 'specified first zero carry depth or finite absence'
    )


def check_reset_and_graph():
    """Finite delay tests and the complete coprime-correction counterexample."""
    for length in (1, 2, 5, 10, 30, 100):
        d, correction = 3**length + 2, 4 * 3**length + 4
        depth, states = reset(d, correction)
        require(depth == length + 1, 'delay family first escape depth')
        require(
            states[:-1] == [d + 2 * 3 ** (length - j) for j in range(1, length + 1)],
            'delay family exact states',
        )
        require(states[-1] == (2 - d) // 3, 'delay family final state')
    for d in (1, 5, 7, 11, 13, 17):
        for correction in range(2, 102, 2):
            if correction % 3:
                reset(d, correction)
    seen = {5}
    todo = deque([5])
    while todo:
        n = todo.popleft()
        for correction in (26, 28):
            digit = (-n * pow(correction, -1, 3)) % 3
            if digit == 2:
                digit = -1
            require((n + digit * correction) % 3 == 0, 'graph division exact')
            nxt = (n + digit * correction) // 3
            require(nxt % 2 and abs(nxt) >= 5, 'graph never enters open unit ball')
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    require(
        seen == {-13, -11, -7, -5, 5, 7, 11, 13},
        'complete eight-state correction graph',
    )
    require(28 - 26 == 2, 'two even corrections generate the full even ideal')


def strip_native_factors(n):
    """Remove all factors two and three by exact arithmetic."""
    require(n != 0, 'norm input is nonzero')
    n = abs(n)
    two_level = (n & -n).bit_length() - 1
    n >>= two_level
    powers = []
    power = 3
    while n % power == 0:
        powers.append(power)
        power *= power
    for power in reversed(powers):
        if n % power == 0:
            n //= power
    return n, two_level


def check_bottom_calibration():
    """A finite localization counterexample, not a global pair obstruction."""
    block = (1, 2, 1, 1, 2, 1, 1, 2)
    word = block * 23817 + (40007,)
    require((len(word), sum(word)) == (190537, 301994), 'bottom calibration exact word')
    d = (1 << sum(word)) - 3 ** len(word)
    require(d > 0, 'bottom calibration positive full conductor')
    sizes = blocks(word)
    numerator = exponent = 0
    for e in word:
        numerator = 3 * numerator + (1 << exponent)
        exponent += e
    first = numerator
    smallest = []
    selected = {}

    def retain(value, index):
        require(value > 0 and value % 2 == 1, 'bottom calibration odd coordinate')
        entry = (-value, index)
        if len(smallest) < 3:
            heapq.heappush(smallest, entry)
        elif value < -smallest[0][0]:
            heapq.heapreplace(smallest, entry)

    for j, e in enumerate(word):
        retain(numerator, j)
        if j in (0, 8):
            selected[j] = numerator
        if j in sizes:
            raw = numerator + d
            require(raw % (1 << sizes[j]) == 0, 'bottom calibration block exact')
            retain(raw >> sizes[j], len(word) + j)
        raw = 3 * numerator + d
        require(raw % (1 << e) == 0, 'bottom calibration recurrence exact')
        numerator = raw >> e
    require(numerator == first, 'bottom calibration cycle closes')
    lowest = sorted((-negative, index) for negative, index in smallest)
    require(
        {index - len(word) for value, index in lowest} == {0, 2, 5},
        'three smallest entries are the stated block quotients',
    )
    require(
        all(value > d for value, index in lowest), 'all extended coordinates exceed one'
    )
    values = [d] + [value for value, index in lowest]
    count = 0
    for coefficients in product(range(-4, 5), repeat=4):
        if not 0 < sum(map(abs, coefficients)) <= 4:
            continue
        count += 1
        numerator = sum(
            c * value for c, value in zip(coefficients, values, strict=True)
        )
        if numerator:
            bare, _level = strip_native_factors(numerator)
            require(
                bare >= d, 'bottom mass-four box has no admissible norm certificate'
            )
    require(count == 320, 'complete bottom coefficient box')
    pair = selected[8] - selected[0]
    bare, level = strip_native_factors(pair)
    require(
        pair > 0 and bare < d and level == 261977,
        'nonlocal pair certifies outside bottom list',
    )


def check_geometric_restrictions(rising_word):
    """Replay the finite rejections that motivate the division repair."""
    word = json.loads((HERE / 'assets/composition_word.json').read_text())['word']
    require((len(word), sum(word)) == (190537, 301994), 'composition calibration cell')
    d, nums = geometric.build(word, keep=600)
    pool = geometric.walk_pool(word, nums)
    require(len(pool) == 599, 'complete walk-neighbor pair pool')
    require(
        not geometric.quad_test(d, nums, pool)['fires'],
        'walk-neighbor guarded quads fail',
    )
    require(
        not geometric.greedy(d, nums, pool)['fires'],
        'defined monotone walk-neighbor greedy fails',
    )
    # Exact unrestricted witness, without repeating its larger search.
    raw = nums[140904] - nums[140341] - nums[140071] + nums[140864]
    bare, _level = strip_native_factors(raw)
    require(bare < d, 'unrestricted pair-pair witness escapes the restricted pool')
    prefixes = [0]
    for e in word:
        prefixes.append(prefixes[-1] + e)
    q, weight = 79335, 125743
    eligible = 0
    both = 0
    bottom = set(nums)
    for j in range(len(word)):
        end = (j + q) % len(word)
        total = (
            prefixes[end] - prefixes[j] + (prefixes[-1] if j + q >= len(word) else 0)
        )
        if total == weight:
            eligible += 1
            both += j in bottom and end in bottom
    require(
        (eligible, both) == (699, 0),
        'near-return windows need not retain bottom endpoints',
    )
    print('Exact walk-neighbor and near-return rejections pass.', flush=True)

    d, nums = geometric.build(rising_word, keep=200, extended=True)
    require(
        sum(j >= len(rising_word) for j in nums) == 37,
        'extended bottom list contains 37 quotients',
    )
    for i, j in combinations(nums, 2):
        if nums[i] != nums[j]:
            bare, _level = strip_native_factors(nums[i] - nums[j])
            require(bare >= d, 'all extended bottom pairs fail exactly')
    result = geometric.quad_test(d, nums)
    require(
        not result['fires'] and result['pairs'] == 19900,
        'all guarded two-pair combinations on fixed extended list fail',
    )
    require(
        geometric.checker.passed, 'geometric recurrence and valuation guards passed'
    )
    print(
        'Exact extended bottom-list pair and guarded-quad rejections pass.', flush=True
    )


def check_ternary_witness(word):
    """Replay the retained 33-step path without a beam search."""
    d, nums, _sizes = build(word, selected={1, 2, 10, 12, 13, 16, 21, 24})
    data = json.loads((HERE / 'assets/ternary_path.json').read_text())
    require(len(data['steps']) == 33, 'retained ternary path has 33 steps')
    n = d
    for step in data['steps']:
        if step is None:
            require(n % 3 == 0, 'free ternary division exact')
            n //= 3
        else:
            i, j, beta, digit = step
            raw = nums[i] - nums[j]
            require(
                geometric.valuation(raw, 2) > 0 and geometric.valuation(raw, 3) == beta,
                'correction has required exact levels',
            )
            correction = raw // 3**beta
            require(
                digit in (-1, 0, 1) and (n + digit * correction) % 3 == 0,
                'guarded ternary digit exact',
            )
            n = (n + digit * correction) // 3
        require(n % 2 == 1, 'path preserves odd nonzero numerator')
    coefficients = {int(j): c for j, c in data['coefficients'].items()}
    numerator = data['constant'] * d + evaluate(coefficients, nums)
    require(
        numerator == 3**43 * n and 0 < abs(n) < d, 'path gives strict small residual'
    )
    require(
        geometric.valuation(numerator, 2) == 0
        and geometric.valuation(numerator, 3) == 44,
        'cleared vector exact levels',
    )
    require(
        data['constant'] == 59049
        and abs(data['constant']) + sum(map(abs, coefficients.values()))
        == 180969519127635,
        'cleared vector retains its full coefficient cost',
    )


def main() -> int:
    """Run all declared finite ranges and both fixed large witnesses."""
    args = evidence_parser(__doc__).parse_args()
    for word in ((1, 2, 2), (1, 1, 3), (1, 2, 1, 2, 1, 3), (1, 1, 2, 1, 1, 4, 1, 1, 3)):
        d, nums, _sizes, collisions = check_word(word, direct=True)
        require(collisions == 0, 'named calibration noncollides')
        check_carries(word, d, nums)
    tested = []
    for k in range(2, 101):
        a = (3**k).bit_length()
        if a - (3 ** (k - 1)).bit_length() == 1:
            word = (1,) * (k - 1) + (a - k + 1,)
            require(
                check_word(word, direct=True)[3] == 0,
                'finite increment-one family noncollides',
            )
            tested.append(k)
    require(len(tested) == 41, '41 increment-one family members')
    count = collisions = 0
    for k in range(1, 8):
        for word in product((1, 2, 3), repeat=k):
            if (1 << sum(word)) <= 3**k:
                continue
            collision = check_word(word, direct=True)[3] > 0
            require(
                collision == all(e == 2 for e in word),
                'finite cell collision exactly terminal repetition',
            )
            collisions += collision
            count += 1
    require((count, collisions) == (2883, 7), 'complete finite cell counts')
    controls = [
        (3, -1, (1, 2), 5, 2),
        (3, -1, (1, 1, 1, 2, 1, 1, 4), 17, 4),
        (5, 1, (1, 1, 5), 13, 3),
        (5, 1, (1, 3, 3), 17, 2),
        (3, 1, (2,), 1, 0),
        (3, 1, (2, 2, 2), 1, 0),
    ]
    for p, offset, word, first, zero_depth in controls:
        d, nums, _sizes, ncollide = check_word(word, p, offset, direct=True)
        require(
            nums[0] == first * d and ncollide == len(nums),
            'complete native integer control collides',
        )
        check_carries(word, d, nums, p, offset, zero_depth)

    w0 = json.loads(
        (
            WIKI
            / 'theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json'
        ).read_text()
    )
    check_fixed(
        w0,
        {1, 2, 160, 167},
        len(w0) + 167,
        {160: 59, len(w0) + 167: -221, 2: 280, 1: -420},
        {160: -59, len(w0) + 167: 221, 2: -278, 1: 417},
        980,
        975,
    )
    data = json.loads((HERE / 'assets/rising_word.json').read_text())
    require(set(data['prefix']) == {'1', '2'}, 'rising word exact alphabet')
    word = [int(e) for e in data['prefix']] + [data['last_exponent']]
    require((len(word), sum(word)) == (190537, 301994), 'rising word length and weight')
    require(word[-1] > 2, 'unique large closing exponent certifies primitive word')
    check_fixed(
        word,
        {0, 1, 2, 14},
        len(word) + 14,
        {0: -401606, len(word) + 14: 1408713, 2: -1458202, 1: 2187303},
        {0: 401606, len(word) + 14: -1408713, 2: 1458204, 1: -2187306},
        5455824,
        5455829,
    )
    check_reset_and_graph()
    check_bottom_calibration()
    check_ternary_witness(word)
    if not args.quick:
        check_geometric_restrictions(word)
    else:
        print(
            'QUICK: finite geometric rejection searches omitted; fixed witnesses retained.'
        )
    print(
        'Checked 2883 cell words, 41 one-block words, named calibrations, controls, fixed witnesses, carries, reset/graph tests, and the finite bottom-list box.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
