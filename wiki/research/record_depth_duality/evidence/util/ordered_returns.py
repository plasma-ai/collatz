"""Exact small structural tests of the induced native return maps.

Finite graph sources lie in 3..1536; explicit valuation and zero-error
families have larger prescribed sources. No asymptotic inference is made.
"""

from __future__ import annotations

from collections import Counter, deque
from collections.abc import Iterator
from fractions import Fraction
from functools import cache
from itertools import combinations

from .induced_returns import pair
from .native import require


def commutators() -> dict:
    """Enumerate the complete common-domain commutator modulo 243."""
    counts = Counter()
    examples = []
    for z in range(243):
        u, v = pair(z, 1), pair(z, 2)
        uv = pair(u, 2) if u is not None else None
        vu = pair(v, 1) if v is not None else None
        if uv is not None and vu is not None:
            counts[uv - vu] += 1
            if uv != vu:
                examples.append([z, uv, vu])
    return {
        'test': 'common_domain_commutator',
        'counts': dict(counts),
        'nonzero': examples,
    }


def components(adj: dict) -> list:
    """Compute strongly connected components of a labelled finite graph."""
    visited, order = set(), []
    for root in adj:
        if root in visited:
            continue
        visited.add(root)
        stack = [(root, iter(adj[root]))]
        while stack:
            vertex, edges = stack[-1]
            try:
                target, _ = next(edges)
            except StopIteration:
                order.append(vertex)
                stack.pop()
                continue
            if target not in visited:
                visited.add(target)
                stack.append((target, iter(adj[target])))
    reverse = {v: [] for v in adj}
    for v, edges in adj.items():
        for w, _ in edges:
            reverse[w].append(v)
    visited.clear()
    out = []
    for root in reversed(order):
        if root in visited:
            continue
        visited.add(root)
        stack, comp = [root], []
        while stack:
            v = stack.pop()
            comp.append(v)
            for w in reverse[v]:
                if w not in visited:
                    visited.add(w)
                    stack.append(w)
        out.append(sorted(comp))
    return out


def graph_test(M: int) -> dict:
    """Describe cyclic native components within the declared box."""
    adj = {
        z: [(y, k) for k in (1, 2) if (y := pair(z, k)) is not None and 3 <= y <= M]
        for z in range(3, M + 1)
    }
    rows = []
    for comp in components(adj):
        if len(comp) == 1:
            continue
        members = set(comp)
        root = comp[0]
        pot, q = {root: (0, 0)}, deque([root])
        while q:
            v = q.popleft()
            for w, k in adj[v]:
                if w not in members or w in pot:
                    continue
                a, b = pot[v]
                pot[w] = (a + (k == 1), b + (k == 2))
                q.append(w)
        cycles = set()
        for v in comp:
            for w, k in adj[v]:
                if w in members:
                    cycles.add(
                        (
                            pot[v][0] + (k == 1) - pot[w][0],
                            pot[v][1] + (k == 2) - pot[w][1],
                        )
                    )
        cycles.discard((0, 0))
        rank = 1 if cycles else 0
        if cycles:
            a, b = next(iter(cycles))
            if any(a * d != b * c for c, d in cycles):
                rank = 2
        rows.append(
            {
                'min': comp[0],
                'max': comp[-1],
                'size': len(comp),
                'rank': rank,
                'cycle_generators': sorted(cycles),
                'states': comp if len(comp) <= 30 else None,
            }
        )
    return {'test': 'off_core_scc', 'M': M, 'components': rows}


def phase_words(n: int) -> dict:
    """Construct every length-n phase factor with its rational cylinder."""
    arena = [(Fraction(1), Fraction(4, 3), Fraction(1), ())]
    for _ in range(n):
        nxt = []
        for lo, hi, mult, word in arena:
            cut = Fraction(9, 8) / mult
            for a, b, kind, ratio in (
                (lo, min(hi, cut), 2, Fraction(32, 27)),
                (max(lo, cut), hi, 1, Fraction(8, 9)),
            ):
                if a < b:
                    nxt.append((a, b, mult * ratio, (*word, kind)))
        arena = nxt
    require(len(arena) == n + 1, 'ordered_returns.py: len(arena) == n + 1')
    return {word: (lo, hi) for lo, hi, _, word in arena}


