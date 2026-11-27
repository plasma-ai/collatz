"""Exact author checks for L10369--L10372 and the source-surgery selectors.

From the repository root run uv run --no-sync python with this file's path.
Default and --quick have identical coverage. Uses exact integers and Fractions,
the shared Checker, and the parent gap-trades fixtures at their retained path.
Checks all signed starts below 32, high-state and phase inequalities, four late
trade words and their complete small representatives, native controls, and
complete bounded selectors for all four inherited fixtures. Also checks
quarter-companion depth amplification, full-envelope certificates, complete
finite ancestor exclusions, rounded-center selections, and finite cap exits.
Runtime under a minute; memory below one GiB. Writes no files. Universal
conclusions rely on their written proofs, not extrapolation of finite searches.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)


def need(ok: bool, label: str) -> None:
    """Retain nonvacuous obligations under Python optimization as well."""
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def step(x: int, q: int = 3, c: int = 1) -> int:
    """Apply the native shortcut map."""
    return (q * x + c) // 2 if x & 1 else x // 2


def carry(word: str, q: int = 3) -> int:
    """Compute the actual affine constant from its ordered letters."""
    value = 0
    for i, b in enumerate(word):
        if b == '1':
            value = q * value + (1 << i)
    return value


def replay(x: int, word: str, q: int = 3, c: int = 1) -> int:
    """Check positivity and every native parity before stepping."""
    for b in word:
        need(x > 0 and x % 2 == int(b), 'positive literal forward input')
        x = step(x, q, c)
    return x


def inverse(x: int, word: str, q: int = 3, c: int = 1) -> int | None:
    """Reject unpaid divisions; replay every successful inverse literally."""
    endpoint = x
    for b in word[::-1]:
        if b == '1':
            if (2 * x - c) % q:
                return None
            x = (2 * x - c) // q
        else:
            x *= 2
        need(x > 0 and x % 2 == int(b), 'positive literal inverse input')
    need(replay(x, word, q, c) == endpoint, 'inverse forward replay')
    return x


def residue(word: str, q: int = 3, c: int = 1) -> int:
    """Keep every remaining odd-prime digit of an actual endpoint."""
    mod = q ** word.count('1')
    return c * carry(word, q) * pow(1 << len(word), -1, mod) % mod


def minzeros(r: int, a: int, budget: int) -> tuple[int, str] | None:
    """Exhaust the specified ternary inverse tree, with no leading zeroes."""
    visits = 0
    powers = [3**j for j in range(a + 1)]

    @lru_cache(None)
    def visit(r: int, a: int, budget: int) -> tuple[int, str] | None:
        nonlocal visits
        visits += 1
        need(visits <= 2_000_000, 'finite selector guard not exhausted')
        if a == 0:
            return 0, ''
        if r % 3 == 0:
            return None
        best = None
        if r % 3 == 2:
            trial = visit(((2 * r - 1) // 3) % powers[a - 1], a - 1, budget)
            if trial is not None:
                best = trial[0], trial[1] + '1'
        if budget and (best is None or best[0] > 0):
            trial = visit(2 * r % powers[a], a, budget - 1)
            if trial is not None and (best is None or trial[0] + 1 < best[0]):
                best = trial[0] + 1, trial[1] + '0'
        return best

    return visit(r % powers[a], a, budget)


def greedy(x: int, a: int, budget: int, protect_unit: bool) -> tuple[str | None, str]:
    """Test immediate odd choice, optionally protecting its next ternary unit."""
    backward = ''
    e = 0
    while a:
        if x % 3 == 0:
            return None, 'divisible'
        allowed = (2 * x - 1) % 3 == 0
        if allowed and protect_unit and a > 1:
            allowed = ((2 * x - 1) // 3) % 3 != 0
        if allowed:
            x = (2 * x - 1) // 3
            a -= 1
            backward += '1'
        elif e < budget:
            x *= 2
            e += 1
            backward += '0'
        else:
            return None, 'budget'
    return backward[::-1], 'ok'


def signed_entries() -> None:
    """Check the complete small-source table, both cycles, and phase prices."""
    table = {}
    for start in range(1, 32):
        x, score = start, 0
        seen = set()
        while x not in seen and x != 17:
            need(len(seen) < 1000, 'signed finite entry classification completed')
            seen.add(x)
            score += 4 if x & 1 else -7
            x = step(x, 3, -1)
        if x == 17:
            table[start] = score
        else:
            need(x in {1, 5, 7, 10}, 'other small starts enter disjoint cycles')
        if start < 5:
            need(x == 1, 'no positive ancestor of five below five')
    need(table == {17: 0, 21: -2, 23: -3, 25: -4, 31: -6}, 'complete entry table')
    need(2**7 * 63**4 < 3**7 * 31**4, 'exact high-state bound')
    need(F(61, 31) < 2 and 2**11 < 3**7, 'strict first-entry payment')
    for start, word, alpha in [(5, '110', F(2)), (17, '11110111000', F(7, 4))]:
        need(replay(start, word, 3, -1) == start, 'complete native signed cycle')
        a, e = word.count('1'), word.count('0')
        need(F(a, e) == alpha and 3**a > 1 << len(word), 'zero score expanding lap')
        odds = 0
        for s in range(len(word)):
            score = F(odds) - alpha * (s - odds)
            max_d = score // alpha
            need(max_d >= 0, 'nonnegative phase score')
            need(3**odds >= 1 << (s + max_d), 'every phase pays any allowed saving')
            odds += int(word[s])


def exponent_lift(unit: int, a: int) -> tuple[int, int]:
    """Find and certify the power of two representing a ternary unit."""
    need(unit % 3 != 0 and a > 0, 'unit exponent input')
    exponent = 0 if unit % 3 == 1 else 1
    modulus, order = 3, 2
    for _ in range(2, a + 1):
        modulus *= 3
        choices = [exponent + d * order for d in range(3)]
        choices = [j for j in choices if pow(2, j, modulus) == unit % modulus]
        need(len(choices) == 1, 'unique exponent digit')
        exponent = choices[0]
        order *= 3
    need(pow(2, exponent, 3**a) == unit % (3**a), 'complete terminal ternary unit')
    return exponent, order


def complete_depth(n: int) -> tuple[int, int]:
    """Complete a positive fixture and compute its envelope with the cycle tail."""
    path, seen = [], set()
    while n != 1:
        need(n > 0 and n not in seen and len(path) < 10000, 'complete positive orbit')
        path.append(n)
        seen.add(n)
        n = step(n)
    depth = 3
    for x in reversed(path):
        y, d = x + 1, 0
        while y % 2 == 0:
            y //= 2
            d += 1
        depth = max(3 * d, depth - 2)
    return len(path), depth


def valuation(x: int) -> int:
    """Evaluate a positive integer's exact binary valuation."""
    need(x > 0, 'positive valuation input')
    return (x & -x).bit_length() - 1


