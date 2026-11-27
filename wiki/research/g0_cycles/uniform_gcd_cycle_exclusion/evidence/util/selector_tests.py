"""Complete finite sparse-selector tests on literal coprime words."""

from __future__ import annotations

import json
from bisect import bisect_left
from collections import defaultdict
from pathlib import Path

from tools import Checker


def run(wiki: Path, checker: Checker) -> None:
    """Reconstruct all fixtures and exhaust triples and equal windows."""

    def require(condition: object, label: str) -> None:
        if not checker.check(label, bool(condition)):
            raise ValueError(label)

    base = json.loads(
        (
            wiki
            / 'theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json'
        ).read_text()
    )
    fixtures = [
        [],
        [(195, 264)],
        [(155, 147)],
        [(155, 147), (149, 145)],
        [(155, 147), (149, 145), (185, 135)],
    ]
    for fixture, swaps in enumerate(fixtures):
        word = base.copy()
        for i, j in swaps:
            word[i], word[j] = word[j], word[i]
        k, a = len(word), sum(word)
        require((k, a) == (306, 485), 'selector fixture totals')
        numerator = prefix = 0
        for e in word:
            numerator = 3 * numerator + (1 << prefix)
            prefix += e
        delta = (1 << a) - 3**k
        nums = [numerator]
        for e in word[:-1]:
            value = 3 * nums[-1] + delta
            require(value % (1 << e) == 0, 'selector exact rotation')
            nums.append(value >> e)
        require(3 * nums[-1] + delta == nums[0] << word[-1], 'selector closure')
        require(delta > 0 and min(nums) > delta, 'all fixture states exceed one')
        require(all(n % 2 for n in nums), 'all fixture numerators odd')
        if fixture < 4:
            residual = nums[159] - nums[187] + nums[167]
            require(
                -delta < residual < 0 and residual % 2, 'fixed raw triple certificate'
            )
        else:
            # Every two-positive/one-negative expression, repeated indices
            # included. Only the two nearest negative terms can minimize it.
            ordered = sorted((n, i) for i, n in enumerate(nums))
            best = None
            pairs = 0
            for i in range(k):
                for j in range(i, k):
                    pairs += 1
                    total = nums[i] + nums[j]
                    pos = bisect_left(ordered, (total, -1))
                    for index in (pos - 1, pos):
                        if 0 <= index < k:
                            value, negative = ordered[index]
                            case = (abs(total - value), i, negative, j)
                            if best is None or case < best:
                                best = case
            require(pairs == k * (k + 1) // 2, 'complete repeated-index pair list')
            require(best is not None, 'triple minimum exists')
            if best is None:
                raise ValueError('Missing triple minimum')
            expected = nums[147] - nums[183] + nums[196]
            require(best == (expected, 147, 183, 196), 'exact minimizing triple')
            require(20 * delta < expected < 21 * delta, 'all raw triples exceed twenty')
            require(3 * min(nums) > expected, 'same-sign triples exceed mixed minimum')
            # Negation covers the other mixed sign pattern. Same-sign triples
            # exceed three, since every state exceeds one.

        prefixes = [0]
        for e in word * 2:
            prefixes.append(prefixes[-1] + e)
        best_window = None
        for length in range(1, k):
            groups: dict[int, list[int]] = defaultdict(list)
            for p in range(k):
                groups[prefixes[p + length] - prefixes[p]].append(p)
            for total, positions in groups.items():
                ordered_windows = sorted(
                    (2 * nums[(q + length) % k] - nums[q], q) for q in positions
                )
                for p in positions:
                    target = nums[(p + length) % k] - nums[p]
                    pos = bisect_left(ordered_windows, (target, -1))
                    for index in (pos - 1, pos):
                        if 0 <= index < len(ordered_windows):
                            value, q = ordered_windows[index]
                            case = (abs(target - value), length, total, p, q)
                            if best_window is None or case < best_window:
                                best_window = case
        require(best_window is not None, 'equal-window minimum exists')
        if best_window is None:
            raise ValueError('Missing equal-window minimum')
        require(best_window[0] > delta, 'every equal-window residual exceeds one')
        if fixture < 3:
            location = [(298, 470, 171, 169), (10, 17, 159, 194), (298, 470, 171, 169)]
            require(
                best_window[1:] == location[fixture], 'exact equal-window minimizer'
            )
        if fixture == 0:
            residual = nums[129] - 8 * nums[182] - delta
            require(residual != 0, 'literal-offset certificate is nonzero')
            v2 = v3 = 0
            while residual % 2 == 0:
                residual //= 2
                v2 += 1
            while residual % 3 == 0:
                residual //= 3
                v3 += 1
            require((v2, v3) == (7, 4), 'literal-offset removable factors')
            require(
                0 < abs(residual) < delta, 'literal-offset full-conductor certificate'
            )
    print(
        'Five exact fixtures: equal-window failure; four raw triples; full triple obstruction'
    )