def grammar_graph(M: int, k: int) -> dict:
    """Compute cyclic components retaining genuine phase-word contexts."""
    factors = phase_words(k + 1)
    contexts = sorted({w[:-1] for w in factors} | {w[1:] for w in factors})
    adj = {(z, w): [] for z in range(3, M + 1) for w in contexts}
    for z, w in adj:
        for kind in (1, 2):
            if (*w, kind) not in factors:
                continue
            y = pair(z, kind)
            if y is not None and 3 <= y <= M:
                adj[z, w].append(((y, ((*w, kind))[1:]), kind))
    cyclic = []
    for comp in components(adj):
        if len(comp) <= 1:
            continue
        members = set(comp)
        root = comp[0]
        pot, q = {root: (0, 0)}, deque([root])
        while q:
            v = q.popleft()
            for w, kind in adj[v]:
                if w not in members or w in pot:
                    continue
                a, b = pot[v]
                pot[w] = (a + (kind == 1), b + (kind == 2))
                q.append(w)
        cycles = {
            (pot[v][0] + (kind == 1) - pot[w][0], pot[v][1] + (kind == 2) - pot[w][1])
            for v in comp
            for w, kind in adj[v]
            if w in members
        }
        cycles.discard((0, 0))
        a, b = next(iter(cycles))
        rank = 2 if any(a * d != b * c for c, d in cycles) else 1
        cyclic.append(
            {
                'min': min(z for z, _ in comp),
                'max': max(z for z, _ in comp),
                'size': len(comp),
                'rank': rank,
                'cycle_generators': sorted(cycles),
            }
        )
    return {
        'test': 'phase_grammar_scc',
        'M': M,
        'k': k,
        'factor_count': len(factors),
        'components': cyclic,
    }


def word_cell(word: tuple[int, ...]) -> tuple[Fraction, Fraction]:
    """Return the exact nonempty phase cylinder or raise ValueError."""
    lo, hi, mult = Fraction(1), Fraction(4, 3), Fraction(1)
    for kind in word:
        cut = Fraction(9, 8) / mult
        if kind == 1:
            lo = max(lo, cut)
            mult *= Fraction(8, 9)
        else:
            hi = min(hi, cut)
            mult *= Fraction(32, 27)
        require(lo < hi, 'ordered_returns.py: lo < hi')
    return lo, hi


def first_returns(word: tuple[int, ...], maxlen: int = 10000) -> list[tuple[int, ...]]:
    """Exact first return of a phase cylinder, with no sampled orbit."""
    left, right = word_cell(word)
    arena = [(left, right, Fraction(1), ())]
    found = {}
    for _ in range(maxlen):
        nxt = []
        for lo, hi, mult, prefix in arena:
            cut = Fraction(9, 8) / mult
            for a, b, kind, ratio in (
                (lo, min(hi, cut), 2, Fraction(32, 27)),
                (max(lo, cut), hi, 1, Fraction(8, 9)),
            ):
                if a >= b:
                    continue
                scale, newword = mult * ratio, (*prefix, kind)
                c, d = max(a, left / scale), min(b, right / scale)
                if c < d:
                    found.setdefault(newword, []).append((c, d))
                    if a < c:
                        nxt.append((a, c, scale, newword))
                    if d < b:
                        nxt.append((d, b, scale, newword))
                else:
                    nxt.append((a, b, scale, newword))
        arena = nxt
        if not arena:
            require(len(found) == 2, 'ordered_returns.py: len(found) == 2')
            require(
                sum((b - a for cells in found.values() for a, b in cells), Fraction(0))
                == right - left,
                'ordered_returns.py: sum((b - a for cells in found.values() for a, b in cells),                        Fraction(0)) == ri',
            )
            for r in found:
                require(
                    (r + word)[: len(word)] == word,
                    'ordered_returns.py: (r + word)[:len(word)] == word',
                )
                word_cell(r + word)
            return sorted(found)
    raise RuntimeError('first-return partition did not finish within the cap')


def free_basis_check(
    words: list[tuple[int, ...]] | tuple[tuple[int, ...], ...],
) -> bool:
    """Stallings folding, retaining inverse edges and the pointed vertex."""
    parent = [0]
    edges = []

    def vertex() -> int:
        """Operate on the current finite state."""
        out = len(parent)
        parent.append(out)
        return out

    def root(x: int) -> int:
        """Operate on the current finite state."""
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for word in words:
        current = 0
        for i, letter in enumerate(word):
            nxt = 0 if i == len(word) - 1 else vertex()
            edges.extend(((current, letter, nxt), (nxt, -letter, current)))
            current = nxt
    while True:
        seen, changed = {}, False
        for a, letter, b in edges:
            a, b = root(a), root(b)
            old = seen.setdefault((a, letter), b)
            old = root(old)
            if b != old:
                parent[b] = old
                changed = True
        if not changed:
            break
    representatives = {root(x) for x in range(len(parent))}
    labels = {letter for _, letter, _ in edges}
    return len(representatives) == 1 and labels == {-2, -1, 1, 2}