def closed_path(n: int) -> list[int]:
    """Exhaust one specified positive orbit through its first repetition."""
    path, seen = [], set()
    while n not in seen:
        need(n > 0 and len(path) < 10000, 'finite positive replay bound')
        path.append(n)
        seen.add(n)
        n = step(n)
    need(n in {1, 2}, 'complete replay closes in the one-two cycle')
    return path


def depth_certificate(x: int, bound: int) -> tuple[bool, int]:
    """Test the full envelope using an exact, certified tail bound."""
    y = x
    for h in range(10000):
        if 3 * valuation(y + 1) - 2 * h > bound:
            return False, h
        if (y + 1) ** 3 <= 1 << (bound + 2 * h):
            return True, h
        y = step(y)
    raise RuntimeError('full-envelope certificate guard exhausted')


def late_words() -> None:
    """Check the fixed residual and the whole positive finite source examples."""
    Z, W0, V0 = '110', '11001101001000', '101010101010'
    need(replay(19, W0) == replay(1, V0) == 1, 'literal base trade')
    need(carry(W0) == 2533 and carry(V0) == 3367, 'base constants')
    need(F(4 * carry(V0, 5) - carry(W0, 5), 5**6) == F(37277, 15625), 'quinary base')
    need(3**60 > 2**95, 'full prefix floor threshold')
    fixtures = {
        27: (24662086720138435164005990395, 424),
        28: (233196954900383509284122525691, 635),
        32: (164160752729555707493823065096187, 532),
        64: (25861659149793124747003452423615585634341704431191822193131515, 1141),
    }
    for r, (expected, clock) in fixtures.items():
        W, V = Z * r + W0, Z * r + V0
        L, a = len(W), W.count('1')
        need(L == 3 * r + 14 and V.count('1') == a == 2 * r + 6, 'family counts')
        need(len(V) == L - 2 and 4 * carry(V) - carry(W) == 15 * 3**a, 'family residual')
        p = F(1)
        for b in W:
            p *= F(3 if b == '1' else 1, 2)
            need(p >= 1, 'every original prefix floor')
        need(max(map(len, W.split('0'))) == 2 and W.endswith('0'), 'depth of full word')
        for sign in (1, -1):
            M, order = exponent_lift(residue(W, 3, sign), a)
            bound = carry(W) + 15 * 3**a
            while L + M <= bound.bit_length():
                M += order
            need(L + M > bound.bit_length(), 'positive ordinary construction and companion')
            need(pow(2, M, 3**a) == residue(W, 3, sign), 'native signed terminal unit')
            need(sign * (4 * carry(V) - carry(W)) == sign * 15 * 3**a, 'native sign residual')
        need((4 * carry(V, 5) - carry(W, 5)) % 5 != 0, 'native quinary guard fails')
        mod = 1 << L
        n = -carry(W) * pow(3**a, -1, mod) % mod
        need(n == expected and n > 15 and (n - 15) % 4 == 0, 'fixed ordinary source')
        m = (n - 15) // 4
        need(replay(n, W) == replay(m, V), 'literal positive delayed trade')
        need(F(3**a, 1 << L) / F(3**a, 1 << len(V)) == F(1, 4), 'complete original price')
        need(complete_depth(n) == (clock, 6), 'complete actual original depth')
        need(valuation(n + 5) == 3 * r + 3, 'exact cycle-prefix valuation')
        m1 = (n - 3) // 4
        need(n - 3 == 4 * m1 and m1 > 0 and m1 % 2 == 0, 'literal quarter companion')
        need(valuation(step(m1) + 1) == 3 * r, 'quarter companion odd-run amplification')
        need(complete_depth(m1)[1] == 9 * r - 2, 'complete amplified companion envelope')
        need(complete_depth(m)[1] == 6, 'complete centered companion envelope')
        need(depth_certificate(n, 6)[0] and depth_certificate(m, 6)[0], 'full tail certificates')
        need(not depth_certificate(m1, 6)[0], 'initial full-depth transfer fails')


