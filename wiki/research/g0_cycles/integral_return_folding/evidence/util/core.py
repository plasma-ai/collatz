"""Exact finite affine-state pools and literal target decoding."""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product

U = (1, 2, 1, 2, 2)
V = (1, 2, 1, 2, 1, 2, 2)
DEFECT_I = (2, 1, 1, 2, 2, 1, 2, 1, 2, 2)
J = (1, 1, 2, 2, 2, 1, 2, 1, 2, 2)
Z = (1, 2, 1, 2, 2, 2, 1, 1, 2, 2)
DEFECTS = (DEFECT_I, J, Z)
Word = tuple[int, ...]
State = tuple[F, F, int]
Relation = dict[int, dict[int, int]]


def numerator(word: Word) -> int:
    """Compose positive unit-forcing branches in chronological order."""
    value, power = 0, 1
    for exponent in word:
        value, power = 3 * value + power, power << exponent
    return value


def exits(word: Word) -> int:
    """Count complete physical exits, without a binary-word assumption."""
    return sum(a > 1 for a in word)


@cache
def targets(k: int, a: int) -> dict[int, Word]:
    """Enumerate every positive composition, rejecting any numeral alias."""
    answer = {}
    for cuts in combinations(range(1, a), k - 1):
        boundaries = (0, *cuts, a)
        word = tuple(boundaries[i + 1] - boundaries[i] for i in range(k))
        value = numerator(word)
        if value in answer:
            raise RuntimeError('duplicate numeral in a fixed length-total cell')
        answer[value] = word
    return answer


def decode(value: int, k: int, a: int) -> Word | None:
    """Decode a prescribed numeral exactly; no search cutoff is used."""
    if k == a == 0:
        return () if value == 0 else None
    if k < 1 or a < k or value <= 0:
        return None
    conductor = 2**a - 3**k
    start, word, total = value, [], 0
    for j in range(k):
        value = 3 * value + conductor
        if value <= 0:
            return None
        exponent = (value & -value).bit_length() - 1
        total += exponent
        if exponent < 1 or total + k - j - 1 > a:
            return None
        value >>= exponent
        word.append(exponent)
    return tuple(word) if value == start and total == a else None


def split(slope: F) -> tuple[F, int, int]:
    """Separate powers of two and three from a positive rational slope."""
    n, d = slope.numerator, slope.denominator
    if n <= 0:
        raise ValueError('positive slope required')
    powers = []
    for p in (2, 3):
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        while d % p == 0:
            d //= p
            exponent -= 1
        powers.append(exponent)
    return F(n, d), *powers


def pool(
    second: Word, cap: int = 0
) -> tuple[list[State], list[int], set[tuple[F, F]], int]:
    """Build the whole U/second pool and its cumulative I,J,Z filters."""
    n1, n2 = numerator(U), numerator(second)
    d1, d2 = 2 ** sum(U) - 3 ** len(U), 2 ** sum(second) - 3 ** len(second)
    determinant = n1 * d2 - n2 * d1
    one, two = targets(len(U), sum(U)), targets(len(second), sum(second))
    extra = targets(10, 16)
    data = [(numerator(w), 2 ** sum(w) - 3 ** len(w)) for w in DEFECTS]
    states, counts, survivors = [], [0, 0, 0], set()
    total_exits = exits(U) + exits(second)
    for c1, t1 in one.items():
        if cap and exits(t1) > cap:
            continue
        for c2, t2 in two.items():
            if cap and exits(t2) > cap:
                continue
            aa, bb = c1 * d2 - c2 * d1, n1 * c2 - n2 * c1
            u, v = F(aa, determinant), F(bb, determinant)
            if u <= 0:
                raise RuntimeError('nonpositive slope in the specified complete pool')
            states.append((u, v, total_exits - exits(t1) - exits(t2)))
            for j, (n, d) in enumerate(data):
                raw = aa * n + bb * d
                if raw % determinant or raw // determinant not in extra:
                    break
                counts[j] += 1
            else:
                survivors.add((u, v))
    return states, counts, survivors, determinant


def compose(left: Relation, right: Relation) -> Relation:
    """Compose finite weighted relations using maximum total saving."""
    answer = {}
    for start, middle in left.items():
        outgoing = {}
        for state, weight in middle.items():
            for end, following in right.get(state, {}).items():
                value = weight + following
                if end not in outgoing or value > outgoing[end]:
                    outgoing[end] = value
        if outgoing:
            answer[start] = outgoing
    return answer


