"""Exact author evidence for L8405 and L8406.

From the repository root:
  uv run --no-sync python <this file>
  uv run --no-sync python -O <this file>
Reads only assets/fixtures.json relative to this file; uses tools.Checker
and integer/Fraction arithmetic. Full default and --quick have identical
coverage: complete finite trajectories for the named sources; the eight
self events; delayed-word witnesses; exhaustive small-source comparison of
the endpoint selector and direct affine word enumeration; full cycle tails;
recurrence-prefix maxima; finite valuation-family and control fixtures.
Expected runtime: comfortably under a minute, below 1 GiB. Writes no files.
Universal height, recurrence and family claims rely on the written proofs.
No independent review or actual-source occurrence theorem is certified.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)


def need(ok: bool, label: str) -> None:
    """Record an obligation, including under optimized Python."""
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def step(x: int) -> int:
    """The positive shortcut map."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def vp(x: int, p: int) -> int:
    """Valuation of a nonzero ordinary integer."""
    need(x != 0, 'nonzero valuation input')
    x = abs(x)
    result = 0
    while x % p == 0:
        result += 1
        x //= p
    return result


def trajectory(n: int) -> list[int]:
    """Complete a retained ordinary trajectory; reject exhaustion."""
    need(n > 0, 'positive ordinary original')
    z = [n]
    seen = {n}
    while z[-1] != 1:
        need(len(z) <= 5000, 'finite trajectory guard not exhausted')
        x = step(z[-1])
        need(x > 0 and x not in seen, 'positive unrepeated pre-cycle trajectory')
        z.append(x)
        seen.add(x)
    return z


def prices(z: list[int]) -> list[F]:
    """Complete original prefix multipliers."""
    p = [F(1)]
    for x in z[:-1]:
        p.append(p[-1] * (F(3, 2) if x & 1 else F(1, 2)))
    return p


def before_floor(p: list[F]) -> int:
    """Number of target cuts before the first original price below one."""
    return next((t for t in range(1, len(p)) if p[t] < 1), len(p) - 1)


def word(z: list[int], s: int, u: int) -> str:
    """Read only actual input parities."""
    return ''.join(str(x & 1) for x in z[s:u])


def gain(bits: str) -> F:
    """Exact word multiplier."""
    return F(3 ** bits.count('1'), 1 << len(bits))


def literal(n: int, bits: str) -> int:
    """Replay every ordinary positive parity."""
    x = n
    for bit in bits:
        need(x > 0 and x % 2 == int(bit), 'literal positive parity')
        x = step(x)
    return x


def inverse(endpoint: int, bits: str) -> int | None:
    """Return a guarded positive inverse, or reject the word."""
    x = endpoint
    for bit in reversed(bits):
        if bit == '1':
            if (2 * x - 1) % 3:
                return None
            x = (2 * x - 1) // 3
        else:
            x *= 2
        need(x > 0 and x % 2 == int(bit), 'inverse positivity and parity')
    return x


def direct_maxima(z: list[int], p: list[F]) -> dict:
    """Independent enumeration using affine carries, not endpoint valuation."""
    result = {}
    end = before_floor(p)
    for s in range(1, len(z) - 1):
        if not (z[s] & 1):
            continue
        carry = weight = 0
        for u in range(s + 1, len(z)):
            length = u - s
            if z[u - 1] & 1:
                carry = 3 * carry + (1 << (length - 1))
                weight += 1
            denominator = 3**weight
            g = F(denominator, 1 << length)
            for t in range(min(s, end)):
                numerator = (z[t] << length) - carry
                if g <= p[t] or numerator % denominator:
                    continue
                m = numerator // denominator
                need(m > 0, 'direct affine inverse positive')
                key = (t, u)
                if key not in result or g > result[key][0]:
                    result[key] = (g, s, m)
    return result


def first_crossing(z: list[int], p: list[F], t: int, s: int, u: int) -> None:
    """Retain an actual suffix and verify the complete original price."""
    current = F(1)
    for start in range(u - 1, s - 1, -1):
        current *= F(3, 2) if z[start] & 1 else F(1, 2)
        if current <= p[t]:
            continue
        bits = word(z, start, u)
        m = inverse(z[t], bits)
        need(m is not None, 'first-crossing inverse stays integral')
        need(literal(m, bits) == z[t], 'first-crossing literal endpoint')
        need(current <= F(3, 2) * p[t], 'first-crossing price interval')
        need(bits[0] == '1', 'first-crossing initial odd bit')
        prefix = F(1)
        for bit in bits[:-1]:
            prefix *= F(3, 2) if bit == '1' else F(1, 2)
            need(prefix >= current / p[t], 'every proper forward prefix floor')
        return
    need(False, 'strict donor must have a first crossing')