def selectors() -> None:
    """Recheck all inherited trade fixtures with full carried residues."""
    data = json.loads((HERE.parents[1] / 'evidence/assets/fixtures.json').read_text())
    need({r['n'] for r in data['signed']} == {2380354495, 15818159871, 14049157759}, 'signed domain')
    for row in data['signed']:
        W, n, endpoint = row['W'], row['n'], row['endpoint']
        a, e = W.count('1'), W.count('0')
        need(replay(n, W) == endpoint, 'inherited actual endpoint')
        chosen = minzeros(residue(W), a, e - 1)
        need(chosen is not None and chosen[0] == 10, 'complete minimum even count')
        V = chosen[1]
        m = inverse(endpoint, V)
        need(m == row['m'] and 4 * carry(V) - carry(W) == 3 * 3**a, 'selected paid quarter trade')
        need(greedy(endpoint, a, e - 1, False) == (None, 'divisible'), 'odd-first selector refuted')
        need(greedy(endpoint, a, e - 1, True) == (None, 'budget'), 'unit-preserving selector refuted')
        need((4 * carry(V, 5) - carry(W, 5)) % (5**a) != 0, 'selected native quinary trade fails')
        need(-4 * carry(V) + carry(W) == -3 * 3**a, 'selected native sign guard')
    row = data['multiple_gap']
    W, V = row['W'], row['V']
    a = W.count('1')
    need(minzeros(residue(W), a, W.count('0') - 1) == (2, V), 'multiple-gap complete choice')
    for protect in (False, True):
        need(greedy(row['endpoint'], a, W.count('0') - 1, protect) == (V, 'ok'), 'multiple-gap greedy control')
    need(inverse(row['endpoint'], V) == 123, 'multiple-gap positive source')
    need(F(row['price']) / 2**7 < 1, 'multiple-gap full original price')


