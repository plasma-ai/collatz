"""Finite positive budgets for the full signed source-correction debt.

The cut inequality is M_N <= log(4) sum_{r<J} Lambda_N,r + N*4^(-J).
Every Lambda is an exact rational variational cost from the original graph.
Sampling and quadrature decide no inequality here.
"""

from phase_guard import require
from pathlib import Path
from fractions import Fraction
import importlib.util
from flint import arb, ctx, fmpq
from phase_filters import trial
from phase_orbits import orbit, complete, full_pd
from phase_moments import moment_gap
from phase_quadrature import quadrature

ctx.prec = 192
ctx.threads = 1


def run_budget(xs, starts):
    N = len(xs)
    J = max(1, (N - 1).bit_length())
    rows = []
    total = Fraction(0)
    C = Fraction(0)
    for r in range(J):
        lam = Fraction(1, 4**r)
        L = min(N - 1, max(N.bit_length(), 1 << r))
        v = trial(xs, lam, L, starts, 'mixed')
        cost = Fraction(v['loss_upper'])
        const = Fraction(N * lam, 1 + N * lam)
        if const < cost:
            cost = const
            v['constant_trial_selected'] = True
        v['certified_cost'] = str(cost)
        v['scale_index'] = r
        total += cost
        C = max(C, cost * (1 << r))
        rows.append(v)
    remainder = Fraction(N, 4**J)
    C = max(C, Fraction(N, 1 << J))
    ub = arb(4).log() * arb(fmpq(total.numerator, total.denominator)) + arb(
        fmpq(remainder.numerator, remainder.denominator)
    )
    return dict(
        J=J,
        rows=rows,
        sum_cost=str(total),
        tail_bound=str(remainder),
        mass_upper=str(ub),
        mass_upper_approx=float(ub),
        finite_scale_constant_upper=str(C),
        finite_scale_constant_approx=float(C),
    )


def check_word_lags(xs, a=3):
    if len(set(xs)) != len(xs):
        return dict(distinct=False)
    out = []
    for h in range(1, min(10, len(xs))):
        buckets = {}
        for t in range(len(xs) - h):
            delta = xs[t + h] - xs[t]
            word = tuple((x % 2 for x in xs[t : t + h]))
            require(
                word not in buckets.setdefault(delta, set()),
                'word not in buckets.setdefault(delta, set())',
            )
            buckets[delta].add(word)
        maximum = max(map(len, buckets.values()), default=0)
        energy = sum((len(v) ** 2 for v in buckets.values()))
        require(
            maximum <= 2**h and energy <= 2**h * (len(xs) - h),
            'maximum <= 2 ** h and energy <= 2 ** h * (len(xs) - h)',
        )
        out.append(
            dict(
                lag=h,
                max_multiplicity=maximum,
                energy=energy,
                bound=2**h * (len(xs) - h),
            )
        )
    return dict(distinct=True, rows=out)


def run():
    configs = [
        ('one', 1, 3, 1),
        ('source16', 16, 3, 1),
        ('source18', 18, 3, 1),
        ('source27', 27, 3, 1),
        ('n_j', (4**8 - 1) // 3, 3, 1),
        ('power', 2**14, 3, 1),
        ('signed_cycle', 5, 3, -1),
        ('quinary_cycle', 13, 5, 1),
        ('quinary_finite', 7, 5, 1),
    ]
    controls = []
    periods = []
    lags = []
    for name, n, a, c in configs:
        if name == 'quinary_finite':
            basin = K = p = None
        else:
            basin, K, p = complete(n, a, c)
            periods.append(
                dict(
                    name=name,
                    n=n,
                    preperiod=K,
                    period=p,
                    uniform_candidate_constant=K + 2 * p + 1,
                )
            )
        for N in [16, 64, 70, 256] if name == 'source27' else [16, 64, 256]:
            xs = orbit(n, N, a, c)
            nxt = orbit(n, N + 1, a, c)
            require(
                all(
                    (
                        nxt[t + 1]
                        == (nxt[t] // 2 if nxt[t] % 2 == 0 else (a * nxt[t] + c) // 2)
                        for t in range(N)
                    )
                ),
                'all((nxt[t + 1] == (nxt[t] // 2 if nxt[t] % 2 == 0 else (a * nxt[t] + c) // 2) for t in range(N)))',
            )
            if basin is None:
                starts = list(range(N))
                scope = 'finite orbit; all starts, no full-pd assertion'
            else:
                long = orbit(n, max(N + 2, len(basin)), a, c)
                starts = full_pd(long, K, p, V=6)
                scope = 'full-pd depth at most 6'
            controls.append((name, N, xs, starts, scope, nxt[-1]))
            if name in ['source27', 'quinary_finite'] and N in [70, 256]:
                lags.append(dict(name=name, N=N, check=check_word_lags(xs, a)))
    fp = Path(__file__).resolve().parents[3] / 'evidence/util/source_mass_controls.py'
    spec = importlib.util.spec_from_file_location('window_budget_controls', fp)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    bits = sum([mod.stage(j, 'L4901_k1')['word'] for j in range(6)], [])
    for N in [16, 64, 256]:
        for name, xs in [
            ('quadratic', [4 * (t + 5) ** 2 + 1 for t in range(N)]),
            ('doubling', [2**t for t in range(N)]),
            ('formal_marking', [2 - b for b in bits[:N]]),
        ]:
            controls.append(
                (name, N, xs, list(range(N)), 'all starts; not an original orbit', None)
            )
    out = dict(periodic_controls=periods, lag_tests=lags, cuts=[])
    for name, N, xs, starts, scope, terminal in controls:
        require(len(xs) == N, 'every named control has exactly its declared prefix length')
        budget = run_budget(xs, starts)
        out['cuts'].append(
            dict(
                name=name, N=N, states=xs, scope=scope, terminal=terminal, budget=budget
            )
        )
    windows = []
    for name, n in [('one', 1), ('source16', 16), ('source27', 27)]:
        xs = orbit(n, 4)
        vals = [dict(r=0, actual=1)] + [moment_gap(xs, r) for r in range(1, 17)]
        mu = [fmpq(v['actual'], 4 ** v['r']) for v in vals]
        lo = quadrature(mu, 8, 4, 1)
        hi = quadrature(mu, 8, 4, 0)
        rows = []
        for c in out['cuts']:
            if c['name'] == name:
                upper = arb(c['budget']['mass_upper']) - lo
                rows.append(dict(B=c['N'], combined_debt_upper=str(upper)))
        windows.append(
            dict(name=name, A=4, mass_lower=str(lo), mass_upper=str(hi), windows=rows)
        )
    out['complete_window_bounds'] = windows
    return out
