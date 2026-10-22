"""Exact controls for the complete-carry-diagram proof attempt.

Run from the repository root with the project interpreter. Uses only the
standard library and tools.Checker; no inputs, output files or cached verdicts.
Checks complete integer normalization, global and discounted identities,
finite all-future pd certification on terminating controls, guarded rewrite
failures, nonnegative presentation changes, and three exact record families.
The latter have a proved power-of-two tail, checked without a quadratic scan
over that tail. Expected runtime is a few seconds and memory below 1 GiB.
Finite agreement proves no residual exclusion or uniform record payment.
"""
from fractions import Fraction

from tools import Checker


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    out = [0] * max(len(a), len(b))
    for i, v in enumerate(a):
        out[i] += v
    for i, v in enumerate(b):
        out[i] += v
    return trim(out)


def scale(a, k):
    return trim([k * v for v in a])


def shift(a, k=1):
    return [0] * k + list(a) if a else []


def mul(a, b):
    out = []
    for i, v in enumerate(b):
        out = add(out, shift(scale(a, v), i))
    return out


def ev(a, z):
    v = 0
    for c in reversed(a):
        v = v * z + c
    return v


def derivative(a, z):
    return ev([i * c for i, c in enumerate(a)][1:], z)


def bits(y):
    return [(y >> i) & 1 for i in range(y.bit_length())]


def normalize(a):
    work = list(a)
    if any(v < 0 for v in work):
        raise ValueError('negative raw coefficient')
    carry = []
    i = 0
    while i < len(work):
        q, work[i] = divmod(work[i], 2)
        carry.append(q)
        if q:
            if i + 1 == len(work):
                work.append(0)
            work[i + 1] += q
        i += 1
    return trim(work), trim(carry)


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def depth(x):
    y = x + 1
    return (y & -y).bit_length() - 1


def horizon(x):
    return 15 * ((x + 1) >> depth(x)).bit_length()


def is_pd(x):
    d = depth(x)
    value = x
    for k in range(horizon(x)):
        if 3 * depth(value) - 2 * k > 3 * d:
            return False
        value = step(value)
    return True


def terminal_orbit(x):
    path = [x]
    for _ in range(10000):
        if path[-1] == 1:
            return path
        path.append(step(path[-1]))
    raise ValueError('terminating control did not terminate within stated cap')


def row(x):
    e = x % 2
    p = bits(x + 1)
    raw = mul(p, [1, 1]) if e else add(p, [1])
    normal, c = normalize(raw)
    return p, raw, normal, c


def marks(seed, v):
    path = terminal_orbit(seed) + [2, 1, 2, 1]
    high = 0
    marked = []
    for i, x in enumerate(path):
        if depth(x) <= v and is_pd(x) and x > high:
            marked.append((i, x))
            high = x
    return marked