def ancestor_exclusions() -> None:
    """Use the full K bound to exhaust every possible competing source."""
    cases = [
        (27, 58, 9, 3, 29, F(13546827679130451968, 450283905890997363), 71),
        (703, 80, 18, 9, 704, F(506539918418529624201887744, 717897987691852588770249), 109),
    ]
    for n, horizon, depth, h, expected_top, expected_k, expected_max in cases:
        need(depth_certificate(n, depth) == (True, h), 'complete envelope certificate')
        need(not depth_certificate(n, depth - 1)[0], 'full depth value attained')
        x, p = n, F(1)
        targets = {}
        for t in range(horizon + 1):
            need(x not in targets and x not in {1, 2}, 'distinct targets outside final cycle')
            need(p >= 1, 'every target prefix multiplier floor')
            targets[x] = p
            if t < horizon:
                p *= F(3 if x & 1 else 1, 2)
                x = step(x)
        K = F(x + 1) / p
        need(K == expected_k, 'exact final truncated completion')
        top = (K.numerator + K.denominator - 1) // K.denominator - 2
        need(top == expected_top, 'complete strict competing-source bound')
        longest = 0
        for m in range(1, top + 1):
            path = closed_path(m)
            longest = max(longest, len(path))
            gain = F(1)
            for y in path:
                if y in targets:
                    need(gain <= targets[y], 'every possible complete history is nonprofitable')
                gain *= F(3 if y & 1 else 1, 2)
        need(longest == expected_max, 'all ordinary competitors replayed to the disjoint cycle')
    need(replay(27, '110') == 31, 'unequal-count positive control')
    need(F(8, 9) < 1, 'unequal-count control pays full original price')


def first_merge_price(n: int, m: int, horizon: int) -> tuple[int, F] | None:
    """Test all future companion visits to a fixed finite original window."""
    path = closed_path(m)
    gains = {}
    p = F(1)
    for x in path:
        gains[x] = p
        p *= F(3 if x & 1 else 1, 2)
    x, p = n, F(1)
    for t in range(horizon + 1):
        if x in gains:
            return t, p / gains[x]
        p *= F(3 if x & 1 else 1, 2)
        x = step(x)
    return None


