"""Exact witnesses for depth payment and complete actual-word potentials.

Called by the owning evidence/main.py. Integer arithmetic only. The
finite samples test the stated identities and counterexamples; proofs
of infinite statements remain on the claim pages. No discovery search
or convergence assumption is used to evaluate an individual potential.
"""

from __future__ import annotations

from collections.abc import Callable
from functools import lru_cache
from itertools import pairwise, product

from tools import Checker

Orbit = tuple[list[int], list[int], list[int], list[int], list[int]]
FullOrbit = Callable[[int], Orbit]


def require(condition: bool, label: str) -> None:
    """Reject an obligation even under python -O."""
    if not condition:
        raise RuntimeError(label)


def shortcut(x: int) -> int:
    """Apply one shortcut-3x+1 step."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def depth(x: int) -> int:
    """Count trailing one bits, including depth zero at even states."""
    require(x >= 0, 'finite binary depth domain')
    y = x + 1
    return (y & -y).bit_length() - 1


def triangular(n: int) -> int:
    """Count nonempty intervals in a run of length n."""
    return n * (n + 1) // 2


def run_energy(x: int) -> int:
    """Sum triangular lengths of every maximal one-run."""
    require(x >= 0, 'run energy domain')
    return sum(triangular(len(s)) for s in bin(x)[2:].split('0'))


def delayed_energy(x: int) -> int:
    """Maximum depth reward under ordinary binary shifts, with rate two."""
    total = best = 0
    while x:
        total += depth(x) - 2
        best = max(best, total)
        x //= 2
    return best


@lru_cache(maxsize=100000)
def virtual_phase(x: int, delayed: bool = False) -> tuple[int, int]:
    """Exact phase maximum, with the first tie chosen and a proved cutoff."""
    energy = delayed_energy if delayed else run_energy
    h = (x + 1).bit_length()
    arg = x + 1
    best = (0, 0)
    require(triangular(3 * h) < 16 * h * h, 'phase tail bound')
    for j in range(h):
        value = energy(arg - 1) - 16 * j * j
        if value > best[0]:
            best = (value, j)
        arg *= 3
    require(0 <= best[0] <= h * (h + 1), 'virtual height bound')
    return best


@lru_cache(maxsize=100000)
def actual_phase(source: int) -> tuple[int, int, int, int]:
    """Return W, earliest horizon, odd count and depth sum.

    The source-height proof makes every horizon with at least 2b odd
    letters negative. This computation uses that cutoff, then checks
    the independently derived sharper contact and clock inequalities.
    """
    require(source > 0, 'actual potential positive integer domain')
    b = source.bit_length()
    x = source
    n = s = total = last_odd_end = 0
    best = (0, 0, 0, 0)
    while s < 2 * b:
        bit, d = x & 1, depth(x)
        total += d
        s += bit
        n += 1
        value = total - 2 * n - s * s
        if value > best[0]:
            require(bit == 1, 'nonzero maximum ends after odd letter')
            a = n - last_odd_end - 1
            require(d >= 2 * s + 2 * a + 1, 'marginal contact depth')
            require(5 * s + 3 * n + 12 * a + 10 <= 6 * b, 'contact clock bound')
            best = (value, n, s, total)
        if bit:
            last_odd_end = n
        x = shortcut(x)
    upper = (3 * b - 7) ** 2 // 24 if b >= 3 else 0
    require(0 <= best[0] <= upper, 'sharp actual source-height bound')
    return best


def coefficients(word: list[int]) -> tuple[int, int]:
    """Return the odd count and native complete-word carry."""
    s = carry = 0
    for n, bit in enumerate(word):
        carry = 3**bit * carry + bit * 2**n
        s += bit
    return s, carry


def dual_and_transport_checks() -> None:
    """Finite canonical dual identities and literal binary transport."""
    count = 0
    for length in range(1, 12):
        for word in product((0, 1), repeat=length):
            s = carry = a = r = 0
            for n, bit in enumerate(word):
                c = (a + bit) % 2
                numerator = 3**bit * a + bit + 3 ** (s + bit) * c
                require(numerator % 2 == 0, 'dual parity')
                a = numerator // 2
                carry = 3**bit * carry + bit * 2**n
                s += bit
                r += 2**n * c
                require(0 <= a < 3**s and 0 <= r < 2 ** (n + 1), 'dual ranges')
                require(2 ** (n + 1) * a == 3**s * r + carry, 'dual affine identity')
                require(
                    a == carry * pow(2, -n - 1, 3**s) % 3**s,
                    'canonical ternary remainder',
                )
                require(
                    r == -carry * pow(3, -s, 2 ** (n + 1)) % 2 ** (n + 1),
                    'canonical source',
                )
                count += 1
    require(count == 40962, 'all dual words through length eleven')
    for x in range(1, 10001):
        if x & 1:
            d = depth(x)
            u = (x + 1) >> d
            require(
                run_energy(shortcut(x)) - run_energy(x)
                == -d + run_energy(3 * u - 1) - run_energy(u - 1),
                'unit replenishment',
            )
            for j in range(5):
                require(
                    run_energy(3**j * (shortcut(x) + 1) - 1)
                    == run_energy(3 ** (j + 1) * (x + 1) - 1) - d,
                    'phase transport',
                )
        else:
            require(run_energy(shortcut(x)) == run_energy(x), 'unshifted even energy')
        require(
            delayed_energy(x) == max(0, depth(x) - 2 + delayed_energy(x // 2)),
            'delayed-energy recursion',
        )
    for m in (2, 4, 8, 16, 32):
        u = (4**m - 1) // 3
        require(
            run_energy(3 * u - 1) - run_energy(u - 1) == 2 * m * m - 2 * m + 1,
            'symbolic refill samples',
        )
    for k in range(1, 7):
        b = 16 * 3 ** (k - 1)
        quotient, rem = divmod(2**b - 1, 3**k)
        require(rem == 0, 'resonance integrality')
        x = 2 * quotient - 1
        px, jx = virtual_phase(x)
        py, jy = virtual_phase(shortcut(x))
        require(depth(x) == 1 and (jx, jy) == (k, k - 1), 'resonance global phases')
        require(py - px == 16 * (2 * k - 1) - 1, 'resonance phase-boundary price')


def cp_counterexample(full_orbit: FullOrbit) -> None:
    """Reconstruct the failed cumulative budget and its exact scope."""
    source, n = 103561, 51
    xs, word, ds, _, _ = full_orbit(source)
    s, carry = coefficients(word[:n])
    require(xs[n] == 20709116 and sum(ds[:n]) == 193, 'CP actual endpoint and depth')
    require(
        ''.join(map(str, word[:n]))
        == '101110111111111111111110101011111011011110000101001',
        'CP complete word',
    )
    require((s, carry) == (37, 931972408610411125), 'CP complete carry')
    require(2**n * xs[n] == 3**s * source + carry, 'CP native identity')
    require(
        (virtual_phase(source), virtual_phase(xs[n])) == ((8, 0), (73, 0)),
        'CP global phase values',
    )
    require(
        73 - 8 + 193 - 102 == 156 > triangular(source.bit_length()) == 153,
        'CP strict refutation',
    )
    require(xs[6] == 131071, 'CP depth-seventeen entry')
    totals = [0]
    for d in ds[:-1]:
        totals.append(totals[-1] + d - 2)
    peak = max(totals)
    require((peak, totals.index(peak)) == (115, 21), 'CP depth-only scope')
    repaired = [
        totals[k] + virtual_phase(x, True)[0] - virtual_phase(source, True)[0]
        for k, x in enumerate(xs)
    ]
    require(
        (max(repaired), repaired.index(max(repaired))) == (124, 17),
        'delayed repair complete-path maximum',
    )
    require(
        virtual_phase(source, True)[0] == 0 and virtual_phase(xs[n], True)[0] == 31,
        'delayed repair endpoints',
    )
    xs, _, ds, _, _ = full_orbit(27)
    require(
        xs[44] == 3077 and sum(ds[:44]) - 44 == 34 > 15, 'rate-one depth-only failure'
    )


def even_refill_family() -> None:
    """Check exact global phases and the complete six-letter repayment."""
    for b in (60, 78, 96, 114, 150, 204):
        numerator = 2 ** (b + 3) - 53
        m, rem = divmod(numerator, 27)
        require(
            rem == 0 and m & 1 and m.bit_length() == b - 1, 'refill original source'
        )
        q = (2**b - 1) // 9
        x, y = 4 * q - 2, 2 * q - 1
        require(shortcut(m) == x and shortcut(x) == y, 'refill actual first two steps')
        expected = [
            (triangular(b - 4) - 152, 3),
            (triangular(b - 4) - 71, 2),
            (triangular(b - 3) - 67, 2),
        ]
        require(
            [virtual_phase(z, True) for z in (m, x, y)] == expected,
            'refill global maximizing phases',
        )
        z, word, total = m, [], 0
        for _ in range(6):
            word.append(z & 1)
            total += depth(z)
            require(actual_phase(z)[0] == 0, 'actual repair removes virtual energy')
            z = shortcut(z)
        require(word == [1, 0, 1, 0, 0, 1] and total == 3, 'complete repayment word')
        require(
            z == 2 ** (b - 3) and 64 * z == 27 * m + 53,
            'complete repayment affine cell',
        )
        require(
            virtual_phase(z, True)[0] == actual_phase(z)[0] == 0,
            'complete repayment terminal',
        )


def actual_identity_checks(full_orbit: FullOrbit) -> None:
    """Check complete prices, contact cells and monotone endpoints."""
    for m in (1, 7, 27, 6471, 103561, 837799, 2**65 - 1):
        xs, word, ds, _, _ = full_orbit(m)
        a = [0]
        ss = [0]
        carries = [0]
        for n, bit in enumerate(word):
            a.append(a[-1] + ds[n] - 2)
            ss.append(ss[-1] + bit)
            carries.append(3**bit * carries[-1] + bit * 2**n)
        w0, p0, q0, _ = actual_phase(m)
        previous_endpoint = p0
        bill = 0
        for n in range(len(word)):
            wx = actual_phase(xs[n])[0]
            wy, h, s, total = actual_phase(xs[n + 1])
            endpoint = n + 1 + h
            require(endpoint >= previous_endpoint, 'monotone earliest endpoints')
            previous_endpoint = endpoint
            sigma = ds[n] + total - 2 * (h + 1) - (s + word[n]) ** 2 - wx
            require(sigma <= 0, 'complete changed-cell loss')
            if word[n]:
                q = s + 1
                require(wy - wx == 2 - ds[n] + 2 * q - 1 + sigma, 'exact odd price')
                bill += 2 * q - 1 + sigma
            else:
                require(
                    wy - wx == 2 + sigma and wx == max(0, wy - 2), 'exact even price'
                )
                bill += sigma
            require(bill == wy - w0 + a[n + 1], 'cumulative signed bill')
            if endpoint < len(xs):
                require(
                    bill == a[endpoint] - a[p0] + q0 * q0 - s * s,
                    'endpoint refresh identity',
                )
                if h:
                    t = endpoint - 1
                    numerator = 3 ** ss[t] * m + carries[t] + 2**t
                    require(
                        numerator % 2 ** (t + ds[t]) == 0,
                        'complete original-source contact',
                    )


def pd_packet_checks(full_orbit: FullOrbit) -> None:
    """Recover full-future pd flags and the nine local countercells."""
    rows = [
        ('virtual', 837799, 1, 42, 52, 34, 8, 6305),
        ('virtual', 837799, 2, 29, 52, 49, 13, 69568651),
        ('virtual', 837799, 3, 20, 52, 46, 21, 45671355827),
        ('delayed', 103561, 1, 45, 53, 22, 3, 53),
        ('delayed', 837799, 2, 29, 52, 25, 13, 69568651),
        ('delayed', 837799, 3, 20, 52, 23, 21, 45671355827),
        ('actual', 5673, 1, 28, 44, 39, 14, 4774777),
        ('actual', 5673, 2, 28, 49, 38, 18, 391016777),
        ('actual', 5673, 3, 28, 53, 33, 20, 3529636753),
    ]
    for mode, m, span, start, end, excess, odds, carry in rows:
        xs, word, ds, _, heads = full_orbit(m)
        require(
            heads.index(end) - heads.index(start) == span, 'consecutive pd packet span'
        )
        require(start + 1 >= m.bit_length(), 'original source stabilization')
        s0, t0 = coefficients(word[: start + 1])
        require(
            -t0 * pow(3, -s0, 2 ** (start + 1)) % 2 ** (start + 1) == m,
            'actual stabilized source residue',
        )
        s, t = coefficients(word[start:end])
        require((s, t) == (odds, carry), 'complete packet carry')
        require(
            2 ** (end - start) * xs[end] == 3**s * xs[start] + t,
            'complete packet affine equation',
        )
        if mode == 'actual':
            change = actual_phase(xs[end])[0] - actual_phase(xs[start])[0]
        else:
            change = (
                virtual_phase(xs[end], mode == 'delayed')[0]
                - virtual_phase(xs[start], mode == 'delayed')[0]
            )
        require(
            change + sum(ds[start:end]) - 2 * (end - start) == excess > 0,
            'strict local payment counterexample',
        )
    for m in (7, 27, 703, 2553, 5673, 37375, 77031, 837799):
        _, word, ds, es, heads = full_orbit(m)
        for left, right in pairwise(heads):
            d, dp = ds[left], ds[right]
            gap = word[left + d : right]
            require(gap and gap[0] == gap[-1] == 0, 'whole gap between pd heads')
            if es[left + d] > 0:
                require(2 * len(gap) < 3 * dp, 'guarded H1 gap price')
            require(3 * dp <= 5 * d + 2 * len(gap), 'other pd inequality')


def formal_word_check() -> None:
    """Check the formal relaxation witness without calling it an integer orbit."""
    ds, runs = [], []
    for j in range(1, 4097):
        d = j.bit_length()
        ds.extend(range(d, 0, -1))
        ds.append(0)
        runs.extend([j] * (d + 1))

    def tape_w(n: int) -> int:
        b = (runs[n] + 2).bit_length()
        s = total = h = best = 0
        while s < 2 * b:
            require(n + h < len(ds), 'formal lookahead not truncated')
            d = ds[n + h]
            total += d
            s += int(d > 0)
            h += 1
            best = max(best, total - 2 * h - s * s)
        return best

    require(tape_w(0) == 0, 'formal initial potential')
    s = total = 0
    for n in range(1, 10001):
        zeros = n - 1 - s
        require(2 * ds[n - 1] <= 6 + s - zeros, 'formal strengthened eliminated height')
        total += ds[n - 1]
        s += int(ds[n - 1] > 0)
        require(total <= s * (s + 1) // 2, 'formal coarse accumulated height')
        require(3 * total <= 9 * s + s * (s - 1), 'formal sharper accumulated height')
        if n == 103:
            require(
                (total, s, tape_w(n)) == (213, 82, 0),
                'formal triangular-budget witness',
            )
            require(total - 2 * n + tape_w(n) == 7 > 6, 'formal strict failure')
    require(
        (total, s, tape_w(10000)) == (45912, 8999, 7), 'formal depth-average sample'
    )
    word = [int(d > 0) for d in ds[:4]]
    require(word == [1, 0, 1, 1], 'formal initial word')
    s, carry = coefficients(word)
    require((s, carry) == (3, 29), 'formal complete initial carry')
    residue = -carry * pow(3, -s, 16) % 16
    require(residue == 9 and residue >= 8, 'formal B=3 source incompatibility')


def run_checks(check: Checker, full_orbit: FullOrbit) -> None:
    """Run every retained new witness in both full and quick modes."""
    dual_and_transport_checks()
    check.check('canonical dual digits and binary-phase transport', True)
    cp_counterexample(full_orbit)
    check.check('L12611 complete original-source counterexample', True)
    even_refill_family()
    check.check('delayed-energy even refills and complete actual repayment', True)
    actual_identity_checks(full_orbit)
    check.check('L12612 finite maxima, contacts, and endpoint accounting', True)
    pd_packet_checks(full_orbit)
    check.check('one/two/three complete pd packet failures for three potentials', True)
    formal_word_check()
    check.check(
        'L12614 formal relaxation witness and failed source compatibility', True
    )
