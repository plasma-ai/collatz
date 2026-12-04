"""Exact stopping ledgers, finite supplier tests and scoped local refutations.

All theorem guards use Checker through require, including under Python -O.
Floating logarithms are diagnostic only. No all-length supplier is inferred.
"""

import json
import math

import gmpy2 as gp
from gmpy2 import mpq, mpz

from .model import IntegerPath, log2, product, require


def stopping(checker, path):
    """Completed shifted-clock stops and both exact multiplicative ledgers."""
    path.check_envelope(checker, 20)
    shift = 2 * max(1, path.M.bit_length() + 20)
    rows = []
    for ratio in (2, 4, 8, 16, 19, 60):
        stops = [0]
        for j in range(1, path.n + 1):
            if path.B[j] + shift >= ratio * (path.B[stops[-1]] + shift):
                stops.append(j)
        require(checker, 'shifted fixture has a completed block', len(stops) >= 2)
        end = stops[-1]
        total_clock = path.B[end]
        boundary = product(path.m[j] for j in stops[1:-1])
        lambda_product = mpq(1)
        terminal_product = mpz(1)
        toll_product = mpz(1)
        for start, finish in zip(stops, stops[1:]):
            span = path.B[finish] - path.B[start]
            tolls = product(c for _, _, c in path.seq[start:finish])
            lambda_product *= mpq(mpz(1) << span, path.m[start] * tolls)
            toll_product *= tolls
            terminal_product *= path.m[finish] << span
            require(checker, 'shifted stop complete span',
                    span >= (ratio - 1) * (path.B[start] + shift))
        require(checker, 'shifted complete Lambda ledger',
                lambda_product * boundary == mpq(mpz(1) << total_clock,
                                                  path.M * toll_product))
        require(checker, 'shifted complete terminal ledger',
                terminal_product == (path.m[end] << total_clock) * boundary)
        require(checker, 'shifted geometric boundary clock',
                (ratio - 1) * sum(path.B[j] + shift for j in stops[1:-1])
                <= total_clock + shift)
        require(checker, 'shifted number of completed blocks',
                ratio ** (len(stops) - 1) * shift <= total_clock + shift)
        rows.append(dict(ratio=ratio, shift=shift, stops=stops, N=total_clock,
                         boundary_bits=log2(boundary),
                         rational_bound=str(mpq(3 * (total_clock + shift),
                                                5 * (ratio - 1))),
                         excluded_suffix_edges=path.n - end))
    return rows


def finite_supplier(checker, path):
    """Every eligible contiguous segment, exact A=2 and B0=0 comparisons."""
    toll_prefix = [mpz(1)]
    clock_prefix = [mpz(1)]
    for d, k, c in path.seq:
        toll_prefix.append(toll_prefix[-1] * c)
        clock_prefix.append(clock_prefix[-1] * (d + k))
    counts = {15: 0, 100: 0}
    for start in range(path.n):
        source_powers = {lam: path.m[start] ** lam for lam in counts}
        for end in range(start + 1, path.n + 1):
            span = path.B[end] - path.B[start]
            eligible = [lam for lam in counts
                        if span >= lam and source_powers[lam] <= mpz(1) << span]
            if not eligible:
                continue
            terms = end - start
            tolls = toll_prefix[end] // toll_prefix[start]
            clocks = clock_prefix[end] // clock_prefix[start]
            rhs = (path.m[start] ** 100 * tolls ** 100 * path.m[end]
                   * clocks ** 200) << (200 * terms)
            require(checker, 'finite supplier A=2 epsilon=0',
                    mpz(1) << (99 * span) <= rhs)
            require(checker, 'finite supplier A=2 epsilon=1/50',
                    mpz(1) << (97 * span) <= rhs)
            for lam in eligible:
                counts[lam] += 1
    require(checker, 'finite supplier eligibility coverage',
            counts == {15: 5071, 100: 1913})
    return dict(A=2, B0=0, epsilon=['0', '1/50'], eligible_segments=counts)


def short_blocks(path):
    """Complete bank charges; logs report sizes, not new theorem guards."""
    rows = []
    for length in (4, 8, 16, 32, 64):
        cuts = list(range(0, path.n, length)) + [path.n]
        charge = sum(log2(path.m[j]) for j in cuts[1:-1])
        rows.append(dict(maximum_edges=length, blocks=len(cuts) - 1,
                         boundary_bits=charge, slack_charge=1.01 * charge,
                         available_margin=path.Lambda - .01 * path.logX))
    return rows


