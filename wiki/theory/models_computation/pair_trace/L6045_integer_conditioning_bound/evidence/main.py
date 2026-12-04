"""Check positive source classes, whole guards and conditional survival.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6045_integer_conditioning_bound/evidence/main.py
Default and quick modes run the same exact finite obligations, normally
under ten seconds and below 1 GiB. Every source from 1 through 20000 is
closed; the analytic tail covers all larger sources. The written proof
supplies the general conditional and infinite-horizon statements.
"""
from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser


def require(test: bool, message: str) -> None:
    """Reject a failed mathematical obligation in either Python mode."""
    if not test:
        raise ValueError(message)


def orbit(source: int) -> dict[int, tuple[int, int, int]]:
    """Close the literal trajectory, retaining length, count and carry."""
    x, length, count, carry = source, 0, 0, 0
    rows = {}
    while x not in rows:
        require(length < 2000, f'unresolved source {source}')
        require(2**length*x-carry == 3**count*source, 'whole source guard')
        rows[x] = length, count, carry
        bit = x & 1
        if bit:
            x = (3*x+1)//2
            carry = 3*carry+2**length
        else:
            x //= 2
        count += bit
        length += 1
    old_length, old_count, _ = rows[x]
    require(x in (1, 2), 'unresolved cycle')
    require(F(3**(count-old_count), 2**(length-old_length)) == F(3, 4),
            'cycle must attenuate later heads')
    return rows


def source_classes() -> bool:
    """Compute disjoint excess classes and bound the missing source tail."""
    source, horizon, cap = 27, 58, 20000
    whole = orbit(source)
    original = {x: row for x, row in whole.items() if row[0] <= horizon}
    _, endpoint, odd, original_carry = max(
        (t, x, p, c) for x, (t, p, c) in original.items())
    require(endpoint == 46 and odd == 37, 'original 27 prefix')
    radius = F((endpoint+1)*2**horizon, 3**odd)
    require(radius < cap+1, 'complete possible gaining source pool')
    require(2**9*radius < cap+1, 'complete price-at-most-512 source pool')
    shells: dict[int, F] = {}
    boundaries: dict[int, set[int]] = {d: set() for d in range(10)}
    later_boundaries: dict[int, set[int]] = {d: set() for d in range(10)}
    later_radius = F(24*2**59, 3**37)
    require(2**9*later_radius < cap+1, 'complete time-59 boundary pool')
    latest_release = 0
    maximum = F(0)
    affine_checks = 0
    first_gains = []
    for m in range(1, cap+1):
        rows = orbit(m)
        meetings = [(s, x, p, c, *original[x])
                    for x, (s, p, c) in rows.items() if x in original]
        for x, (s, p, _) in rows.items():
            if x == 23:
                t, o, _ = whole[x]
                require(t == 59, 'first smaller-source meeting time')
                gamma = F(3**p*2**t, 2**s*3**o)
                if gamma > 1:
                    first_gains.append(m)
                if m % 2 and p == o and 0 <= s-t <= 9:
                    later_boundaries[s-t].add(m-2**(s-t)*source)
        if not meetings:
            continue
        s, x, p, carry, t, o, _ = min(meetings)
        gamma = F(3**p*2**t, 2**s*3**o)
        excess = p-o
        maximum = max(maximum, gamma)
        require(gamma*(m+1) <= radius, 'positive source price')
        for ss, _, pp, _, tt, oo, _ in meetings:
            require(F(3**pp*2**tt, 2**ss*3**oo) == gamma,
                    'relative clock changes under suffix appending')
            require(pp-oo == excess, 'excess changes under suffix appending')
        if m % 2 == 0:
            continue
        shells[excess] = shells.get(excess, F(0))+gamma**2
        if excess == 0 and 0 <= s-t <= 9:
            delta = s-t
            boundaries[delta].add(m-2**delta*source)
            latest_release = max(latest_release, t)
        if 1 <= excess <= 4:
            # Append the exact original suffix to put the cut at horizon 58.
            added_count = odd-o
            suffix_carry = 2**(horizon-t)*endpoint-3**added_count*x
            full_carry = 3**added_count*carry+2**s*suffix_carry
            full_length = s+horizon-t
            full_count = p+added_count
            require(full_count == odd+excess, 'conditioned cut count')
            require(2**full_length*endpoint-full_carry == 3**full_count*m,
                    'whole appended conductor')
            require(full_length >= horizon, 'tight cut length')
            for digit in (0, 1, 2):
                eta = source+3**excess*digit
                formal_endpoint = F(3**odd*eta+original_carry, 2**horizon)
                cut = (2**full_length*formal_endpoint-full_carry)/3**full_count
                require(cut == m+2**(full_length-horizon)*digit,
                        'exact Haar cut affine map')
            affine_checks += 1
    require(maximum == 1, '27 has a strict gain before time 59')
    require(set(first_gains) == {15, 23}, 'complete first-gain source list')
    require(affine_checks > 100, 'missing conditioned cut checks')
    expected = {
        0: {0}, 1: {1}, 2: {1}, 3: {5}, 4: {5, 17},
        5: {17, 21, 35, 39, 63}, 6: {21, 35, 49, 65, 69, 79, 127},
    }
    require(all(boundaries[d] == values for d, values in expected.items()),
            'complete boundary sets')
    require(latest_release == 41, 'bounded-price release plateau')
    require(later_boundaries == boundaries, 'time-59 equal-count profile')
    missing_mass = radius**2/F(cap+1)
    require(shells[4]+missing_mass < F(1, 9),
            'conditional gain probability must be below one ninth')
    return True


def main() -> int:
    """Run all finite proof-certificate obligations."""
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    checker.check('whole integer source pools and conditional cut bound', source_classes())
    checker.check('three-map squared flow and five-map failure',
                  F(1, 4)+F(3, 4) == 1 and F(1, 4)+F(5, 4) > 1)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
