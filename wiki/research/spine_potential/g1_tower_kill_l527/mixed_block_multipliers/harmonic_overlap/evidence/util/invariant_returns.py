"""One-source recursive corrections through consecutive deep complete returns.

Every retained boundary density is a function of (s,u**a). This removes
the first root-fibre covariance exactly, including the literal old channel.
The construction is recursive, with no resetting of its inherited weight.
Full prices are independent-phase diagnostics, not Haar bounds.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from arithmetic_tests import nontrivial_quadruples, orbit, require, through_repeat, v2
from artifacts import artifact_path
from harmonic_weights import np, optimize, sample
from log_coboundaries import fit, full_price, log_features


def fixture(stages=9):
    tape, anchors = [], []
    for j in range(stages):
        d = 8 + 4 * j
        anchors.append((len(tape), d))
        tape += [1] * d + [0]
    length, odd, residue = len(tape), 0, 0
    modulus = 1 << length
    for t, bit in enumerate(tape):
        if bit:
            odd += 1
            residue -= (1 << t) * pow(3, -odd, modulus)
    n = residue % modulus or modulus
    xs = orbit(n, length + 1)
    require([x % 2 for x in xs[:-1]] == tape, 'one fixed finite positive realizer')
    for t, d in anchors:
        require(v2(xs[t] + 1) == d, 'literal anchor depth')
    completed, preperiod, period = through_repeat(n, limit=100000)
    depths = [v2(x + 1) for x in completed]
    suffix, largest = {}, -(10**100)
    for t in range(len(completed) - 1, -1, -1):
        largest = max(largest, 3 * depths[t] - 2 * t)
        suffix[t] = largest
    result = dict(
        n=str(n),
        source_bits=n.bit_length(),
        stages=stages,
        prescribed_length=length,
        preperiod=preperiod,
        period=period,
        anchors=[],
        warning='One convergent ordinary source; no infinite H1 claim.',
    )
    for t, d in anchors:
        pd = suffix[t] == 3 * d - 2 * t
        require(
            pd,
            'anchor globally present-dominated after checking the entire eventual orbit',
        )
        result['anchors'].append(
            dict(time=t, depth=d, globally_pd=pd, state=str(xs[t]))
        )
    return n, [t + 1 for t, _ in anchors], result


def run():
    n, cuts, metadata = fixture()
    width, train_count, validation_count = 8, 32, 64
    grid = 1 << max(10, (16 * cuts[-1]).bit_length())
    old_t = np.ones(train_count * grid)
    old = np.ones(validation_count * grid)
    N, old_V = cuts[0], np.full(validation_count * grid, 2.0)
    rows = []
    print('Fixed source:', metadata, flush=True)
    for M in cuts[1:]:
        Vt, Wt, labels, _ = sample(n, M, 3, 1, width + 2, train_count, 1907, grid)
        V, W, _, _ = sample(n, M, 3, 1, width + 2, validation_count, 3001, grid)
        keep = list(range(1, width + 1)) + list(range(width + 2, width + 5))
        Wt, W = Wt[keep], W[keep]
        labels = [labels[j] for j in keep]
        Wt = np.concatenate([Wt, (1 / old_t)[None, :]])
        W = np.concatenate([W, (1 / old)[None, :]])
        q, harmonic_fit = optimize(Vt.reshape(-1), Wt)
        pi = q / q.sum()
        Ht, H = pi @ (1 / Wt), pi @ (1 / W)
        Ft, feature_labels = log_features(
            n, N, M, 3, 1, width + 1, train_count, 1907, grid, True
        )
        F, _ = log_features(
            n, N, M, 3, 1, width + 1, validation_count, 3001, grid, True
        )
        feature_keep = [
            j
            for j, label in enumerate(feature_labels)
            if int(label.rsplit('_', 1)[1]) >= 1
        ]
        Ft, F = Ft[feature_keep], F[feature_keep]
        feature_labels = [feature_labels[j] for j in feature_keep]
        theta, info = fit(np.log(Vt.reshape(-1) * Ht), Ft)
        log_new_t = np.log(Ht) + theta @ Ft
        log_new = np.log(H) + theta @ F
        # One common scalar keeps both arrays well scaled. A scalar has
        # no effect on any complete price or on root invariance.
        scale = float(np.median(log_new_t))
        new_t, new = np.exp(log_new_t - scale), np.exp(log_new - scale)
        old_price = full_price(old_V, old)['price']
        forced = full_price(V.reshape(-1), old)['price']
        harmonic = full_price(V.reshape(-1), H)['price']
        new_price = full_price(V.reshape(-1), new)['price']
        row = dict(
            N=N,
            M=M,
            old_price=old_price,
            forced_price=forced,
            harmonic_price=harmonic,
            new_price=new_price,
            sampled_M=float(np.mean(np.log(V))),
            forcing=forced - old_price,
            saving=forced - new_price,
            unpaid=new_price - old_price,
            weights=pi.tolist(),
            labels=labels + ['literal_old_channel'],
            harmonic_fit=harmonic_fit,
            feature_labels=feature_labels,
            tilt_fit=info,
            scalar_log_shift=scale,
            sample_log_mean_defect=float(theta @ np.mean(F, axis=1)),
        )
        extra = nontrivial_quadruples(orbit(n, M))
        row['exact_nontrivial_quadruples'] = extra
        row['exact_fourth_moment'] = 2 * M * M - M + extra
        require(extra == 0, 'retained fixed-source cuts have exact pair-Sidon graphs')
        require(
            abs(row['forcing'] - row['saving'] - row['unpaid']) < 1e-12,
            'complete finite-sample old-weight accounting',
        )
        rows.append(row)
        print(
            N,
            '->',
            M,
            'old',
            old_price,
            'forced',
            forced,
            'new',
            new_price,
            'M',
            row['sampled_M'],
            'unpaid',
            row['unpaid'],
            flush=True,
        )
        old_t, old, old_V, N = new_t, new, V.reshape(-1), M
    result = dict(
        fixture=metadata,
        time_grid=grid,
        train_phases=train_count,
        validation_phases=validation_count,
        rows=rows,
        cumulative_increment=sum(row['unpaid'] for row in rows),
    )
    require(20**10 > 4**19, 'M_10 >= (10/19) log(20) > log(4)')
    result['exact_first_return_certificate'] = dict(
        N=10,
        second_moment=10,
        fourth_moment=190,
        mass_lower_bound='(10/19) log(20) > log(4)',
        initial_mass='log(2)',
        conclusion='Every normalized correction pays more than log(2) above the N=1 optimum.',
    )
    require(
        abs(result['cumulative_increment'] - rows[-1]['new_price'] + math.log(2))
        < 1e-10,
        'literal entire-chain price telescoping',
    )
    artifact_path(Path(__file__).stem + '.json').write_text(
        json.dumps(result, indent=2) + '\n'
    )
    print('Recursive invariant-weight test complete; no cofinal estimate.', flush=True)


if __name__ == '__main__':
    run()