def cycle_ratios(checker, here):
    """Reconstruct complete delivered cycles, with Q excluding source log."""
    rows = []
    for raw in json.loads((here / 'assets' / 'floor_cycle_controls.json').read_text()):
        bank = mpz(raw['start_bank'])
        sequence = []
        for d, k in raw['edges_D_K']:
            numerator = mpz(3) ** d * bank
            child = (numerator + (mpz(1) << k) - 1) >> k
            toll = (child << k) - numerator
            sequence.append((d, k, toll))
            bank = child
        path = IntegerPath(checker, raw['start_bank'], sequence, 'small_source_cycle')
        require(checker, 'small-source cycle floors and same-bank return',
                not path.floor_failures() and path.m[-1] == path.M)
        q0 = path.N - sum(log2(c) for _, _, c in sequence)
        h0 = sum(1 + math.log2(d + k) for d, k, _ in sequence)
        rows.append(dict(edges=path.n, N=path.N, E=path.Etot, Q=q0, H=h0,
                         min_D=min(d for d, _, _ in sequence),
                         min_K=min(k for _, k, _ in sequence),
                         required_A=(q0 - .01 * path.N) / h0))
    return rows


def unrestricted_d(checker):
    """Toll-seven edges by exact modular lifting; huge banks stay symbolic."""
    require(checker, 'toll-seven base floor', mpz(7) ** 1000 < mpz(1) << 2853)
    rows = []
    for k in (3, 12, 30, 100, 300):
        target = (mpz(1) << k) - 7
        exponent = 0
        for level in range(3, k + 1):
            modulus = mpz(1) << (level + 1)
            if pow(mpz(9), exponent, modulus) != target % modulus:
                exponent += 1 << (level - 3)
            require(checker, 'toll-seven exact discrete-log lifting',
                    pow(mpz(9), exponent, modulus) == target % modulus)
        d = 2 * exponent
        if d < 2:
            d += 1 << (k - 1)
        require(checker, 'toll-seven exact valuation and exponent',
                d >= 2 and (pow(mpz(3), d, mpz(1) << (k + 1)) + 7)
                % (mpz(1) << (k + 1)) == mpz(1) << k)
        rows.append(dict(D=str(d), K=k, C=7, source=1,
                         terminal_expression='(3**D+7)//2**K'))
    return rows


def small_source_scan(checker):
    """All sources up to 2^20 at the single joint clock D=K=300."""
    d = k = 300
    modulus = mpz(1) << k
    power = mpz(3) ** d
    increment = power % modulus
    cap = gp.iroot(mpz(1) << (951 * k), 1000)[0]
    require(checker, 'single-clock exact toll ceiling',
            cap ** 1000 <= mpz(1) << (951 * k) < (cap + 1) ** 1000)
    residue = mpz(0)
    rows = []
    for source in range(1, (1 << 20) + 1):
        residue = (residue + increment) % modulus
        if source % 6 not in (1, 5):
            continue
        toll = modulus - residue
        if toll > cap or toll % 3 == 0:
            continue
        child = (power * source + toll) >> k
        if gp.gcd(child, 6) != 1:
            continue
        path = IntegerPath(checker, source, [(d, k, toll)], 'single_clock_control')
        require(checker, 'single-clock accepted edge floor', not path.floor_failures())
        rows.append(dict(source=source, D=d, K=k, C=str(toll), terminal=str(child)))
    require(checker, 'single-clock exhaustive finite coverage',
            [row['source'] for row in rows] == [74237, 375473, 980089])
    return rows


def debt_potential(checker):
    """The exact equal-clock counterfamily, not a source-small counterpath."""
    rows = []
    for k in (40, 100, 300, 1000):
        modulus = mpz(1) << (k + 1)
        source = ((mpz(1) << k) - 1) * gp.invert(mpz(3) ** k, modulus) % modulus
        if source % 3 == 0:
            source += modulus
        path = IntegerPath(checker, source, [(k, k, 1)], 'debt_potential_control')
        path.check_envelope(checker, 1)
        require(checker, 'debt-potential floor and increasing bank',
                not path.floor_failures() and path.m[1] > source)
        require(checker, 'linear-debt potential A=2 exact refutation',
                (mpz(1) << (99 * k)) * source
                > (path.m[1] * (2 * k) ** 200) << 200)
        require(checker, 'debt example outside tested small-source domain',
                source ** 100 > mpz(1) << k)
        rows.append(dict(D=k, K=k, C=1, source=str(source), terminal=str(path.m[1])))
    return rows


def native_controls(checker):
    rows = []
    for prime, sign, d, k, toll in ((3, -1, 2, 3, 1), (5, 1, 3, 7, 3)):
        require(checker, 'native cycle exact signed identity',
                prime ** d + sign * toll == 2 ** k)
        require(checker, 'native primitive units and floor',
                gp.gcd(toll, 2 * prime) == 1
                and mpz(toll) ** 1000 <= mpz(1) << (951 * k))
        rows.append(dict(prime=prime, sign=sign, D=d, K=k, C=toll,
                         required_A=(.99 * k - math.log2(toll))
                         / (1 + math.log2(d + k))))
    return rows


def run(checker, here, fixtures):
    path = fixtures['slow_256']
    return dict(stopping=stopping(checker, path),
                finite_supplier=finite_supplier(checker, path),
                short_blocks=short_blocks(path), cycles=cycle_ratios(checker, here),
                unbounded_D=unrestricted_d(checker),
                single_clock_sources=small_source_scan(checker),
                debt_potential=debt_potential(checker),
                native_controls=native_controls(checker))