def main():
    checks = Checker()
    controls = [1, 2, 3, 5, 8, 12, 13, 20, 27, 350660031]
    total_rows = total_pd = 0
    coefficient_ok = moment_ok = global_ok = pd_ok = horizon_ok = True
    for seed in controls:
        path = terminal_orbit(seed)
        scores = [3 * depth(x) - 2 * i for i, x in enumerate(path)]
        raw_total = bits(seed + 1)
        q_total = []
        for i, x in enumerate(path):
            d = depth(x)
            m = (x + 1) >> d
            h = horizon(x)
            horizon_ok &= m**3 * 27**h <= 32**h
            pd_ok &= is_pd(x) == (scores[i] >= max(scores[i:]))
            total_pd += 1
            p, raw, normal, c = row(x)
            nxt = bits(step(x) + 1)
            coefficient_ok &= (
                normal == shift(nxt)
                and normal == add(raw, mul([-2, 1], c))
                and ev(c, 2) >= 0
                and (c[0] if c else 0) == 1 - x % 2
            )
            y, yn = x + 1, step(x) + 1
            moment_ok &= (
                2 * yn + 4 * derivative(nxt, 2)
                == 2 * (3 ** (x % 2)) * derivative(p, 2)
                + 2 * (x % 2) * y + 2 * ev(c, 2)
            )
            factor = [1, 1] if x % 2 else [1]
            raw_total = add(mul(raw_total, factor), shift([1 - x % 2], i))
            q_total = add(mul(q_total, factor), shift(c, i))
            global_ok &= shift(nxt, i + 1) == add(raw_total, mul([-2, 1], q_total))
            total_rows += 1
    checks.check('finite pd horizon satisfies its exact all-future bound', horizon_ok)
    checks.check('finite verifier agrees with entire terminating controls and cycle tail', pd_ok)
    checks.check('complete normalization and exact bottom injection on all control rows', coefficient_ok)
    checks.check('full source, injection and propagated-carry polynomial identity', global_ok)
    checks.check('exact derivative at two, including both parity branches', moment_ok)
    checks.check('one-hop certification mutation is rejected at source 12',
                 3 * depth(step(12)) - 2 <= 3 * depth(12) and not is_pd(12))
    checks.check('qualified height records retain source 1 and 2 cycle convention',
                 marks(1, 2) == [(0, 1)] and marks(2, 2) == [(1, 1)])
    checks.check('specified actual full-pd record failures',
                 marks(3, 2) == [(0, 3), (1, 5), (2, 8)]
                 and marks(5, 1) == [(0, 5), (1, 8)]
                 and marks(13, 1) == [(0, 13), (1, 20)])
    p, raw, normal, c = row(5)
    u = [0, 0, 1]
    signed = add(p, mul([-2, 1], u))
    restored = add(signed, mul([2, -1], u))
    checks.check('factored carry fails the nonnegative source guard',
                 c == mul([1, 1], u) and signed == [0, 1, -1, 1]
                 and ev(signed, 2) == ev(p, 2) and min(signed) < 0)
    checks.check('signed borrow exactly restores source; dropping debt changes value',
                 restored == p and ev([max(0, v) for v in signed], 2) != ev(p, 2))
    c13 = row(13)[3]
    checks.check('certified record need not have even formal multiplication factor',
                 c13 == [0, 0, 1, 1, 1] and ev(c13, -1) == 1)
    checks.check('dropping upper carries and changing carry sign are detected',
                 normal != add(raw, mul([-2, 1], c[:-1]))
                 and normal != add(raw, mul([2, -1], c)))
    canonical_ok = True
    presentations = 0
    for y in range(1, 65):
        p = bits(y)
        choices = [[y]]
        for i in range(1, len(p)):
            if p[i]:
                choices.append(add(p, shift([2, -1], i - 1)))
        for r in choices:
            p2, d = normalize(r)
            for count in range(4):
                h = [1]
                for _ in range(count):
                    h = mul(h, [1, 1])
                j = [1, 0, 1]
                n, c = normalize(add(mul(h, p), j))
                nr, cr = normalize(add(mul(h, r), j))
                canonical_ok &= p2 == p and nr == n and cr == add(c, mul(h, d))
                presentations += 1
    checks.check('nonnegative presentation change pays exactly the propagated source carries', canonical_ok)
    discount_ok = True
    for seed in controls:
        p0 = bits(seed + 1)
        source = len([b for b in p0 if b])
        injection = spent = Fraction(0)
        ones = 0
        for x in terminal_orbit(seed):
            e = x % 2
            if not e:
                injection += Fraction(1, 1 << ones)
            ones += e
            c = row(x)[3]
            spent += Fraction(sum(c), 1 << ones)
            terminal = Fraction((step(x) + 1).bit_count(), 1 << ones)
            discount_ok &= spent == source + injection - terminal
    checks.check('discounted complete carry budget includes injections and terminal term', discount_ok)
    weighted_ok = critical_ok = True
    z = Fraction(3, 2)
    for seed in controls:
        p0 = bits(seed + 1)
        ones = 0
        b = k = bprime = kcritical = Fraction(0)
        for t, x in enumerate(terminal_orbit(seed)):
            e = x % 2
            if not e:
                b += z**t / (1 + z)**ones
                bprime += Fraction(2**t, 3**ones) * (Fraction(t, 2) - Fraction(ones, 3))
            ones += e
            c = row(x)[3]
            k += z**t * ev(c, z) / (1 + z)**ones
            kcritical += Fraction(2**t * ev(c, 2), 3**ones)
            n = t + 1
            pn = bits(step(x) + 1)
            weighted_ok &= ev(pn, z) * z**n / (1 + z)**ones == ev(p0, z) + b - (2 - z) * k
            ln = Fraction((step(x) + 1) * 2**n, 3**ones)
            critical_ok &= kcritical == (
                Fraction(2**n * derivative(pn, 2), 3**ones)
                + ln * (Fraction(n, 2) - Fraction(ones, 3))
                - derivative(p0, 2) - bprime
            )
    checks.check('exact weighted carry ledger at z = 3/2', weighted_ok)
    checks.check('critical derivative ledger retains injection derivative and terminal term', critical_ok)

    family_ok = tail_pd_ok = family_mutation_ok = True
    family_records = []
    for blocks, exponent in [(1, 8), (2, 278), (3, 11942)]:
        a = 11 * 2**exponent + 19
        family_ok &= a % 27**blocks == 0
        family_mutation_ok &= (11 * 2**(exponent + 1) + 19) % 27**blocks != 0
        starts = []
        for j in range(blocks + 1):
            numerator, rem = divmod(16**(blocks - j) * a, 27**(blocks - j))
            y, mod11 = divmod(numerator - 8, 11)
            family_ok &= rem == mod11 == 0 and y > 1
            starts.append(y)
        x = starts[0] - 1
        prefix = [x]
        for j in range(blocks):
            family_ok &= x + 1 == starts[j] and (x + 1) % 16 == 8
            for e in [1, 1, 1, 0]:
                family_ok &= x % 2 == e
                x = step(x)
                prefix.append(x)
            family_ok &= x + 1 == starts[j + 1]
            family_ok &= 2 * starts[j + 1] > 3 * starts[j]
        family_ok &= x == 2**exponent
        # After this endpoint all depths are 0 until 1 (depth 1),
        # followed by the known 1,2 cycle. Later scores cannot exceed
        # the endpoint's score or the first 1's score.
        scores = [3 * depth(v) - 2 * t for t, v in enumerate(prefix)]
        suffix_max = 3 - 2 * (4 * blocks + exponent)
        pd = []
        for score in reversed(scores):
            suffix_max = max(suffix_max, score)
            pd.append(score == suffix_max)
        pd.reverse()
        high = 0
        records = []
        for t, value in enumerate(prefix):
            tail_pd_ok &= depth(value) <= 3
            if pd[t] and value > high:
                records.append(t)
                high = value
        required = [4 * j + i for j in range(blocks) for i in (0, 1)]
        tail_pd_ok &= records[:2 * blocks] == required
        family_records.append((blocks, exponent, len(records)))
    checks.check('exact (1110)^M controls have a literal power-of-two endpoint', family_ok)
    checks.check('known entire future certifies at least 2M height records at V = 3', tail_pd_ok)
    checks.check('changed terminal exponent breaks the exact ternary source guard', family_mutation_ok)
    print(f'Coverage: {total_rows} complete rows; {total_pd} full-pd decisions; {presentations} continuation/presentation tests.')
    print(f'Record family controls (M, k, prefix records): {family_records}.')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
