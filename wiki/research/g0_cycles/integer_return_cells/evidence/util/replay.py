"""Exact arithmetic checks for complete return cells; author evidence."""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path
from random import Random

from .cells import canonical, test_word
from .checks import require
from .core import core, general_control
from .exact import middle_residue, orbit
from .fast import source
from .joint import solve
from .language import log_interval


def main():
    witnesses = json.loads(
        (Path(__file__).resolve().parents[1] / 'assets' / 'words.json').read_text()
    )
    ln2_lo, ln2_hi = log_interval(F(2))
    ln3_lo, ln3_hi = log_interval(F(3))
    for kk, aa in [(5, 8), (17, 27), (41, 65), (306, 485), (15601, 24727)]:
        require(aa * ln2_lo - kk * ln3_hi > 0, 'aa * ln2_lo - kk * ln3_hi > 0')
        require(
            aa * ln2_hi - kk * ln3_lo < ln2_lo / kk,
            'aa * ln2_hi - kk * ln3_lo < ln2_lo / kk',
        )
    w41 = witnesses['rank_separation']
    cell = test_word(w41, 4)
    require(
        cell['individual_pass'] and (not cell['greedy_pass']),
        "cell['individual_pass'] and (not cell['greedy_pass'])",
    )
    require(
        cell['counts'][7] == 7 and cell['capacities'][7] == 12,
        "cell['counts'][7] == 7 and cell['capacities'][7] == 12",
    )
    w17 = witnesses['joint_separation']
    require(test_word(w17, 2)['greedy_pass'], "test_word(w17, 2)['greedy_pass']")
    one, two = (solve(w17, 1), solve(w17, 2))
    require(
        one['pass'] is True and one['values'] != one['last_predecessor_values'],
        "one['pass'] is True and one['values'] != one['last_predecessor_values']",
    )
    require(
        two['pass'] is False and two['failed_value'] == 628 and (two['upper'] == 602),
        "two['pass'] is False and two['failed_value'] == 628 and (two['upper'] == 602)",
    )
    w, xs, ls, order, c = canonical(w17)
    require(c == F(2036307121, 5077565), 'c == F(2036307121, 5077565)')
    k, a = (len(w), sum(w))
    actual = [x * 2**l for x, l in zip(xs, ls)]

    def back(v):
        return [
            (2 ** ((j + 1) * a // k - j * a // k) * v[(j + 1) % k] - 2 ** ls[j]) / 3
            for j in range(k)
        ]

    v = list(map(F, one['values']))
    start = v.copy()
    for _ in range(k):
        v = back(v)
    require(
        all(
            (
                v[j] == actual[j] + F(2**a, 3**k) * (start[j] - actual[j])
                for j in range(k)
            )
        ),
        'all((v[j] == actual[j] + F(2 ** a, 3 ** k) * (start[j] - actual[j]) for j in range(k)))',
    )
    rng = Random(1193207)
    wide_checks = 0
    for kk, aa in [(8, 13), (12, 20), (30, 48), (77, 123)]:
        for _ in range(10):
            cuts = [0] + sorted(rng.sample(range(1, aa), kk - 1)) + [aa]
            ww = [y - x for x, y in zip(cuts, cuts[1:])]
            for r in [0, 1, 3, 9]:
                general_control(3, 1, ww, r)
                wide_checks += 1
    controls = []
    for b, e, ww in [
        (3, -1, [1, 2]),
        (3, -1, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, [1, 1, 5]),
        (5, 1, [1, 3, 3]),
    ]:
        for r in [0, 1, 2, 5]:
            general_control(b, e, ww, r)
        kk, aa = (len(ww), sum(ww))
        pref = 0
        disc = []
        for j, q in enumerate(ww):
            disc.append(kk * pref - j * aa)
            pref += q
        at = min(range(kk), key=disc.__getitem__)
        ww = ww[at:] + ww[:at]
        xx, _, _ = orbit(ww, b, e)
        pref = 0
        ll = []
        for j, q in enumerate(ww):
            ll.append(pref - j * aa // kk)
            pref += q
        cc = [int(x) * 2**l for x, l in zip(xx, ll)]
        oo = sorted(range(kk), key=lambda j: j * aa % kk)
        anchor = cc[0]
        require(
            [cc[j] for j in oo] == sorted(cc) and max(cc) < 2 * anchor,
            '[cc[j] for j in oo] == sorted(cc) and max(cc) < 2 * anchor',
        )
        for ell in range(1, 21):
            last = anchor - 1
            for j in oo:
                past = [ww[(j + t) % kk] for t in range(-ell, 0)]
                rr, mm = middle_residue(past, [], b, e)
                rr *= 2 ** ll[j]
                mm *= 2 ** ll[j]
                require((cc[j] - rr) % mm == 0, '(cc[j] - rr) % mm == 0')
                last = rr + mm * ((last + 1 - rr + mm - 1) // mm)
            require(last < 2 * anchor, 'last < 2 * anchor')
            require(
                all(
                    (
                        2 ** ((j + 1) * aa // kk - j * aa // kk) * cc[(j + 1) % kk]
                        - e * 2 ** ll[j]
                        == b * cc[j]
                        for j in range(kk)
                    )
                ),
                'all((2 ** ((j + 1) * aa // kk - j * aa // kk) * cc[(j + 1) % kk] - e * 2 ** ll[j] == b * cc[j] for j in range(kk)))',
            )
        controls.append([b, e, list(map(int, xx)), cc])
    small = core([180] + [1] * 305)
    require(
        (small['range'], small['r'], small['kept'], small['candidate'])
        == (179, 19, 34, 978),
        "(small['range'], small['r'], small['kept'], small['candidate']) == (179, 19, 34, 978)",
    )
    require(
        not small['candidate_admitted'] and small['tail_positive'],
        "not small['candidate_admitted'] and small['tail_positive']",
    )
    deep = core([9127] + [1] * 15600)
    require(
        (deep['range'], deep['r'], deep['kept'], deep['candidate'])
        == (9126, 31, 54, 54961),
        "(deep['range'], deep['r'], deep['kept'], deep['candidate']) == (9126, 31, 54, 54961)",
    )
    require(
        deep['candidate_admitted']
        and deep['tail_positive']
        and (not deep['residue_pass']),
        "deep['candidate_admitted'] and deep['tail_positive'] and (not deep['residue_pass'])",
    )
    require(
        (deep['length'], deep['residue'], deep['modulus']) == (9, 22193, 39366),
        "(deep['length'], deep['residue'], deep['modulus']) == (9, 22193, 39366)",
    )
    require(54961 % 39366 == 15595, '54961 % 39366 == 15595')
    anchor_gaps = []
    for kk, aa, expected in [
        (41, 65, (4, 39)),
        (306, 485, (6, 304)),
        (15601, 24727, (9, 15601)),
    ]:
        ww, nn, dd, ll, oo, cc = source([aa - kk + 1] + [1] * (kk - 1))
        rr = max(ll)
        ell = 0
        pp = 1
        while 2 * pp * dd * 2**rr < cc:
            ell += 1
            pp *= 3
        anchors = [j for j, l in enumerate(ll) if 2 ** (l + 1) * pp * dd >= cc]
        gg = max((y - x for x, y in zip(anchors, anchors[1:] + [anchors[0] + kk])))
        require(
            ll == [0] + [rr - j * rr // kk for j in range(1, kk)],
            'll == [0] + [rr - j * rr // kk for j in range(1, kk)]',
        )
        require((ell, gg) == expected, '(ell, gg) == expected')
        anchor_gaps.append([kk, ell, anchors, gg])
    return json.loads(
        json.dumps(
            {
                'all_five_rank_regimes_certified': True,
                'rank_capacity_separation': True,
                'joint_cut_separation': True,
                'finite_cut_nonclosure': True,
                'K_step_operator_identity': True,
                'general_tail_checks': wide_checks,
                'controls': controls,
                'raw_anchor_gaps': anchor_gaps,
                'deep_core': [
                    deep[k]
                    for k in ('K', 'A', 'range', 'r', 'kept', 'omitted', 'candidate')
                ],
            }
        )
    )