def return_basis_test() -> dict:
    """Check all declared phase return pairs by separate group folding."""
    tested = 0
    for n in range(13):
        for word in phase_words(n):
            returns = first_returns(word)
            require(
                free_basis_check(returns), 'ordered_returns.py: free_basis_check(returns)'
            )
            tested += 1
    require(
        not free_basis_check(((1, 2),)),
        'ordered_returns.py: not free_basis_check(((1, 2),))',
    )
    return {
        'test': 'exact_phase_return_bases',
        'factors': tested,
        'max_factor_length': 12,
        'periodic_UV_not_a_basis': True,
    }


def domain(M: int, word: tuple[int, ...]) -> dict[int, int]:
    """Retain original entering states and their confined endpoint images."""
    out = {}
    for start in range(3, M + 1):
        z = start
        for kind in word:
            z = pair(z, kind)
            if z is None or not 3 <= z <= M:
                break
        else:
            out[start] = z
    return out


def rank_loss(M: int) -> dict:
    """Construct a nested legal factor with an empty original-source domain."""
    word, rows = (), []
    current = domain(M, word)
    while current:
        returns = first_returns(word)
        require(
            free_basis_check(returns), 'ordered_returns.py: free_basis_check(returns)'
        )
        options = []
        for r in returns:
            trial = r + word
            new = domain(M, trial)
            require(
                set(new) <= set(current), 'ordered_returns.py: set(new) <= set(current)'
            )
            options.append((len(new), len(trial), trial, new, r))
        count, length, chosen, new, r = min(options, key=lambda a: a[:3])
        require(count < len(current), (M, word, returns))
        rows.append(
            {
                'word_length': len(word),
                'rank': len(current),
                'return_words': [
                    ''.join('U' if k == 1 else 'V' for k in s) for s in returns
                ],
                'child_ranks': [a[0] for a in options],
                'chosen_length': length,
                'chosen_rank': count,
            }
        )
        word, current = chosen, new
    return {
        'test': 'constructive_rank_loss',
        'M': M,
        'rows': rows,
        'dead_word': ''.join('U' if k == 1 else 'V' for k in word),
        'phase_cell': [str(t) for t in word_cell(word)],
    }


@cache
def phase_children(word: tuple[int, ...]) -> tuple[int, ...]:
    """List precisely the letters that extend this phase cylinder."""
    children = []
    for kind in (1, 2):
        try:
            word_cell((*word, kind))
        except ValueError:
            continue
        children.append(kind)
    return tuple(children)


def increasing_partial_maps(n: int) -> Iterator[tuple[int | None, ...]]:
    """Enumerate all increasing partial self-maps of a finite chain."""
    for k in range(n + 1):
        for dom in combinations(range(n), k):
            for image in combinations(range(n), k):
                out = [None] * n
                for x, y in zip(dom, image):
                    out[x] = y
                yield tuple(out)


def abstract_test(n: int, cap: int = 200) -> dict:
    """Check every ordered map pair off its common fixed core."""
    maps = list(increasing_partial_maps(n))
    greatest, witness, pairs = 0, None, 0
    for u in maps:
        for v in maps:
            pairs += 1
            core = {z for z in range(n) if u[z] == v[z] == z}
            arena = [((), tuple(z for z in range(n) if z not in core))]
            if not arena[0][1]:
                continue
            for length in range(1, cap + 1):
                nxt = []
                for word, states in arena:
                    for kind in phase_children(word):
                        mapping = u if kind == 1 else v
                        ends = tuple(
                            mapping[z] for z in states if mapping[z] is not None
                        )
                        require(
                            all(z not in core for z in ends),
                            'ordered_returns.py: all(z not in core for z in ends)',
                        )
                        if ends:
                            nxt.append(((*word, kind), ends))
                if not nxt:
                    if length - 1 > greatest:
                        greatest, witness = length - 1, [u, v, arena]
                    break
                arena = nxt
            else:
                raise RuntimeError('finite abstract check reached its cap')
    return {
        'test': 'all_ordered_partial_injections',
        'states': n,
        'maps': len(maps),
        'pairs': pairs,
        'last_success': greatest,
        'witness': witness,
    }


