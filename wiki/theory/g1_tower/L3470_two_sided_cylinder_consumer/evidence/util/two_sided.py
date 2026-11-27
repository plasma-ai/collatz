import sys
from pathlib import Path

AREA = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(AREA / 'L3469_pd_reciprocal_mass/evidence/util'))

from tools import Checker

CHECKER = Checker(quiet=True)


def ck(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


"""First test of the two-sided cylinder repair, using actual finite orbits."""
import json
from fractions import Fraction as F
from pathlib import Path
from exit_count import affine

HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(exist_ok=True)


def v2(n):
    return (n & -n).bit_length() - 1


def orbit(n):
    xs = []
    seen = {}
    while n not in seen:
        seen[n] = len(xs)
        xs.append(n)
        n = (3 * n + 1) // 2 if n % 2 else n // 2
        ck(len(xs) < 10000, 'len(xs) < 10000')
    end = len(xs)
    xs.extend(xs[seen[n] :])
    return (xs, end)


def best_window(xs, t, lo, hi, marked):
    """Minimum cylinder overshoot among windows carrying 2/5 marked mass."""
    best = None
    odd = [0]
    marks = [0]
    for i, x in enumerate(xs):
        odd.append(odd[-1] + x % 2)
        marks.append(marks[-1] + int(i in marked))
    target = xs[t] + 1
    for left in range(lo, t + 1):
        past = 3 ** (odd[t] - odd[left])
        for right in range(t, hi + 1):
            ell = right - left
            if not ell or 5 * (marks[right] - marks[left]) < 2 * ell:
                continue
            modulus = past * 2 ** (right - t)
            if modulus < target:
                continue
            item = (F(modulus, target), left, right, modulus)
            if best is None or item < best:
                best = item
    return best


def main():
    ck(
        F(65, 64) ** 5 * F(16, 27) < F(15, 16) ** 5,
        'F(65, 64) ** 5 * F(16, 27) < F(15, 16) ** 5',
    )
    allocations = 0
    for ell in range(1, 41):
        for past in range(ell + 1):
            future = ell - past
            for fp in range(past + 1):
                for ff in range(future + 1):
                    if 5 * (fp + ff) < 2 * ell:
                        continue
                    weight = F(4, 3) ** past / (4**fp * 2**ff)
                    ck(weight**5 <= F(16, 27) ** ell, 'weight ** 5 <= F(16, 27) ** ell')
                    allocations += 1
    rows = []
    for seed in [27, 703, 871, 6171]:
        xs, end = orbit(seed)
        score = [3 * v2(x + 1) - 2 * t for t, x in enumerate(xs)]
        maxima = [0] * len(xs)
        future = -(10**9)
        for t in range(len(xs) - 1, -1, -1):
            future = max(future, score[t])
            maxima[t] = future
        anchors = [
            t
            for t in range(end)
            if xs[t] % 2 and (t == 0 or xs[t - 1] % 2 == 0) and (score[t] == maxima[t])
        ]
        eligible = []
        short_frame_failures = []
        for left, right in zip(anchors, anchors[1:]):
            d0, d1 = (v2(xs[left] + 1), v2(xs[right] + 1))
            gap = right - left - d0
            if min(d0, d1) < 2 or 3 * d1 - 2 * gap <= 0:
                continue
            marked = set(range(left, left + d0)) | set(range(right, right + d1))
            for t in range(left + d0, right):
                best = best_window(xs, t, left, right + d1, marked)
                if best is None:
                    short_frame_failures.append(
                        dict(
                            t=t,
                            value=xs[t],
                            left_anchor=left,
                            right_anchor=right,
                            depths=[d0, d1],
                        )
                    )
                    continue
                lp, rp = (best[1], best[2])
                past_word = tuple((x % 2 for x in xs[lp:t]))
                future_word = tuple((x % 2 for x in xs[t:rp]))
                mod3, cp = affine(past_word)
                mf, cf = affine(future_word)
                mod2 = 2 ** len(future_word)
                residue3 = (
                    cp * pow(2 ** len(past_word), -1, mod3) % mod3 if mod3 > 1 else 0
                )
                residue2 = -cf * pow(mf, -1, mod2) % mod2 if mod2 > 1 else 0
                ck(
                    xs[t] % mod3 == residue3 and xs[t] % mod2 == residue2,
                    'xs[t] % mod3 == residue3 and xs[t] % mod2 == residue2',
                )
                crt = (
                    residue2
                    + mod2 * ((residue3 - residue2) * pow(mod2, -1, mod3) % mod3)
                    if mod3 > 1
                    else residue2
                )
                ck(
                    mod2 * mod3 == best[3] and crt == xs[t],
                    'mod2 * mod3 == best[3] and crt == xs[t]',
                )
                eligible.append(
                    dict(
                        seed=seed,
                        t=t,
                        value=xs[t],
                        left_anchor=left,
                        right_anchor=right,
                        depths=[d0, d1],
                        gap=gap,
                        clearance=3 * d1 - 2 * gap,
                        overshoot=[best[0].numerator, best[0].denominator],
                        best_window=[best[1], best[2]],
                        modulus=best[3],
                    )
                )
        if eligible:
            worst = max(eligible, key=lambda r: F(*r['overshoot']))
            worst['tested_windows'] = len(eligible)
            worst['two_anchor_frames_too_short'] = short_frame_failures
            rows.append(worst)
            print(
                'seed',
                seed,
                'worst two-anchor overshoot',
                float(F(*worst['overshoot'])),
                'value',
                worst['value'],
                'depths',
                worst['depths'],
                flush=True,
            )
    ck(rows, 'rows')
    ck(allocations == 87462, 'complete declared allocation domain')
    ck(
        [row['tested_windows'] for row in rows] == [7, 5, 14, 13],
        'declared finite-context coverage',
    )
    ck(
        [row['overshoot'] for row in rows]
        == [[16, 13], [128, 99], [1024, 675], [16, 13]],
        'exact worst finite overshoots',
    )
    result = dict(
        exact_weight_allocations=allocations,
        worst_per_seed=rows,
        limitation='Finite actual contexts only; no H1 orbit or cofinal covering bound asserted.',
    )
    (HERE / 'two_sided.json').write_text(json.dumps(result, indent=2) + '\n')
    print('Weighted allocation cases:', allocations)
