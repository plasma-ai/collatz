"""Exact finite controls for ordered prefix repair and its scoped failures.

Full and quick modes have the same deterministic domain, use stdlib and
tools, and write no files. These are finite positive controls, not
divergent witnesses or a proof that a repair is forced.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from fractions import Fraction
from functools import lru_cache
from itertools import combinations

from tools import Checker, evidence_parser


def step(n: int) -> int:
    """Execute the actual shortcut map."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


def orbit(n: int, length: int) -> list[int]:
    """Include both endpoints in a literal finite orbit."""
    values = [n]
    for _ in range(length):
        values.append(step(values[-1]))
    return values


def positions(values: list[int]) -> tuple[int, ...]:
    """Return odd positions before each step."""
    return tuple(i for i, x in enumerate(values[:-1]) if x % 2)


def carry(pos: tuple[int, ...]) -> int:
    """Evaluate the word carry without iterating an origin."""
    result = 0
    for a in pos:
        result = 3 * result + 2**a
    return result


@dataclass
class Repair:
    """Complete signed-carry search with only justified interval pruning."""

    n: int
    a: tuple[int, ...]
    horizon: int
    stats: Counter[str] = field(default_factory=Counter)

    def solve(self, *, i: int | None = None, bound: int | None = None,
              debt: int = 0, suffix: tuple[int, ...] = ()) -> dict[int, tuple[int, ...]]:
        """Enumerate accepted origins and their full replacement positions."""
        if i is None:
            i = len(self.a)
        if bound is None:
            bound = self.horizon
        p3 = [3**j for j in range(len(self.a) + 1)]
        prefix = [0]
        for pos in self.a:
            prefix.append(3 * prefix[-1] + 2**pos)

        @lru_cache(maxsize=None)
        def visit(j: int, upper: int, c: int) -> tuple[tuple[int, tuple[int, ...]], ...]:
            self.stats['states'] += 1
            if j == 0:
                if 1 <= c < self.n:
                    self.stats['accept'] += 1
                    return ((self.n - c, ()),)
                self.stats['terminal_interval'] += 1
                return ()
            if upper < j:
                self.stats['position'] += 1
                return ()
            vmin = p3[j] - 2**j
            vmax = vmin * 2 ** (upper - j)
            low = -(-(c + vmin - prefix[j]) // p3[j])
            high = (c + vmax - prefix[j]) // p3[j]
            if high < 1 or low > self.n - 1:
                self.stats['interval'] += 1
                return ()
            residue = (2 ** self.a[j - 1] - c) % 3
            if residue == 0:
                self.stats['zero_residue'] += 1
                return ()
            parity = 0 if residue == 1 else 1
            first = j - 1 + ((parity - (j - 1)) % 2)
            found = {}
            for b in range(first, upper, 2):
                next_c = (c + 2**b - 2 ** self.a[j - 1]) // 3
                for m, remaining in visit(j - 1, b, next_c):
                    found[m] = remaining + (b,)
            return tuple(sorted(found.items()))

        result = {m: p + suffix for m, p in visit(i, bound, debt)}
        self.stats['cache_hits'] += visit.cache_info().hits
        return result


def literal_competitors(n: int, t: int) -> dict[int, tuple[int, ...]]:
    """Exhaust all smaller positive starts without any carry-tree logic."""
    original = orbit(n, t)
    count = len(positions(original))
    result = {}
    for m in range(1, n):
        values = orbit(m, t)
        pos = positions(values)
        if values[-1] == original[-1] and len(pos) == count:
            result[m] = pos
    return result


def seeded(n: int, cut: int, depth: int, strict: bool) -> dict[int, tuple[int, ...]]:
    """Fix the local unit-neighbor suffix and repair all earlier odd positions."""
    horizon = cut + depth + 2
    original = orbit(n, horizon)
    local = tuple(x % 2 for x in original[cut:-1])
    if local != (1,) * depth + (0, 0):
        raise ValueError('seed is not an actual odd run followed by two zeros')
    rewritten = (0,) + (1,) * (depth - 1) + (0, 1)
    suffix = tuple(cut + j for j, bit in enumerate(rewritten) if bit)
    a = positions(original)
    earlier = sum(pos < cut for pos in a)
    bound = cut if strict else suffix[0]
    return Repair(n, a, horizon).solve(
        i=earlier, bound=bound, debt=2**cut, suffix=suffix)


def check_complete_trees(checks: Checker) -> None:
    """Check complete outputs, not just selected accepting leaves."""
    outputs = identities = early = True
    controls = 0
    for n in range(2, 65):
        for t in range(1, 19):
            a = positions(orbit(n, t))
            found = Repair(n, a, t).solve()
            outputs &= found == literal_competitors(n, t)
            controls += 1
            for m, b in found.items():
                identities &= carry(b) - carry(a) == (n - m) * 3 ** len(a)
                first = min(set(a).symmetric_difference(b))
                early &= 2**first < n
    checks.check('all outputs agree with literal exhaustive smaller starts', outputs)
    checks.check('1134 complete control trees, with no imposed search cutoff', controls == 1134)
    checks.check('accepted carry identities and mandatory early edits', identities and early)

    a, b = (0, 2, 8), (4, 5, 6)
    c, trace = 0, [0]
    for ai, bi in zip(reversed(a), reversed(b), strict=True):
        c = Fraction(c + 2**bi - 2**ai, 3)
        trace.append(c)
    found = Repair(369, a, 9).solve()
    checks.check('signed intermediate carries are necessary for 369 to 368',
                 positions(orbit(369, 9)) == a and positions(orbit(368, 9)) == b
                 and orbit(369, 9)[-1] == orbit(368, 9)[-1] == 20
                 and carry(a) == 277 and carry(b) == 304
                 and trace == [0, -64, -12, 1] and found.get(368) == b)


def check_local_words(checks: Checker) -> None:
    """Enumerate every one-zero and two-zero word at each stated depth."""
    single = double = formula = True
    for d in range(1, 33):
        original = tuple(range(d))
        base = carry(original)
        accepted = []
        for p in range(d + 1):
            word = tuple(i for i in range(d + 1) if i != p)
            if (carry(word) - base) % 3**d == 0:
                accepted.append(word)
        single &= accepted == [original]
        accepted = []
        for p, r in combinations(range(d + 2), 2):
            word = tuple(i for i in range(d + 2) if i not in (p, r))
            difference = carry(word) - base
            formula &= difference == (
                2**p * 3 ** (d - p) + 2**r * 3 ** (d + 1 - r) - 3 * 2**d)
            if difference % 3**d == 0:
                accepted.append(word)
        rewritten = tuple(range(1, d)) + (d + 1,)
        double &= set(accepted) == {original, rewritten}
        double &= carry(rewritten) - base == 3**d
    checks.check('single-zero and unique two-zero balanced rewrites, d=1..32', single and double)
    checks.check('exact two-zero carry formula for every enumerated word', formula)


def check_seeded_trees(checks: Checker) -> None:
    """Keep the strict cut and the enlarged position bound separate."""
    enlarged = strict = True
    b = positions(orbit(62, 8))
    for cut in range(6):
        enlarged &= seeded(63, cut, 6 - cut, False) == {62: b}
        expected = {62: b} if cut == 0 else {}
        strict &= seeded(63, cut, 6 - cut, True) == expected
    checks.check('six suffix seeds can all produce the same enlarged repair', enlarged)
    checks.check('strict cut succeeds only at zero in the 63 control', strict)
    checks.check('enlarged cut changes the physical input at time one',
                 orbit(63, 1)[-1] == 95 and orbit(62, 1)[-1] == 31)

    rejected = True
    for offset in range(6):
        for strict_cut in (False, True):
            rejected &= not seeded(27, 33 + offset, 6 - offset, strict_cut)
    checks.check('all twelve strict/enlarged depth-six seeds on 27 exhaust', rejected)

    terminal = True
    tested = 0
    for n in range(1, 128):
        xs = orbit(n, 80)
        last_odd = None
        for a in range(80):
            if xs[a] % 2:
                if a and xs[a - 1] % 2 == 0 and last_odd is not None:
                    e = a - last_odd - 1
                    residue = (2**last_odd - 2**a) % 3
                    terminal &= (residue == 0) == (e % 2 == 1)
                    terminal &= ((xs[a] - 1) % 3 == 0) == bool(e % 2)
                    tested += 1
                last_odd = a
    checks.check('actual preceding-separator parity and terminal residue', terminal and tested > 0)


def check_disjoint_rewrites(checks: Checker) -> None:
    """Compare simultaneous whole-word carries with the exact latest debt."""
    identity = denominator = True
    signs = set()
    collections = 0
    for n in range(1, 128):
        xs = orbit(n, 48)
        word = tuple(x % 2 for x in xs[:-1])
        events = []
        a = 0
        while a < len(word):
            for d in range(1, 7):
                original = (1,) * d + (0, 0)
                neighbor = (0,) + (1,) * (d - 1) + (0, 1)
                block = word[a:a + d + 2]
                if block in (original, neighbor):
                    sign = 1 if block == original else -1
                    events.append((a, d, sign))
                    a += d + 2
                    break
            else:
                a += 1
        if not events:
            continue
        selections = [events] + [[event] for event in events]
        selections += [events[i:i + 2] for i in range(len(events) - 1)]
        for selected in selections:
            rewritten = list(word)
            predicted = Fraction(0)
            counts = []
            for a, d, sign in selected:
                j = sum(word[:a])
                counts.append(j)
                signs.add(sign)
                predicted += Fraction(sign * 2**a, 3**j)
                new = ((0,) + (1,) * (d - 1) + (0, 1) if sign == 1
                       else (1,) * d + (0, 0))
                rewritten[a:a + d + 2] = new
            b = tuple(i for i, bit in enumerate(rewritten) if bit)
            actual = Fraction(carry(b) - carry(positions(xs)), 3**sum(word))
            identity &= actual == predicted and sum(rewritten) == sum(word)
            denominator &= actual.denominator == 3**counts[-1]
            denominator &= all(x < y for x, y in zip(counts, counts[1:]))
            collections += 1
    checks.check('disjoint whole-word unit rewrites retain the latest denominator',
                 identity and denominator)
    checks.check('disjoint controls include both orientations and nonempty collections',
                 signs == {-1, 1} and collections > 0)


def first_hit(n: int) -> tuple[int, int]:
    """Literal first visit to 1; exhaustion is a failure, not convergence."""
    t = k = 0
    while n != 1:
        if t >= 10000:
            raise RuntimeError('convergent control did not reach 1')
        k += n % 2
        n = step(n)
        t += 1
    return t, k


def check_clock_obstruction(checks: Checker) -> None:
    """Verify the finite inputs to the all-time lambda argument."""
    stopping = {n: first_hit(n) for n in range(1, 28)}
    phases = {n: 2 * k - t for n, (t, k) in stopping.items()}
    checks.check('27 has first-hit time 70, odd count 41 and lambda 12',
                 stopping[27] == (70, 41) and phases[27] == 12)
    checks.check('all smaller positive controls have lambda in [-4,0]',
                 min(phases[n] for n in range(1, 27)) == -4
                 and max(phases[n] for n in range(1, 27)) == 0)
    common = max(t for t, _ in stopping.values()) + 4
    data = {}
    for n in stopping:
        xs = orbit(n, common)
        data[n] = (xs[-1], len(positions(xs)))
    checks.check('lambda equivalence agrees with common-time literal tails',
                 all((phases[n] == phases[m]) == (data[n] == data[m])
                     for n in stopping for m in stopping))


def check_inverse_retiming(checks: Checker) -> None:
    """Enumerate legal exponent choices 1..5 through up to four odd steps."""
    recurrence = bound = True
    unchanged = changed = 0
    for s in range(1, 5):
        for remaining in (2, 3):
            for u in (1, 3, 5):
                x0 = 2 ** (s + remaining) * u - 1
                xs = orbit(x0, s)
                states = [((xs[-1] - 1) // 2, Fraction(1, 2), Fraction(-1), ())]
                for i in range(s, 0, -1):
                    next_states = []
                    for y, a, e, exponents in states:
                        for exponent in range(1, 6):
                            numerator = 2**exponent * y - 1
                            z, rem = divmod(numerator, 3)
                            if rem or z <= 0 or z % 2 == 0:
                                continue
                            na = 2 ** (exponent - 1) * a
                            ne = (2**exponent * e - 1) / 3
                            recurrence &= z == na * (xs[i - 1] + 1) + ne
                            bound &= na >= Fraction(1, 2) and -ne / na <= 2
                            next_states.append((z, na, ne, exponents + (exponent,)))
                    states = next_states
                for y, _, _, exponents in states:
                    if all(exponent == 1 for exponent in exponents):
                        unchanged += 1
                        bound &= y == (x0 - 1) // 2
                    else:
                        changed += 1
                        bound &= y >= 2 * (x0 - 1) > x0
    checks.check('inverse retiming coefficient recurrence and height bound', recurrence and bound)
    checks.check('retiming controls include unchanged and nontrivial legal paths',
                 unchanged > 0 and changed > 0)


def main() -> int:
    """Run the finite controls with explicit failure propagation."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    check_complete_trees(checks)
    check_local_words(checks)
    check_seeded_trees(checks)
    check_disjoint_rewrites(checks)
    check_clock_obstruction(checks)
    check_inverse_retiming(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
