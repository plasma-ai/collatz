"""Check rung entry classification, relative clocks, and the reciprocal telescope.

From the repository root, run:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6043_ladder_entry_ledger/evidence/main.py
Both modes perform the same finite tests, normally under ten seconds and below
1 GiB. Sources through 3000 are followed to repetition; no capped incomplete
path counts as verified. The written proof supplies the full tree identity.
"""
from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser


def require(test: bool, message: str) -> None:
    """Reject a failed obligation even under optimized Python."""
    if not test:
        raise ValueError(message)


def step(x: int) -> int:
    """Apply one actual positive shortcut step."""
    return (3*x+1)//2 if x & 1 else x//2


def complete(source: int) -> list[tuple[int, F]]:
    """Follow a source to repetition, recording first-visit clocks."""
    x, clock, length = source, F(1), 0
    seen, path = set(), []
    while x not in seen:
        require(length < 2000, 'unresolved source')
        seen.add(x)
        path.append((x, clock))
        clock *= F(3, 2) if x & 1 else F(1, 2)
        x = step(x)
        length += 1
    require(x in (1, 2), 'unexpected repeat')
    return path


def classify(
    n: int, horizon: int, paths: dict[int, list[tuple[int, F]]],
) -> tuple[dict[str, int], list[tuple[int, int, F]]]:
    """Classify every first entry from the declared complete source pool."""
    original = complete(n)
    require(len(original) > horizon and original[horizon][0] not in (1, 2),
            'nonperiodic tested endpoint')
    xs = [x for x, _ in original[:horizon+1]]
    clocks = [a for _, a in original[:horizon+1]]
    position = {x: t for t, x in enumerate(xs)}
    require(all(F(x)/a < 3001 for x, a in zip(xs, clocks, strict=True)),
            'the source pool contains every possible strict gain')
    up_entries, down_entries = {}, {}
    for r, y in enumerate(xs[:-1]):
        if y % 2 == 0:
            continue
        up_entries[3*y+1] = r
        k, z = 0, step(y)
        while z % 2 == 0:
            k += 1
            z //= 2
        for i in range(1, k//2+1):
            numerator = y-(4**i-1)//3
            require(numerator % 4**i == 0, 'down rung integrality')
            rung = numerator//4**i
            require(rung > 0 and rung % 2 == 1, 'down rung domain')
            if r+2*i < horizon:
                down_entries[rung] = (r, i)
    totals = {'initial': 0, 'orbit': 0, 'up': 0, 'down': 0}
    gains = []
    for source, path in paths.items():
        first = next(((j, position[x], c) for j, (x, c) in enumerate(path)
                      if x in position), None)
        if first is None:
            continue
        j, at, clock = first
        relative = clock/clocks[at]
        if relative > 1:
            gains.append((at, source, relative))
        if at == 0:
            totals['initial'] += 1
        elif j == 0:
            totals['orbit'] += 1
            require(relative == 1/clocks[at], 'empty-head clock')
        else:
            previous = path[j-1][0]
            if previous in up_entries:
                totals['up'] += 1
                r = up_entries[previous]
                # At the side root the final edge has clock1/2.
                require(relative == path[j-1][1]/(3*clocks[r]), 'up-root clock')
                if source % (3*xs[r]+1) == 0:
                    ratio = source//(3*xs[r]+1)
                    if ratio > 0 and ratio & (ratio-1) == 0:
                        require(relative == F(1, 3*ratio)/clocks[r], 'spine clock')
                # Locate the actual first odd predecessor of that even spine.
                side = 3*xs[r]+1
                spine = set()
                while side <= max(x for x, _ in path[:j]):
                    spine.add(side)
                    side *= 2
                if any(x in spine for x, _ in path[:j]):
                    join = next(k for k, (x, _) in enumerate(path[:j]) if x in spine)
                    if join > 0:
                        rung = path[join-1][0]
                        exponent = 1
                        while 4**exponent*xs[r]+(4**exponent-1)//3 < rung:
                            exponent += 1
                        require(rung == 4**exponent*xs[r]+(4**exponent-1)//3,
                                'up rung classification')
                        require(relative == path[join-1][1]/(4**exponent*clocks[r]),
                                'up rung clock')
            elif previous in down_entries:
                totals['down'] += 1
                r, i = down_entries[previous]
                require(relative == path[j-1][1]*4**i/clocks[r], 'down rung clock')
            else:
                raise ValueError(('unclassified first entry', n, source, at, previous))
    return totals, sorted(gains)


def telescope() -> bool:
    """Check the finite reciprocal identity at each tested prefix."""
    for n in (1, 3, 7, 27, 31, 251, 1567, 4053039):
        x, clock, total = n, F(1), F(0)
        for _ in range(250):
            total += 1/clock
            clock *= F(3, 2) if x & 1 else F(1, 2)
            x = step(x)
            require(total == 4*(x/clock-n)+1/clock-1, 'reciprocal identity')
    return True


def main() -> int:
    """Run all declared finite evidence obligations."""
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    paths = {n: complete(n) for n in range(1, 3001)}
    checker = Checker()
    orbit27 = complete(27)
    checker.check('actual visits to 31, 47 and 251',
                  [orbit27[t][0] for t in (3, 4, 27)] == [31, 47, 251])
    totals, gains = classify(27, 59, paths)
    checker.check('all joining sources through 3000 classified for 27',
                  totals == {'initial': 7, 'orbit': 56, 'up': 1145, 'down': 118})
    checker.check('first smaller-source gain at 59 via 15',
                  min((t, n) for t, n, _ in gains if n < 27) == (59, 15))
    checker.check('no source gain before 59 for 27', gains[0][0] == 59)
    totals31, gains31 = classify(31, 56, paths)
    checker.check('all joining sources through 3000 classified for 31',
                  totals31 == {'initial': 268, 'orbit': 53, 'up': 887, 'down': 118})
    checker.check('27 enters 31 at time zero with clock 9/8', (0, 27, F(9, 8)) in gains31)
    checker.check('exact reciprocal-clock telescope on every tested prefix', telescope())
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