def rounded_centers() -> None:
    """Test actual-prefix centers and their richer count repair on fixed sources."""
    gains = [F(3, 2), F(9, 8), F(27, 16), F(81, 64), F(243, 128), F(729, 512)]
    expected = {
        2380354495: (35, 5, 1),
        15818159871: (35, 4, 1),
        14049157759: (35, 7, 1),
        27: (59, 5, 0),
        31: (56, 4, 0),
        703: (81, 3, 0),
        24662086720138435164005990395: (97, 8, 1),
        25861659149793124747003452423615585634341704431191822193131515: (235, 7, 1),
    }
    for n, (floor, count, successes) in expected.items():
        x, a, C = n, 0, 0
        candidates: set[int] = set()
        richer: set[int] = set()
        for t in range(1, floor + 1):
            if x & 1:
                C = 3 * C + (1 << (t - 1))
                a += 1
            x = step(x)
            den = 3**a - (1 << t)
            if t == floor:
                need(den < 0, 'stated first floor loss')
                break
            need(den > 0, 'every preceding expanding prefix')
            c = F(C, den)
            A, B = c.numerator, c.denominator
            need((n * B + A) % (1 << t) == 0, 'center retains the original binary prefix')
            need(n * B + A >= 1 << t, 'positive-source adaptive center height')
            need(B == den // gcd(x - n, den), 'exact reduced prefix-center denominator')
            for gain in [F(4), *gains] if n in {27, 31, 703, 15818159871} else [F(4)]:
                ideal = (n + c) / gain - c
                lower = ideal.numerator // ideal.denominator
                m = lower if ideal - lower <= F(1, 2) else lower + 1
                if 0 < m < n:
                    (candidates if gain == 4 else richer).add(m)
        need(len(candidates) == count, 'declared rounded-quarter candidate count')
        hits = [first_merge_price(n, m, floor - 1) for m in candidates]
        need(sum(hit is not None and hit[1] < 1 for hit in hits) == successes, 'complete quarter-selector first test')
        if n in {27, 31, 703, 15818159871}:
            richer_hits = {m: first_merge_price(n, m, floor - 1) for m in richer}
            profitable = {m: hit for m, hit in richer_hits.items() if hit is not None and hit[1] < 1}
            if n in {27, 703}:
                need(not profitable, 'richer centers still need acquisition')
            elif n == 31:
                need(profitable == {27: (0, F(8, 9))}, 'richer centers recover the missing count offset')
            else:
                need(profitable == {
                    9373724367: (34, F(16, 27)), 10545439913: (34, F(2, 3)),
                    9373724366: (34, F(16, 27)), 14060586551: (34, F(8, 9)),
                    12498299155: (34, F(64, 81)),
                }, 'richer hard-fixture histories pay their exact full prices')
                target = n
                for _ in range(34):
                    target = step(target)
                histories = []
                for m in [*profitable, (n - 3) // 4]:
                    y, word = m, ''
                    while y != target:
                        need(len(word) < 10000, 'selected history reaches the actual target')
                        word += str(y & 1)
                        y = step(y)
                    histories.append(word)
                path = closed_path(n)
                x, future = n, ''
                for _ in range(len(path) + 2 * max(map(len, histories))):
                    future += str(x & 1)
                    x = step(x)
                for word in histories:
                    need(all(future[j:j + len(word)] != word for j in range(35, len(path) + 2)),
                         'selected inverse word is absent from the entire actual future')


def cap_exits_and_controls() -> None:
    """Discharge finite tests for the cap replacement and both native maps."""
    for n, expected in [(27, 12), (703, 58), (15818159871, 220),
                        (24662086720138435164005990395, 696)]:
        x, a = (n - 3) // 4, 0
        for t in range(expected + 1):
            K = F((x + 1) * (1 << t), 3**a)
            need((K > n + 1) == (t == expected), 'exact first finite completion-cap exit')
            a += x & 1
            x = step(x)
    x, p = 5, F(1)
    phases = []
    for _ in range(3):
        phases.append(F(x + 1) / p)
        p *= F(3 if x & 1 else 1, 2)
        x = step(x, 3, -1)
    need(x == 5 and p == F(9, 8), 'native signed periodic cap counterexample')
    need(phases == [F(6), F(16, 3), F(44, 9)], 'all native signed cap phases')
    need(max(phases) <= 6 and p > 1, 'signed all-time literal cap despite repetition')
    for q, c in [(3, -1), (5, 1)]:
        alpha = F(c, q - 2)
        for x in range(1, 40):
            actual = step(x, q, c) + alpha
            predicted = F(q, 2) * (x + alpha) if x & 1 else F(x + alpha, 2) + alpha / 2
            need(actual == predicted, 'native shifted-coordinate identity')
    need(27 < 32 < 125, 'ternary tail decay and failed quinary substitution')
    need((3 * step(1, 5) + 1) ** 3 > 4 * (3 * 1 + 1) ** 3, 'explicit failed quinary cube decrease')
    for q in (3, 5):
        for n in (27, 31):
            covered = set()
            for b in range(1, 33):
                A = q**b
                for l in range(b, A.bit_length()):
                    ideal = F((n + 1) * (1 << l), A) - 1
                    lower = ideal.numerator // ideal.denominator
                    m = lower if ideal - lower <= F(1, 2) else lower + 1
                    if 1 <= m < n:
                        covered.add(m)
            need(covered == set(range(1, n)), 'expanded gain counts cover candidates in both maps, without paying histories')


def main() -> int:
    """Run every declared finite obligation without output artifacts."""
    evidence_parser(__doc__).parse_args()
    signed_entries()
    late_words()
    selectors()
    ancestor_exclusions()
    rounded_centers()
    cap_exits_and_controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