def potential_controls() -> dict:
    """Check native valuation families and the linear-rate order control."""
    # One fixed-residue/phase correction cannot pay for zero-error trajectories.
    # Use exact phase words and the prescribed source 3**Qexp for each length.
    family = []
    for n in (5, 10, 20):
        phase, word = Fraction(32, 27), []
        for _ in range(n):
            kind = 2 if phase < Fraction(9, 8) else 1
            word.append(kind)
            phase *= Fraction(32, 27) if kind == 2 else Fraction(8, 9)
        w = tuple(word)
        qexp = sum(k + 1 for k in w)
        pexp = sum(2 * k + 1 for k in w)
        z0, z = 3**qexp, 3**qexp
        for kind in w:
            y = pair(z, kind)
            require(y is not None, 'ordered_returns.py: y is not None')
            require(
                (9 if kind == 1 else 27) * y == (8 if kind == 1 else 32) * z,
                'ordered_returns.py: (9 if kind == 1 else 27) * y == (8 if kind == 1 else 32) * z',
            )
            z = y
        require(z == 2**pexp, 'ordered_returns.py: z == 2**pexp')
        require(
            Fraction(3, 4) < Fraction(z, z0) < Fraction(4, 3),
            'ordered_returns.py: Fraction(3, 4) < Fraction(z, z0) < Fraction(4, 3)',
        )
        family.append({'n': n, 'qexp': qexp, 'pexp': pexp})
    refunds = []
    for h in (4, 8, 12, 16):
        z = (3 ** (h + 2) - 1) // 8
        require(8 * z == 3 ** (h + 2) - 1, 'ordered_returns.py: 8 * z == 3**(h + 2) - 1')
        require(pair(z, 1) == 3**h, 'ordered_returns.py: pair(z, 1) == 3**h')
        require(
            z % 2 == 1 and z % 3 != 0, 'ordered_returns.py: z % 2 == 1 and z % 3 != 0'
        )
        refunds.append({'h': h, 'source': z, 'end': 3**h})
    binary_losses = []
    for h in (18, 36, 54):
        z = 2**h
        end = pair(z, 1)
        require(end == (8 * z + 1) // 9, 'ordered_returns.py: end == (8 * z + 1) // 9')
        require(
            end % 2 == 1 and end % 3 != 0,
            'ordered_returns.py: end % 2 == 1 and end % 3 != 0',
        )
        binary_losses.append({'h': h, 'source': z, 'end': end})
    # Common fixed core plus translation maps: order and return-word rigidity
    # alone allow a linear lifetime in the original source.
    controls = []
    for M in (24, 96, 384):
        z, phase = M, Fraction(1)
        for length in range(1, 3001):
            kind = 2 if phase < Fraction(9, 8) else 1
            phase *= Fraction(32, 27) if kind == 2 else Fraction(8, 9)
            if kind == 1 and z == 3:
                controls.append({'source': M, 'death_return': length})
                break
            z += 1 if kind == 2 else -1
        else:
            raise RuntimeError('translation control did not terminate')
    return {
        'test': 'potential_and_rate_controls',
        'zero_error_family': family,
        'v3_refunds': refunds,
        'v2_losses': binary_losses,
        'translation_control': controls,
    }


def run() -> None:
    """Run the complete finite obligations for this module."""
    result = commutators()
    require(
        result['counts'] == {0: 49, -1: 8, 1: 8}, 'complete common-domain commutator'
    )
    require(
        [8, 8, 9] in result['nonzero'] and [29, 31, 30] in result['nonzero'],
        'opposite commutator witnesses',
    )
    require(pair(7, 1) == 6 and pair(6, 2) == 7, 'frequency one-half cycle')
    require(
        pair(8, 2) == 10 and pair(10, 1) == 9 and pair(9, 1) == 8,
        'frequency one-third cycle',
    )
    result = return_basis_test()
    require(result['factors'] == 91, 'all phase factors through length twelve')
    for k, count in ((1, 4), (2, 4), (4, 5), (8, 3), (12, 3), (21, 0)):
        result = grammar_graph(1536, k)
        require(
            len(result['components']) == count,
            'complete phase-grammar cyclic components',
            k,
        )
        if k in (8, 12):
            require(
                all(
                    row['min'] >= 14
                    and row['max'] <= 20
                    and row['cycle_generators'] == [(3, 2)]
                    for row in result['components']
                ),
                'retained five-cycles',
            )
    expected = {
        24: ([0, 1, 2, 9, 26, 153], [22, 10, 7, 3, 1, 0]),
        96: ([0, 1, 3, 6, 13, 30, 157], [94, 50, 21, 5, 2, 1, 0]),
        384: ([0, 1, 3, 6, 13, 30, 157], [382, 210, 97, 26, 2, 1, 0]),
        1536: ([0, 1, 3, 6, 13, 30, 157], [1534, 850, 378, 105, 6, 1, 0]),
    }
    for bound, (lengths, ranks) in expected.items():
        result = rank_loss(bound)
        require(
            [r['word_length'] for r in result['rows']] + [len(result['dead_word'])]
            == lengths,
            'nested return lengths',
            bound,
        )
        require(
            [r['rank'] for r in result['rows']] + [0] == ranks,
            'original-source domain ranks',
            bound,
        )
    for n, pairs, length in ((1, 4, 2), (2, 36, 7), (3, 400, 12), (4, 4900, 17)):
        result = abstract_test(n)
        require(
            (result['pairs'], result['last_success']) == (pairs, length),
            'complete ordered-map pairs',
            n,
        )
    result = potential_controls()
    require(
        [r['death_return'] for r in result['translation_control']] == [122, 520, 2110],
        'linear-rate control',
    )