def best_closed(relations: list[Relation], word: Word) -> int | None:
    """Return None precisely when the finite relation has no closed walk."""
    relation = relations[word[0]]
    for letter in word[1:]:
        relation = compose(relation, relations[letter])
    return max((row[i] for i, row in relation.items() if i in row), default=None)


def bridges(
    states: list[State],
    check_fixed_loops: bool = False,
) -> tuple[list[Relation], tuple[int, int], list[int], list[int], list[int]]:
    """All phase-changing edges between every compatible pair of states."""
    classes, parts = defaultdict(list), []
    for i, (u, _, _) in enumerate(states):
        label, two, three = split(u)
        classes[label].append(i)
        parts.append((two, three))
    pair_count = sum(len(group) ** 2 for group in classes.values())
    print(f'Phase classes: {len(classes)}; ordered pairs: {pair_count}.', flush=True)
    relations, counts, nonloops, fixed = [], [], [], []
    for source in DEFECTS:
        n, k, a = numerator(source), len(source), sum(source)
        relation, count, changed, unchanged_phase = defaultdict(dict), 0, 0, 0
        for group in classes.values():
            for i, j in product(group, repeat=2):
                kt = k + parts[j][1] - parts[i][1]
                at = a + parts[i][0] - parts[j][0]
                if kt < 0 or at < kt:
                    continue
                us, vs, saving = states[i]
                _, vt, _ = states[j]
                nt = 2**at * vt + F(3) ** (kt - k) * us * n - 3**kt * vs
                if nt.denominator != 1:
                    continue
                target = decode(nt.numerator, kt, at)
                if target is None:
                    continue
                relation[i][j] = exits(source) - exits(target) + saving
                count += 1
                changed += i != j
                if (kt, at) == (k, a):
                    if check_fixed_loops and i != j:
                        raise RuntimeError(
                            'unexpected distinct-state fixed-phase bridge'
                        )
                    unchanged_phase += 1
        relations.append(dict(relation))
        counts.append(count)
        nonloops.append(changed)
        fixed.append(unchanged_phase)
        print(f'Edges for {source}: {count}, changing state: {changed}.', flush=True)
    return relations, (len(classes), pair_count), counts, nonloops, fixed


def prefixes(word: Word) -> list[tuple[F, F]]:
    """Every prefix affine map, including the source and final boundary."""
    c, d, result = F(1), F(0), [(F(1), F(0))]
    for exponent in word:
        c, d = 3 * c / 2**exponent, (3 * d + 1) / 2**exponent
        result.append((c, d))
    return result


def residue_kernel(
    q: int, scale: int, minimum: int = 65537
) -> tuple[int, list[int], int, int]:
    """The exact universal-label viability test in the specified finite box."""
    aa, bound = q - 1, scale * q
    bs = tuple(b for b in range(-bound, bound + 1) if b % 2)
    node, edges, counts = set(bs), {b: [] for b in bs}, []
    for source in (U, V, *DEFECTS):
        n, k, a = numerator(source), len(source), sum(source)
        ps = prefixes(source)
        pc, pd = max(ps)
        if any(pc * minimum + pd < c * minimum + d for c, d in ps):
            raise RuntimeError('source maximum is not uniform on the whole interval')
        ts, limits = targets(k, a), {}
        for nt, target in ts.items():
            upper = None
            for c, d in prefixes(target):
                if c * aa / q > pc:
                    upper = None
                    break
                value = q * (pc * minimum + pd - d) / c - aa * minimum
                upper = value if upper is None else min(upper, value)
            limits[nt] = upper
        count = 0
        for b in bs:
            r = -pow(aa, -1, q) * b % q
            rp = (3**k * r + n) * pow(2**a, -1, q) % q
            residue = -aa * rp % q
            outgoing = []
            for bp in bs:
                if bp % q != residue:
                    continue
                raw = aa * n + 2**a * bp - 3**k * b
                if raw % q:
                    raise RuntimeError('residue transport failed')
                nt = raw // q
                if nt in limits and limits[nt] is not None and b < limits[nt]:
                    outgoing.append(bp)
            edges[b].append(set(outgoing))
            count += len(outgoing)
        counts.append(count)
    rounds = 0
    while True:
        removed = {b for b in node if any(not node & out for out in edges[b])}
        if not removed:
            break
        node -= removed
        rounds += 1
    return len(bs), counts, len(node), rounds
