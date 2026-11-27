"""Exact block guards, inverse clocks, residue pruning and repetitions."""

from __future__ import annotations

import itertools

from util.energies import require


def native_clock_check() -> dict[str, object]:
    """Replay joint block guards and the exact inverse-clock increment."""

    def successor(t: int) -> tuple[int, int] | None:
        d = 8 if t % 128 == 88 else 9 if t % 128 == 19 else None
        return None if d is None else ((243 * t - d) // 128, d)

    def predecessor(t: int) -> int | None:
        a = 128 * t % 243
        return (128 * t + 243 - a) // 243 if a in (234, 235) else None

    def backdepth(t: int) -> int:
        b = 0
        while (p := predecessor(t)) is not None:
            require(0 < p < t, 'exact block arithmetic')
            t = p
            b += 1
        return b

    def native(t: int, d: int) -> int:
        x = 36 * t - 5
        word = '1101110' if d == 8 else '1110110'
        for bit in map(int, word):
            require(x > 1 and x % 2 == bit, 'exact block arithmetic')
            x = (3 * x + 1) // 2 if bit else x // 2
        require(x == 36 * ((243 * t - d) // 128) - 5, 'exact block arithmetic')
        return x

    edges = 0
    smallest_drop = None
    for t in range(1, 131073):
        if (edge := successor(t)) is None:
            continue
        y, d = edge
        require(t < y < 2 * t and predecessor(y) == t, 'exact block arithmetic')
        require(native(t, d) == 36 * y - 5, 'exact block arithmetic')
        require(backdepth(y) == backdepth(t) + 1, 'exact block arithmetic')
        drop = t.bit_length() - y.bit_length() + 2
        require(drop >= 1, 'exact block arithmetic')
        edges += 1
        smallest_drop = drop if smallest_drop is None else min(smallest_drop, drop)
    return {'native_edges': edges, 'minimum_rank_drop': smallest_drop}


def certificate(depth: int) -> dict[str, object]:
    """Exhaust the stated bounded inverse-residue tree."""
    bound = (1 << 2 * depth - 1) - 1
    rows = [(0, 0)]
    A, M = (1, 1)
    counts = []
    for k in range(1, depth + 1):
        nxt = []
        inv = pow(A, -1, 243)
        for r, D in rows:
            require((A * r + D) % M == 0, 'exact block arithmetic')
            q = (A * r + D) // M
            for digit in (8, 9):
                j = (-128 * q - digit) * pow(128, -1, 243) * inv % 243
                rr = r + M * j
                DD = 128 * D + digit * M
                MM = 243 * M
                AA = 128 * A
                require((AA * rr + DD) % MM == 0, 'exact block arithmetic')
                least = rr if rr else MM
                if least <= bound:
                    x = least
                    for _ in range(k):
                        rem = 128 * x % 243
                        require(rem in (234, 235), 'exact block arithmetic')
                        xx = (128 * x + 243 - rem) // 243
                        require(0 < xx < x, 'exact block arithmetic')
                        x = xx
                    nxt.append((rr, DD))
        A *= 128
        M *= 243
        rows = nxt
        counts.append(len(rows))
        if not rows:
            return {
                'depth': depth,
                'terminal_upper_bound': bound,
                'surviving_residue_counts': counts,
                'eliminated_at_inverse_depth': k,
                'result': 'exact exclusion',
            }
        if len(rows) > 1000000:
            return {'depth': depth, 'result': 'work cap', 'counts': counts}
    return {
        'depth': depth,
        'result': 'counterexample',
        'witness': min((r or M for r, _ in rows)),
        'counts': counts,
    }


def repetition_check() -> dict[str, object]:
    """Check repeated-word divisibility on the declared literal word domain."""
    p, q = (243, 128)
    tests = 0
    examples = []
    for length in range(1, 7):
        for ds in itertools.product((8, 9), repeat=length):
            D = 0
            for i, d in enumerate(ds):
                D = p * D + d * q**i
            M = p**length - q**length
            require(8 * M <= 115 * D <= 9 * M, 'exact block arithmetic')
            for repeats in (1, 2, 3, 7):
                modulus = q ** (length * repeats)
                source = D * pow(M, -1, modulus) % modulus
                source = source or modulus
                defect = M * source - D
                require(0 < defect < p**length * source, 'exact block arithmetic')
                require(
                    defect % modulus == 0 and modulus <= defect,
                    'exact block arithmetic',
                )
                t = source
                for d in ds * repeats:
                    require((p * t - d) % q == 0, 'exact block arithmetic')
                    y = (p * t - d) // q
                    require(0 < t < y < 2 * t, 'exact block arithmetic')
                    n = 36 * t - 5
                    for bit in map(int, '1101110' if d == 8 else '1110110'):
                        require(n > 1 and n % 2 == bit, 'exact block arithmetic')
                        n = (3 * n + 1) // 2 if bit else n // 2
                    require(n == 36 * y - 5, 'exact block arithmetic')
                    t = y
                tests += 1
                if length <= 2 and repeats in (2, 7):
                    examples.append(
                        {
                            'digits': ds,
                            'repeats': repeats,
                            'minimum_source': source,
                            'positive_defect': defect,
                            'required_divisor': modulus,
                        }
                    )
    out = {
        'tests': tests,
        'examples': examples,
        'proved_symbolically': 'Any W^r realization has 128^(L*r)<=((243^L-128^L)*t-D)<243^L*t. Thus no positive integer has an eventually periodic allowed block itinerary.',
        'scope': 'Aperiodic itineraries and the uniform inverse-clock bound remain open.',
    }
    return out


def check() -> dict[str, object]:
    """Replay every declared exact obligation for this component."""
    native = native_clock_check()
    require(native['native_edges'] == 2048, 'complete native test range')
    certificates = [
        certificate(d) for d in (1, 2, 3, 4, 5, 6, 8, 12, 16, 24, 32, 48, 64)
    ]
    require(
        all(c['result'] == 'exact exclusion' for c in certificates),
        'every stated finite clock bound',
    )
    require(
        certificates[-1]['eliminated_at_inverse_depth'] == 19,
        '127-bit inverse-depth bound',
    )
    repetitions = repetition_check()
    require(repetitions['tests'] == 504, 'complete repeated-word test domain')
    return {
        'native': native,
        'finite_clock_certificates': certificates,
        'repeated_word_tests': repetitions['tests'],
    }
