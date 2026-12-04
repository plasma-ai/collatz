"""Exact arithmetic evidence for guarded period."""

from pathlib import Path
from tools import Checker


def check(outdir: Path) -> None:
    """Replay exact native arithmetic; finite tests do not prove a global floor."""
    checker = Checker(quiet=True)

    def _require(ok: bool, name: str) -> None:
        if not checker.check(name, ok):
            raise ValueError(name)

    'Exact first tests of a root-invariant periodic-prefix guard.\n\nThe guard is total independently of future termination. Passing finite\nexamples does not establish its unresolved-branch clock floor.\n'
    from itertools import product
    from pathlib import Path
    import json

    P, Q = (243, 128)
    OUT = outdir

    def edge(t):
        d = 8 if t % Q == 88 else 9 if t % Q == 19 else None
        if d is None:
            return None
        u = (P * t - d) // Q
        _require(u > t, 'u > t')
        n = 36 * t - 5
        for b in '1101110' if d == 8 else '1110110':
            _require(n > 1 and n % 2 == int(b), 'n > 1 and n % 2 == int(b)')
            n = (3 * n + 1) // 2 if n % 2 else n // 2
        _require(n == 36 * u - 5, 'n == 36 * u - 5')
        return (d, u)

    def history(t):
        rev = []
        while (d := (-Q * t % P)) in (8, 9):
            u = (Q * t + d) // P
            _require(0 < u < t and edge(u) == (d, t), '0 < u < t and edge(u) == (d, t)')
            rev.append(d)
            t = u
        ds = rev[::-1]
        return (t, len(ds), sum((a != b for a, b in zip(ds, ds[1:]))))

    def affine(word):
        pp = qq = 1
        D = 0
        for d in word:
            D = P * D + d * qq
            pp *= P
            qq *= Q
        return (pp, qq, D)

    def literal_root(word):
        pp, qq, D = affine(word)
        rho = D * pow(pp, -1, qq) % qq
        for j in range(P):
            s = rho + j * qq
            if s and history(s)[1] == 0:
                break
        else:
            raise AssertionError('No root lift')
        ts = [s]
        for d in word:
            dd, u = edge(ts[-1])
            _require(d == dd, 'd == dd')
            ts.append(u)
        return (s, ts)

    def period_check(t, K):
        """Return exact F_K(t), with either exit or a broken period guard."""
        _require(K >= 1, 'K >= 1')
        bound = (8 * K + t.bit_length() - 1) // 7
        word, pi = ([], [])
        while (e := edge(t)) is not None:
            d, u = e
            word.append(d)
            j = pi[-1] if pi else 0
            if pi:
                while j and word[j] != d:
                    j = pi[j - 1]
                if word[j] == d:
                    j += 1
            pi.append(j)
            shortest = len(word) - pi[-1]
            if shortest > K:
                _require(len(word) - 1 <= bound, 'len(word) - 1 <= bound')
                return (len(word) - 1, 'period_failure', shortest)
            _require(len(word) <= bound, 'len(word) <= bound')
            t = u
        return (len(word), 'exit', 0)

    def brute_credit(t, K):
        best = 0
        for ell in range(1, K + 1):
            for w in product((8, 9), repeat=ell):
                pp, qq, D = affine(w)
                z = (pp - qq) * t - D
                _require(z > 0, 'z > 0')
                best = max(best, ((z & -z).bit_length() - 1) // 7)
        return best

    def raw(t):
        s, B, r = history(t)
        return (t**100).bit_length() - 200 * B + 105 * r + 100 * s.bit_length() ** 2

    def rank(t, K_of_root, cache):
        s, B, _ = history(t)
        K = K_of_root(s)
        if (s, K) not in cache:
            cache[s, K] = period_check(s, K)
        F, why, _ = cache[s, K]
        if why == 'exit':
            _require(B <= F, 'B <= F')
            return (100 * s.bit_length() ** 2 + F - B, why)
        return (max(0, raw(t)), why)

    word_specs = [
        ('creation', (9,) + (8,) * 207),
        ('alternating', (8, 9) * 128),
        ('thue_morse', tuple((9 - i.bit_count() % 2 for i in range(128)))),
        ('mixed', (9, 8, 8, 9, 8, 9, 9) * 12),
    ]
    paths = []
    for name, w in word_specs:
        s, ts = literal_root(w)
        for _ in range(100):
            e = edge(ts[-1])
            if e is None:
                break
            ts.append(e[1])
        else:
            raise AssertionError('Finite test exceeded its explicit cap')
        paths.append((name, s, ts))
    for supplied in (24467, 46449, 386520, 733784, 1393043, 2644605, 38288915):
        s, _, _ = history(supplied)
        ts = [s]
        for _ in range(100):
            e = edge(ts[-1])
            if e is None:
                break
            ts.append(e[1])
        else:
            raise AssertionError('Supplied finite test exceeded its cap')
        _require(supplied in ts, 'supplied in ts')
        paths.append(('supplied', s, ts))
    identity_checks = negative_checks = ledger_checks = guarded_edges = 0
    min_negative_drop = None
    branch_counts = {'exit': 0, 'period_failure': 0}
    rows = []
    for name, s, ts in paths:
        for K in (1, 2, 3, 5):
            Fs = period_check(s, K)[0]
            accrued = 0
            for j, t in enumerate(ts):
                F = period_check(t, K)[0]
                if j < 5:
                    _require(F == brute_credit(t, K), 'F == brute_credit(t, K)')
                    identity_checks += 1
                if j:
                    change = F - prev_F
                    _require(change >= -1, 'change >= -1')
                    accrued += change + 1
                    _require(F - accrued == Fs - j, 'F - accrued == Fs - j')
                    ledger_checks += 1
                if j + 1 < len(ts):
                    Fu = period_check(ts[j + 1], K)[0]
                    drop = raw(t) - F - (raw(ts[j + 1]) - Fu)
                    _require(drop >= 1, 'drop >= 1')
                    negative_checks += 1
                    min_negative_drop = (
                        drop
                        if min_negative_drop is None
                        else min(min_negative_drop, drop)
                    )
                prev_F = F
            cache = {}
            for t, u in zip(ts, ts[1:]):
                rt, why = rank(t, lambda _: K, cache)
                ru, why2 = rank(u, lambda _: K, cache)
                _require(why == why2 and rt > ru, 'why == why2 and rt > ru')
                guarded_edges += 1
                branch_counts[why] += 1
        h = s.bit_length()
        F, why, shortest = period_check(s, h * h)
        _require(
            why == 'exit' and F == len(ts) - 1, "why == 'exit' and F == len(ts) - 1"
        )
        cache = {}
        for j, t in enumerate(ts):
            r, branch = rank(t, lambda root: root.bit_length() ** 2, cache)
            _require(
                r == 100 * h * h + len(ts) - 1 - j and branch == 'exit',
                "r == 100 * h * h + len(ts) - 1 - j and branch == 'exit'",
            )
        rows.append(
            {
                'kind': name,
                'root': s,
                'root_bits': h,
                'root_period_cap': h * h,
                'observed_length': len(ts) - 1,
                'guard_credit': F,
                'guard_branch': why,
            }
        )
    growth_examples = []
    for j in (7, 31, 128, 512):
        s = 88 + 31104 * (1 << j)
        _require(history(s) == (s, 0, 0), 'history(s) == (s, 0, 0)')
        d, u = edge(s)
        _require(
            d == 8 and u == 167 + 59049 * (1 << j) and (edge(u) is None),
            'd == 8 and u == 167 + 59049 * (1 << j) and (edge(u) is None)',
        )
        h = s.bit_length()
        _require(
            period_check(s, h * h)[:2] == (1, 'exit'),
            "period_check(s, h * h)[:2] == (1, 'exit')",
        )
        cache = {}
        _require(
            rank(s, lambda root: root.bit_length() ** 2, cache)[0] == 100 * h * h + 1,
            'rank(s, lambda root: root.bit_length() ** 2, cache)[0] == 100 * h * h + 1',
        )
        _require(
            rank(u, lambda root: root.bit_length() ** 2, cache)[0] == 100 * h * h,
            'rank(u, lambda root: root.bit_length() ** 2, cache)[0] == 100 * h * h',
        )
        growth_examples.append({'j': j, 'root_bits': h, 'rank': 100 * h * h + 1})
    res = {
        'online_vs_template_checks': identity_checks,
        'negative_credit_edges': negative_checks,
        'min_negative_raw_drop': min_negative_drop,
        'ledger_collapse_checks': ledger_checks,
        'guarded_edges_small_caps': guarded_edges,
        'small_cap_branch_edges': branch_counts,
        'quadratic_guard_examples': rows,
        'quadratic_growth_examples': growth_examples,
        'standing': 'Exact finite tests; the floor on roots failing the quadratic period guard is open.',
    }
    (OUT / 'guarded_period.json').write_text(json.dumps(res, indent=2) + '\n')
    print(
        json.dumps(
            {
                **res,
                'quadratic_guard_examples': [
                    {k: v for k, v in r.items() if k != 'root'} for r in rows
                ],
            },
            indent=2,
        )
    )
    if checker.finish():
        raise ValueError('failed exact checks')
