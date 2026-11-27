"""Exact finite replays; no ordinary infinite occurrence is inferred."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from math import isqrt

BASE = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1] / 'assets'
sys.path.insert(0, str(BASE / 'L4887_bounded_lag_formal_carry_controls/evidence/util'))
from carry import replay, ordinary_source, complete_pair, T, require
import checks

def exact_feedback():
    table = checks.certificate()
    (a, c), fs, st = replay((1, 0), checks.ENTRY)
    for j in range(64):
        r = 5 if F(-c, 3 ** (-a)) >= 1000 + isqrt(j) else 6
        (a, c), ff, ss = replay((a, c), table[a, c % 512, r])
        fs += ff
        st += ss[1:]
    H = len(fs)
    G = [F(1)]
    for f in fs:
        G.append(G[-1] * F(3 if f == '1' else 1, 2))
    phi, mass = (F(0), F(0))
    end = 4 * F(st[-1][1], 3 ** max(-st[-1][0], 0)) + 2 * (F(3) ** st[-1][0] - 1)
    checked = 0
    for t in range(H - 1, -1, -1):
        ratio = F(2, 3 if fs[t] == '1' else 1)
        phi = ratio * (1 + phi)
        mass = ratio * (F(3) ** st[t + 1][0] - 1 + mass)
        D = 4 * F(st[t][1], 3 ** max(-st[t][0], 0)) + 2 * (F(3) ** st[t][0] - 1)
        require(mass == D - G[t] / G[H] * end, 'mass == D - G[t] / G[H] * end')
        if t >= 10:
            require(st[t][0] < 0, 'st[t][0] < 0')
            require(F(2, 3) * phi <= -mass <= phi, 'F(2, 3) * phi <= -mass <= phi')
            checked += 1
    return dict(blocks=64, letters=H, negative_tail_checks=checked, terminal_boundary_retained=True)

def finite_product(n):
    xs, ys, states, dx, dy = complete_pair(n)
    zero = [i for i, (a, c) in enumerate(states) if a == 0]
    rows = []
    G = [F(1)]
    for x in xs:
        G.append(G[-1] * F(3 if x & 1 else 1, 2))
    first = next((i for i in zero if states[i][1]), None)
    if first is None:
        return dict(n=n, no_nonzero_zero_lag_clock=True)
    start = F(states[first][1], 1) / G[first]
    prod = F(1)
    for i, j in zip(zero, zero[1:]):
        if i < first:
            continue
        ci, cj = (states[i][1], states[j][1])
        if ci == 0:
            break
        L, S = (j - i, sum((x & 1 for x in xs[i:j])))
        Sv, A = (0, F(0))
        for v in range(1, L + 1):
            Sv += xs[i + v - 1] & 1
            A += F(2 ** v, 3 ** Sv) * (F(3) ** states[i + v][0] - 1) / 4
        R = 3 ** S * A
        require(R.denominator == 1, 'R.denominator == 1')
        require(3 ** S * ci - 2 ** L * cj == R, '3 ** S * ci - 2 ** L * cj == R')
        rho = A / ci
        prod *= 1 - rho
        require(prod * start == F(cj, 1) / G[j], 'prod * start == F(cj, 1) / G[j]')
        if L > 1:
            rows.append(dict(t=i, end=j, L=L, S=S, c=ci, c_end=cj, R=str(R), rho=str(rho), factor=str(1 - rho)))
        if cj == 0:
            break
    return dict(n=n, first_zero=first, excursions=rows, final_product=str(prod), merge=bool(rows and rows[-1]['c_end'] == 0), negative_factors=sum((F(r['factor']) < 0 for r in rows)), large_inward=sum((0 < abs(F(r['factor'])) <= F(1, 2) for r in rows)))

def ordinary_extension():
    data = json.loads((OUT / 'one_sign_search.json').read_text())
    rows = [r for r in data['rows'] if 'e' in r]
    repair = json.loads((OUT / 'one_sign_repair.json').read_text())
    require(rows[-1]['end'] == repair['start'], "rows[-1]['end'] == repair['start']")
    rows.append(repair)
    word = data['entry']
    oldh = ordinary_source(word)
    price_rows = []
    G = F(3 ** replay((1, 0), word)[1].count('1'), 2 ** len(word))
    for row in rows:
        (aa, cc), ff, ss = replay(tuple(row['start']), row['e'])
        require([aa, cc] == row['end'] and ff == row['f'], "[aa, cc] == row['end'] and ff == row['f']")
        require(len(ff) == row['p'] + row['ell'], "len(ff) == row['p'] + row['ell']")
        require(ss[row['p']][0] == -1, "ss[row['p']][0] == -1")
        require(row['p'] <= F(row.get('prep_ratio', '5/4')) * row['ell'], "row['p'] <= F(row.get('prep_ratio', '5/4')) * row['ell']")
        require(all((-5 <= a <= -1 and c < 0 for a, c in ss)), 'all((-5 <= a <= -1 and c < 0 for a, c in ss))')
        require(row['e'].endswith('1' * row['ell']) and ff[0] == '0', "row['e'].endswith('1' * row['ell']) and ff[0] == '0'")
        require(not (aa == -5 and cc & 1), 'not (aa == -5 and cc & 1)')
        lam = F(3 ** ff.count('1'), 2 ** len(ff))
        require(lam == F(row['local_multiplier']), "lam == F(row['local_multiplier'])")
        C = F(-cc, 3 ** (-aa))
        require(C == F(row['C_end']), "C == F(row['C_end'])")
        require(C / lam < F(-row['start'][1], 3 ** (-row['start'][0])), "C / lam < F(-row['start'][1], 3 ** (-row['start'][0]))")
        local = 0
        for t in range(len(ff) - 1, -1, -1):
            local = local + 1 if ff[t] == '1' else 0
            require(3 * local - 2 * t <= 12, '3 * local - 2 * t <= 12')
        h = ordinary_source(word + row['e'])
        lift, rem = divmod(h - oldh, 2 ** len(word))
        require(rem == 0 and lift >= 0, 'rem == 0 and lift >= 0')
        G *= lam
        price_rows.append(dict(ell=row['ell'], prefix_length=len(word), lift=lift, full_normalized_C=str(F(row['C_end']) / G)))
        word += row['e']
        oldh = h
    fs = replay((1, 0), word)[1]
    ratio, low = (F(3, 2), F(3, 2))
    for f in fs:
        ratio *= F(3 if f == '1' else 1, 2)
        low = min(low, ratio)
    padding = 1
    while F(3, 2) ** padding * low < 1:
        padding += 1
    padded_prefix = '1' * padding + data['entry']
    padded_h = ordinary_source(padded_prefix)
    for row, price in zip(rows, price_rows):
        next_h = ordinary_source(padded_prefix + row['e'])
        padded_lift, rem = divmod(next_h - padded_h, 2 ** len(padded_prefix))
        require(rem == 0 and padded_lift >= 0, 'rem == 0 and padded_lift >= 0')
        price.update(padded_prefix_length=len(padded_prefix), padded_original_lift=padded_lift, ordinary_full_normalized_C=str(F(price['full_normalized_C']) / F(3, 2) ** padding))
        padded_prefix += row['e']
        padded_h = next_h
    whole = '1' * padding + word
    h = ordinary_source(whole)
    base_h = h
    for lift in range(3):
        candidate = base_h + lift * 2 ** len(whole)
        if (2 * candidate + 1) % 3 == 1:
            h = candidate
            break
    n = 2 * h + 1
    xs, ys, ss, dx, dy = complete_pair(n)
    for t, e in enumerate(whole):
        require(ys[t] & 1 == int(e), 'ys[t] & 1 == int(e)')
        require(xs[t] >= n, 'xs[t] >= n')
    cuts, t = ([], padding + len(data['entry']))
    for row in rows:
        cuts.append(dict(t=t, ell=row['ell'], D_X=dx[t], D_Y=dy[t]))
        t += len(row['e'])
    ans = dict(n=n, h=h, bits=n.bit_length(), padding=padding, bare_half_source=base_h, final_ternary_lift=lift, letters=len(whole), cuts=cuts, prices=price_rows, full_X_quiet=all((r['D_X'] <= 12 for r in cuts)), x_first_one=xs.index(1), y_first_one=ys.index(1), all_positive_lifts=all((r['lift'] > 0 for r in price_rows)), all_positive_padded_lifts=all((r['padded_original_lift'] > 0 for r in price_rows)))
    return ans

def ledger(n):
    xs, ys, st, dx, dy = complete_pair(n)
    runs = 0
    max_reward = 0
    for s, y in enumerate(ys):
        if not y & 1:
            continue
        d = (y + 1 & -(y + 1)).bit_length() - 1
        if s + d >= len(st):
            continue
        K = max((abs(a) for a, c in st[s:s + d + 1]))
        a, c = st[s]
        even = sum((1 - (x & 1) for x in xs[s:s + d]))
        require(even <= a + K <= 2 * K, 'even <= a + K <= 2 * K')
        shadow = F(c, 3 ** max(-a, 0)) - 1
        for j in range(d):
            require(shadow.numerator & 1 == xs[s + j] & 1, 'shadow.numerator & 1 == xs[s + j] & 1')
            shadow = (3 * shadow + 1) / 2 if shadow.numerator & 1 else shadow / 2
        j = 0
        while j < d:
            if not xs[s + j] & 1:
                j += 1
                continue
            end = j
            while end < d and xs[s + end] & 1:
                end += 1
            c0 = st[s + j][1]
            length = end - j
            require(c0 % 2 ** length == 0, 'c0 % 2 ** length == 0')
            if c0:
                require(abs(c0) >= 2 ** length, 'abs(c0) >= 2 ** length')
                require(st[s + end][1] == c0 * 3 ** length // 2 ** length, 'st[s + end][1] == c0 * 3 ** length // 2 ** length')
                require(abs(st[s + end][1]) >= 3 ** length, 'abs(st[s + end][1]) >= 3 ** length')
            j = end
        for tau in {s, max(0, s - 10), s // 2}:
            M = dx[tau]
            excess = 3 * d - 2 * (s - tau) - M
            if excess > 0:
                stop = (excess + 4) // 5
                require(all((st[s + j][1] for j in range(stop))), 'all((st[s + j][1] for j in range(stop)))')
                require(c, 'c')
                vv = (abs(c) & -abs(c)).bit_length() - 1
                require(vv == (xs[s] + 1 & -(xs[s] + 1)).bit_length() - 1, 'vv == (xs[s] + 1 & -(xs[s] + 1)).bit_length() - 1')
                require(3 * (d - vv) >= excess, '3 * (d - vv) >= excess')
                max_reward = max(max_reward, excess)
        length = next((j for j in range(d) if st[s + j][1] == 0), d)
        if length:
            r = sum((1 - (v & 1) for v in xs[s:s + length]))
            A = abs(c) + 3 ** K
            den = 2 ** (r + 1) - 1
            if den < length + 1:
                require((2 * A) ** den >= 2 ** (length + 1), '(2 * A) ** den >= 2 ** (length + 1)')
        runs += 1
    return dict(n=n, run_checks=runs, max_tested_excess=max_reward)

def actual_continuation(ordinary):
    x, y, st, dx, dy = complete_pair(ordinary['n'])
    t = ordinary['letters']
    depth = lambda z: (z + 1 & -(z + 1)).bit_length() - 1
    ans = dict(n_mod_3=ordinary['n'] % 3, next_cut=t, next_state=st[t], next_D_X=dx[t], next_D_Y=dy[t], first_X_below_n=next((i for i, z in enumerate(x) if z < ordinary['n']), None), first_nonnegative_lag_after_entry=next((i for i in range(61, len(st)) if st[i][0] >= 0), None), next_26_candidates=[p for p in range(36) if st[t + p][0] == -1 and depth(y[t + p]) >= 26], max_next_Y_depth=max((depth(z) for z in y[t:t + 36])))
    require(replay((1, 0), checks.ENTRY)[1].count('1') == 43, "replay((1, 0), checks.ENTRY)[1].count('1') == 43")
    ans['entry_C_over_G'] = str(F(2563, 3) / (F(3 ** 43, 2 ** 60) * F(3, 2) ** ordinary['padding']))
    ans['last_C_over_G'] = ordinary['prices'][-1]['ordinary_full_normalized_C']
    ans['normalized_ratio'] = str(F(ans['last_C_over_G']) / F(ans['entry_C_over_G']))
    return ans

def native_controls():
    for z in (5, 7, 10):
        plus, minus = (F(z), F(z))
        for j in range(1, 20):
            plus = (2 * plus - 1) / 3
            minus = (2 * minus + 1) / 3
            require(plus == -1 + F(2, 3) ** j * (z + 1), 'plus == -1 + F(2, 3) ** j * (z + 1)')
            require(minus == 1 + F(2, 3) ** j * (z - 1) and minus > 0, 'minus == 1 + F(2, 3) ** j * (z - 1) and minus > 0')
        require(plus < 0, 'plus < 0')
    for m, b in ((3, 1), (3, -1), (5, 1)):
        for z in range(1, 100):
            f = z & 1
            zz = (m * z + b) // 2 if f else z // 2
            require(F(zz) + F(b, m - 1) == F(m ** f, 2) * (F(z) + F(b, m - 1)) + F(b, 2 * (m - 1)), 'F(zz) + F(b, m - 1) == F(m ** f, 2) * (F(z) + F(b, m - 1)) + F(b, 2 * (m - 1))')
    v = 1
    q = []
    for _ in range(5):
        q.append(v)
        v = (5 * v + 1) // 2 if v & 1 else v // 2
    require(q == [1, 3, 8, 4, 2] and v == 1, 'q == [1, 3, 8, 4, 2] and v == 1')
    return dict(signed_inverse='passed', native_half_unit='passed', quinary_cycle=q, quinary_cycle_multiplier='25/32')

def run(ordinary):
    old = json.loads((BASE / 'L4893_signed_lag_mass_decomposition/evidence/assets/repair_checks.json').read_text())['ordinary']
    ns = [27, 23547, 17023, old['n'], ordinary['n']]
    end, forced, _ = replay((0, 3), '011')
    require(end == (0, 3) and forced == '101', 'periodic carry cycle')
    end, forced, _ = replay((0, 3), '01')
    require(end == (0, 2) and forced == '10', 'nontrivial excursion')
    rho = F(3 * 3 - 4 * 2, 3 * 3)
    require(rho == F(1, 9) and 1 - rho > F(1, 2), 'product counterexample')
    return dict(products=[finite_product(n) for n in ns],
                ledgers=[ledger(n) for n in ns], native_controls=native_controls(),
                feedback=exact_feedback(), cycle_counterexample=dict(
                    start=[0, 3], e='011', f='101', excursion_e='01',
                    excursion_f='10', rho=str(rho), factor=str(1-rho),
                    full_multiplier='9/8'))
