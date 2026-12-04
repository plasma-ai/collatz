"""Check actual-source masses, cutoff fluxes and invariant source labels.

From the repository root:
cd wiki/theory/models_computation/pair_trace/L6053_source_mass_bias
uv run --no-sync python -O evidence/main.py
Full and quick modes run the same deterministic finite checks.
Normally under one minute and below 1 GiB. No cached output is read.
Infinite statements rely on the owning proof, not this finite domain.
"""

from __future__ import annotations

import json
from fractions import Fraction as F

from tools import Checker, evidence_parser


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def root_seven_pool(bound=10000):
    # An integer is accepted as a nonhit only after its trajectory reaches a
    # cached nonhit, ultimately the explicit 1,2 cycle. No timeouts are used.
    memo = {7: (0, 0), 1: None, 2: None}
    for start in range(1, bound + 1):
        path = []
        local = set()
        x = start
        while x not in memo:
            require(x not in local, 'unexpected cycle; do not silently discard')
            local.add(x)
            path.append((x, x % 2))
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        record = memo[x]
        for x, bit in reversed(path):
            if record is not None:
                record = (record[0] + 1, record[1] + bit)
            memo[x] = record
    rows = {}
    for exponent in (2, 3):
        f = f2 = g = g2 = f2_next = F(0)
        hits = 0
        for m in range(1, bound + 1):
            head = memo[m]
            if head is None:
                continue
            length, odds = head
            completion = F(8 * 2**length, 3**odds)
            require(
                completion >= m + 1, 'positive source capacity with full actual path'
            )
            mass = completion ** (-exponent)
            slack_mass = (completion - m) * completion ** (-exponent - 1)
            f += mass
            g += slack_mass
            if m % 3 == 2:
                f2 += mass
                g2 += slack_mass
                f2_next += completion ** (-exponent - 1)
            hits += 1
        c = F(2**exponent - 1, 3**exponent)
        f_error = f2 - c * f + F(1, 12**exponent)
        g_error = g2 - c * g + f2_next / 2 + F(1, 8 * 12**exponent)
        tail = F(1, (exponent - 1) * bound ** (exponent - 1))
        next_tail = F(1, exponent * bound**exponent)
        require(
            abs(f_error) <= (1 + c) * tail,
            'whole root-tree clock identity plus analytic tail',
        )
        require(
            abs(g_error) <= (1 + c) * tail + next_tail / 2,
            'whole root-tree slack identity plus analytic tail',
        )
        rows[exponent] = dict(
            pool=bound,
            hits=hits,
            c=str(c),
            f=float(f),
            f2=float(f2),
            g=float(g),
            g2=float(g2),
            clock_error=float(f_error),
            slack_error=float(g_error),
            error_bound=float((1 + c) * tail + next_tail / 2),
        )
    return rows


def sources(root, bound, root_completion):
    require(root not in (1, 2), 'acyclic-root test excludes cycle roots')
    memo = {root: (0, 0), 1: None, 2: None}
    for start in range(1, bound + 1):
        x, path, seen = start, [], set()
        while x not in memo:
            require(x not in seen, 'no uncertified nonhit or repeated orbit')
            seen.add(x)
            path.append((x, x % 2))
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        head = memo[x]
        for x, bit in reversed(path):
            if head is not None:
                head = (head[0] + 1, head[1] + bit)
            memo[x] = head
    data = {}
    for n in range(1, bound + 1):
        if memo[n] is not None:
            length, count = memo[n]
            ell = root_completion * F(2**length, 3**count)
            require(ell >= n + 1, 'full-head source capacity')
            data[n] = ell
    return data


def sums(data, cutoff, s, residue=False):
    f, g, nxt = F(0), F(0), F(0)
    for n, ell in data.items():
        if n <= cutoff and (not residue or n % 3 == 2):
            f += ell ** (-s)
            g += (ell - n) * ell ** (-s - 1)
            nxt += ell ** (-s - 1)
    return f, g, nxt


def cutoff_checks():
    data = sources(7, 1501, F(8))
    count = 0
    diagnostics = []
    for s in (2, 3):
        for M in list(range(1, 51)) + [100, 250, 500, 1000]:
            Y = (3 * M + 1) // 2
            f, g, _ = sums(data, M, s)
            fh, gh, _ = sums(data, M // 2, s)
            f2y, g2y, f2yn = sums(data, Y, s, True)
            fluxf = F(8) ** (-s) if M >= 7 else 0
            fluxg = F(8) ** (-s - 1) if M >= 7 else 0
            require(
                f == F(1, 2**s) * fh + F(3, 2) ** s * f2y + fluxf,
                'full physical cutoff including original root flux',
            )
            require(
                g == F(1, 2**s) * gh + F(3, 2) ** s * (g2y + f2yn / 2) + fluxg,
                'full physical slack cutoff including original root flux',
            )
            _, gy, _ = sums(data, Y, s)
            c = F(2**s - 1, 3**s)
            defect = g2y - c * gy
            band = F(1, 3**s) * (gy - gh) - F(2, 3) ** s * (gy - g)
            require(
                defect == band - f2yn / 2 - F(2, 3) ** s * fluxg,
                'residue defect equals moving bands minus exact deposit and flux',
            )
            count += 1
            if M in (100, 1000):
                diagnostics.append(
                    dict(
                        s=s,
                        M=M,
                        residue_defect=float(defect),
                        moving_bands=float(band),
                        deposit=float(f2yn / 2),
                        transported_root_flux=float(F(2, 3) ** s * fluxg),
                    )
                )
    # Nested trees use one fixed hypothetical completion label 100 at 27.
    # All labels agree on overlaps; no fresh labels or CRT lifts are used.
    n, A = 27, F(1)
    old, nest = {}, []
    for t in range(17):
        if t in (0, 1, 2, 4, 8, 16):
            label = 100 * A
            require(label >= n + 1, 'finite tail label dominates actual endpoint')
            pool = sources(n, 500, label)
            require(set(old) <= set(pool), 'backward-tree inclusion')
            require(
                all(pool[m] == ell for m, ell in old.items()),
                'fixed source label on overlaps',
            )
            nest.append(
                dict(
                    t=t,
                    root=n,
                    completion=str(label),
                    sources=len(pool),
                    flux_s2=float(label**-2),
                )
            )
            old = pool
        bit = n % 2
        A *= F(3 if bit else 1, 2)
        n = (3 * n + 1) // 2 if bit else n // 2
    return dict(exact_cutoffs=count, diagnostics=diagnostics, nested_trees=nest)


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    root = root_seven_pool()
    bands = cutoff_checks()
    checker.check(
        'complete physical source pool',
        root[2]['hits'] == 1848 and root[3]['hits'] == 1848,
    )
    checker.check('108 exact cutoff identities', bands['exact_cutoffs'] == 108)
    checker.check(
        'six nested trees with fixed overlap labels', len(bands['nested_trees']) == 6
    )
    print(json.dumps(dict(root=root, bands=bands), indent=2))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