def selected_maxima(z: list[int], p: list[F]) -> dict:
    """Compute the exact two-endpoint selector on the declared finite domain."""
    result = {}
    odd_positions = []
    end = before_floor(p)
    for u in range(1, len(z)):
        if z[u - 1] & 1:
            odd_positions.append(u - 1)
        for t in range(min(end, u - 1)):
            need(z[u] != z[t], 'distinct endpoints on retained pre-cycle domain')
            r = vp(z[u] - z[t], 3)
            best = None
            for a in range(1, min(r, len(odd_positions)) + 1):
                s = odd_positions[-a]
                if s <= t:
                    break
                g = p[u] / p[s]
                if best is None or g > best[0]:
                    best = (g, s, a)
            if best is None or best[0] <= p[t]:
                continue
            g, s, a = best
            bits = word(z, s, u)
            m = inverse(z[t], bits)
            need(m is not None, 'selected valuation pays every inverse guard')
            need(
                m == z[s] + ((z[t] - z[u]) // (3**a)) * (1 << (u - s)),
                'exact source-conditioned inverse formula',
            )
            need(literal(m, bits) == z[t], 'selected ordinary merge')
            need(F(3, 2) ** r > p[t], 'necessary valuation threshold')
            cap = F(z[t] + 1) / p[t]
            need(m + 1 < cap, 'full original finite source cap')
            need((z[s] - m) % (1 << (u - s)) == 0, 'same actual binary cylinder')
            if z[s] >= cap:
                lag = s - t
                need(
                    F((1 << (3 * lag)) * (z[t] + 1) ** 2) < 3 ** (3 * lag) * cap**5,
                    'exact rational lag bound at finite cap',
                )
            first_crossing(z, p, t, s, u)
            result[(t, u)] = (g, s, m)
    return result


def tail_hits(z: list[int], p: list[F]) -> list:
    """Only expanding odd-start words in the eventual 1,2 cycle."""
    need(z[-1] == 1, 'complete tail is certified')
    hits = []
    for t in range(before_floor(p)):
        for bits in ('1', '101'):
            if gain(bits) <= p[t]:
                continue
            m = inverse(z[t], bits)
            if m is not None:
                need(literal(m, bits) == z[t], 'eventual-cycle donor replay')
                hits.append((t, bits, m))
    return hits


def recurrence_fixture(item: dict, trajectories: dict) -> None:
    """Complete binary-prefix maximum, including both eventual phases."""
    n, m, offset = item['n'], item['m'], item['offset']
    z = trajectories[n]
    z_m = trajectory(m)
    need(z_m[offset] == n, 'fixed merge clock offset')
    need(gain(word(z_m, 0, offset)) == F(9, 8), 'strict entrance price')
    phases = [*z, 2]
    need(all(x != m for x in phases), 'no zero difference in recurrence test')
    contacts = []
    for s, x in enumerate(phases):
        v = vp(x - m, 2)
        contacts.append((s, x, v))
        y = m
        for _ in range(v):
            need(x % 2 == y % 2, 'common prefix parity')
            x, y = step(x), step(y)
        need(x % 2 != y % 2, 'first parity disagreement')
    largest = max(v for _, _, v in contacts)
    need(largest == item['maximum'], 'complete recurrence-prefix maximum')
    need(z[item['witness_clock']] == item['witness_value'], 'maximizing ordinary phase')
    need(vp(item['witness_value'] - m, 2) == largest, 'maximizing contact')
    represented = [
        t
        for t in range(len(z) - 1)
        if any(s > t and v >= t + offset for s, _, v in contacts)
    ]
    need(represented == item['represented_targets'], 'exact represented targets')
    need(vp(1 - m, 2) == 1 and vp(2 - m, 2) == 0, 'both infinite tail phases')
    need(
        z_m.index(1) > largest and z_m.index(2) > largest,
        'later repeated target values require longer unavailable histories',
    )


def valuation_fixture(h: int) -> None:
    """Ordinary full-depth-zero family with arbitrary released valuation."""
    e = 2 * 3 ** (h - 1)
    n = 1 << e
    z = [n]
    for _ in range(e + 2 * h):
        z.append(step(z[-1]))
    need(z[-1] == 1 and vp(n - 1, 3) == h, 'exact family endpoint and valuation')
    odd = [j for j in range(1, len(z) - 1) if z[j] & 1]
    need(len(odd) == h, 'all required odd inputs available')
    values = []
    for a in range(1, h + 1):
        s = odd[-a]
        bits = word(z, s, len(z) - 1)
        need(bits == '10' * a, 'shortest eligible actual suffix')
        m = inverse(n, bits)
        need(m == 1 + F(4, 3) ** a * (n - 1), 'exact family inverse')
        need(m is not None and m > n, 'eligible inverse enlarges the source')
        values.append(gain(bits))
    need(max(values) == F(3, 4), 'valuation does not imply positive gain')
    depth = 3  # Exact full envelope at endpoint 1 on the 1,2 cycle.
    for x in reversed(z[:-1]):
        depth = max(3 * vp(x + 1, 2), depth - 2)
    need(depth == 0, 'full original depth envelope is zero')


def formal(bits: str, x: int | F, q: int, sign: int) -> F:
    """Formal cousin branches, used only to test unchanged identities."""
    x = F(x)
    for bit in bits:
        x = (q * x + sign) / 2 if bit == '1' else x / 2
    return x


def main() -> int:
    """Check every retained input and the declared finite proof obligations."""
    evidence_parser(__doc__).parse_args()
    data = json.loads((HERE / 'assets' / 'fixtures.json').read_text())
    sources = data['selector_sources']
    need(
        sources == [4, 13, 27, 31, 67, 4637979, 6631675, 210964383],
        'complete declared ordinary-source domain',
    )
    need(
        data['direct_comparison_sources'] == [4, 13, 27, 31, 67],
        'complete independent comparison domain',
    )
    need(data['all_future_absent_sources'] == [4, 13, 27], 'complete absence domain')
    need(
        len(data['self_events']) == 8
        and {tuple(row[:3]) for row in data['self_events']}
        == {
            (4637979, 144, 145),
            (4637979, 144, 146),
            (4637979, 144, 147),
            (4637979, 145, 147),
            (6631675, 185, 186),
            (6631675, 186, 188),
            (6631675, 187, 190),
            (210964383, 236, 237),
        },
        'complete self-event clock coverage',
    )
    need(
        len(data['delayed_events']) == 8
        and {tuple(row[:2]) for row in data['delayed_events']}
        == {(31, 0), (31, 1), (31, 2), (31, 3), (31, 4), (31, 5), (67, 0), (67, 1)},
        'complete delayed target coverage',
    )
    need(
        data['self_excluded_cuts'] == [[31, 36, 3644], [31, 41, 3077], [31, 42, 4616]],
        'complete self-exclusion witnesses',
    )
    need(
        len(data['recurrence']) == 2
        and {(r['n'], r['m'], r['offset']) for r in data['recurrence']}
        == {(31, 27, 3), (67, 59, 3)},
        'complete recurrence domain',
    )
    need(data['valuation_family'] == list(range(1, 7)), 'complete family test domain')
    trajectories = {n: trajectory(n) for n in sources}
    original_prices = {n: prices(z) for n, z in trajectories.items()}
    selected = {}
    for n in sources:
        z, p = trajectories[n], original_prices[n]
        selected[n] = selected_maxima(z, p)
        if n in data['direct_comparison_sources']:
            need(
                selected[n] == direct_maxima(z, p),
                f'endpoint selector equals direct word enumeration at {n}',
            )
        if n in data['all_future_absent_sources']:
            need(
                not selected[n] and not tail_hits(z, p),
                f'complete pre-floor all-future absence at {n}',
            )

    for n, t, u, m in data['self_events']:
        z, p = trajectories[n], original_prices[n]
        bits = word(z, t, u)
        need(inverse(z[t], bits) == m, 'retained strict self inverse')
        need(literal(m, bits) == z[t] and m < n, 'self witness literal descent')
        need(
            gain(bits) > p[t] and all(x >= 1 for x in p[: t + 1]),
            'self witness beats complete original prefix before floor failure',
        )
        difference = z[t] - m
        need(
            difference > 0 and difference % (1 << (u - t)) == 0,
            'positive integral binary decrement',
        )
        need(1 << (u - t) < z[t], 'self-template binary horizon')
        need(gain(bits) ** 5 < z[t] ** 3, 'rational self-gain upper bound')

    for n, t, s, u, m in data['delayed_events']:
        z, p = trajectories[n], original_prices[n]
        bits = word(z, s, u)
        need(
            inverse(z[t], bits) == m and literal(m, bits) == z[t],
            'retained delayed literal inverse',
        )
        need(p[t] / gain(bits) == F(8, 9), 'full delayed witness price')
        first_crossing(z, p, t, s, u)

    for n, t, x in data['self_excluded_cuts']:
        z, p = trajectories[n], original_prices[n]
        need(z[t] == x, 'retained self-excluded target')
        bound = (x - 1).bit_length() - 1
        need(p[t] >= F(3, 2) ** bound, 'exact finite self-template exclusion')
        z_m = trajectory(27)
        need(z_m[t + 3] == x, 'strict merging ancestor persists at excluded cut')
        need(prices(z_m)[t + 3] / p[t] == F(9, 8), 'persistent strict gain')

    for item in data['recurrence']:
        recurrence_fixture(item, trajectories)
    for h in data['valuation_family']:
        valuation_fixture(h)

    need(
        literal(3, '110') == 4 and gain('110') == F(9, 8),
        'strict merge exists at the future-template counterexample',
    )
    need(literal(11, '110') == 13, 'second merge versus donor counterexample')
    need(formal('110', 27, 3, -1) - 31 == F(-5, 4), 'unchanged 3x-1 contraction fails')
    need(formal('110', 27, 5, 1) - 31 == F(217, 4), 'unchanged 5x+1 contraction fails')
    need(
        formal('110', 5, 3, -1) == 5 and F(6) / gain('110') < 6,
        'native positive 3x-1 cycle defeats the shifted cap',
    )
    need(3**5 < 2**8 and 3 < 4 < 5, 'exact exponent control inequalities')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
