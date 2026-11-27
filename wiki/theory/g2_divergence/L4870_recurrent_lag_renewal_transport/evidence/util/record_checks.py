"""Exact finite evidence helpers; domains and limitations are on the owning page."""
from fractions import Fraction
from fractions import Fraction as F
from pathlib import Path
import itertools
import random
import runpy


def need(condition, message):
    if not condition:
        raise ValueError(message)

def T(z, multiplier=3):
    if isinstance(z, Fraction):
        odd = z.numerator & 1
    else:
        odd = z & 1
    return (multiplier * z + 1) / 2 if odd and isinstance(z, Fraction) else (multiplier * z + 1) // 2 if odd else z / 2 if isinstance(z, Fraction) else z // 2

def parity(z):
    return z.numerator & 1 if isinstance(z, Fraction) else z & 1

def carry(w):
    C, s = (0, 0)
    for j, e in enumerate(w):
        if e:
            C = 3 * C + 2 ** j
            s += 1
    return (C, s)

def ballot(n, limit=2000, multiplier=3):
    x, y, a = (n, n - 1, 0)
    u, v = ([], [])
    floor = True
    for L in range(1, limit + 1):
        ex, ey = (parity(x), parity(y))
        u.append(ex)
        v.append(ey)
        x, y = (T(x, multiplier), T(y, multiplier))
        floor &= x >= n
        a += ex - ey
        if a == 0:
            return dict(n=n, L=L, x=x, y=y, D=y - x, u=u, v=v, floor=floor)
    return None

def root_check(row):
    n, L, x, y, D = (row[k] for k in ('n', 'L', 'x', 'y', 'D'))
    C, s = carry(row['u'])
    need(C % 3 and (C + 3 ** s) % 2 == 0, 'Exact obligation: C % 3 and (C + 3 ** s) % 2 == 0')
    P = (C + 3 ** s) // 2
    z = Fraction(-P, 3 ** s)
    need(z < 0 and z.denominator == 3 ** s, 'Exact obligation: z < 0 and z.denominator == 3 ** s')
    source = z
    j = 0
    for e in row['v'][1:]:
        need(parity(z) == e, 'Exact obligation: parity(z) == e')
        need(z.denominator == 3 ** (s - j), 'Exact obligation: z.denominator == 3 ** (s - j)')
        z = T(z)
        j += e
        if j < s:
            need(z.denominator > 1, 'Exact obligation: z.denominator > 1')
    need(j == s and z == D and (z.denominator == 1), 'Exact obligation: j == s and z == D and (z.denominator == 1)')
    need(row['v'][-1] == 1 and row['u'][-1] == 0, "Exact obligation: row['v'][-1] == 1 and row['u'][-1] == 0")
    need(2 ** L * D == carry(row['v'])[0] - C - 3 ** s, "Exact obligation: 2 ** L * D == carry(row['v'])[0] - C - 3 ** s")
    if D > 0:
        need((D + 1) * 2 ** s < 3 ** s, 'Exact obligation: (D + 1) * 2 ** s < 3 ** s')
    return dict(n=n, L=L, s=s, D=D, root=str(source))

def complete_pair(n):
    x, y, a = (T(n), (n - 1) // 2, 1)
    seen = {}
    rows = []
    ey_count = 0
    for t in range(3000):
        key = (x, y, a)
        if key in seen:
            start = seen[key]
            period = t - start
            base = list(rows)
            for _ in range(2 * period):
                rows.append(dict(t=t, x=x, y=y, a=a, D=y - x, ey=ey_count))
                ex, ey = (x & 1, y & 1)
                ey_count += 1 - ey
                a += ex - ey
                x, y = (T(x), T(y))
                t += 1
            return (rows, start, period)
        seen[key] = t
        rows.append(dict(t=t, x=x, y=y, a=a, D=y - x, ey=ey_count))
        ex, ey = (x & 1, y & 1)
        ey_count += 1 - ey
        a += ex - ey
        x, y = (T(x), T(y))
    raise AssertionError(('incomplete ordinary pair', n))

def is_record(old, new):
    dt = new['t'] - old['t']
    return abs(new['D']) * 2 ** dt < abs(old['D']) * 3 ** dt

def v2(z):
    return (z & -z).bit_length() - 1

def record_checks():
    intervals = full = mergers = equal_lag_checks = bounded_gap_checks = 0
    samples = []
    largest_gap = (0, None)
    for n in list(range(3, 4096, 4)) + [23547, 31435423]:
        rows, cstart, period = complete_pair(n)
        last = {}
        previous = {}
        for row in rows:
            if row['D'] == 0:
                continue
            prev = previous.get(row['a'])
            if prev is not None:
                dt = row['t'] - prev['t']
                evens = row['ey'] - prev['ey']
                if evens == 0:
                    need(abs(row['D']) * 2 ** dt == abs(prev['D']) * 3 ** dt, "Exact obligation: abs(row['D']) * 2 ** dt == abs(prev['D']) * 3 ** dt")
                else:
                    need(abs(row['D']) * 2 ** dt * 3 ** evens < abs(prev['D']) * 3 ** dt * 2 ** evens, "Exact obligation: abs(row['D']) * 2 ** dt * 3 ** evens < abs(prev['D']) * 3 ** dt * 2 ** evens")
                equal_lag_checks += 1
            previous[row['a']] = row
            old = last.get(row['a'])
            if old is None:
                last[row['a']] = row
            elif is_record(old, row):
                need(row['ey'] > old['ey'], "Exact obligation: row['ey'] > old['ey']")
                intervals += 1
                last[row['a']] = row
        if rows[cstart]['D'] == 0:
            mergers += 1
            continue
        A = rows[cstart]['a']
        seq = []
        for row in rows:
            if row['a'] == A and row['D'] and (not seq or is_record(seq[-1], row)):
                seq.append(row)
        need(seq[-1]['t'] >= cstart + period, "Exact obligation: seq[-1]['t'] >= cstart + period")
        need(all((abs(r['D']) == 1 for r in rows[cstart:])), "Exact obligation: all((abs(r['D']) == 1 for r in rows[cstart:]))")
        need(all((is_record(seq[j], seq[j + 1]) for j in range(len(seq) - 1))), 'Exact obligation: all((is_record(seq[j], seq[j + 1]) for j in range(len(seq) - 1)))')
        tailidx = next((j for j, r in enumerate(seq) if r['t'] >= cstart))
        need(len(seq) > tailidx + 1, 'Exact obligation: len(seq) > tailidx + 1')
        gaps = [seq[j + 1]['t'] - seq[j]['t'] for j in range(len(seq) - 1)]
        need(all((g == period for g in gaps[tailidx:])), 'Exact obligation: all((g == period for g in gaps[tailidx:]))')
        for i in range(tailidx + 1):
            ti = seq[i]['t']
            E = max((7 * gaps[j] - 2 * (seq[j]['t'] - ti) for j in range(i, len(gaps))))
            Dh = max((3 * v2(r['y'] + 1) - 2 * (r['t'] - ti) for r in rows if r['t'] >= ti))
            need(49 * Dh <= 48 * E, 'Exact obligation: 49 * Dh <= 48 * E')
            full += 1
        raw = [r['t'] for r in rows if r['a'] == A]
        L = max((b - a for a, b in zip(raw, raw[1:])))
        for t in range(raw[0], cstart + 1):
            Dx = max((3 * v2(r['x'] + 1) - 2 * (r['t'] - t) for r in rows if r['t'] >= t))
            Dy = max((3 * v2(r['y'] + 1) - 2 * (r['t'] - t) for r in rows if r['t'] >= t))
            need(Dy <= Dx + 8 * L, 'Exact obligation: Dy <= Dx + 8 * L')
            bounded_gap_checks += 1
        gap = max(gaps)
        if gap > largest_gap[0]:
            largest_gap = (gap, dict(n=n, A=A, cycle_start=cstart, period=period, records=[dict(t=r['t'], D=r['D']) for r in seq]))
        if n in (7, 111, 415, 23547, 31435423):
            samples.append(dict(n=n, A=A, cycle_start=cstart, period=period, records=[dict(t=r['t'], D=r['D']) for r in seq]))
    return dict(sources=1026, equal_lag_monotonicity_checks=equal_lag_checks, record_intervals=intervals, complete_envelope_checks=full, complete_bounded_gap_transfer_checks=bounded_gap_checks, terminal_fixed_clock_mergers=mergers, largest_record_gap=largest_gap, samples=samples)

def controls():
    rows = []
    for n in (7, 39, 111, 127, 415, 447, 487, 4347, 23547):
        row = ballot(n)
        if row:
            rows.append(root_check(row))
    rational = Fraction(111) - Fraction(2 ** 23, 80001)
    row = ballot(rational, 23)
    need(row['L'] == 23 and row['D'] == 16 and (1 < rational < 16) and row['floor'], "Exact obligation: row['L'] == 23 and row['D'] == 16 and (1 < rational < 16) and row['floor']")
    ordinary = ballot(111)
    need(row['u'] == ordinary['u'] and row['v'] == ordinary['v'], "Exact obligation: row['u'] == ordinary['u'] and row['v'] == ordinary['v']")
    need((ordinary['x'], ordinary['y'], ordinary['D']) == (577, 593, 16), "Exact obligation: (ordinary['x'], ordinary['y'], ordinary['D']) == (577, 593, 16)")
    need((T(577), T(593)) == (866, 890) and 2 * 24 == 3 * 16, 'Exact obligation: (T(577), T(593)) == (866, 890) and 2 * 24 == 3 * 16')
    pair, _, _ = complete_pair(7)
    p, q = (pair[9], pair[10])
    need((p['x'], p['y'], p['a'], q['x'], q['y'], q['a']) == (2, 1, 1, 1, 2, 0), "Exact obligation: (p['x'], p['y'], p['a'], q['x'], q['y'], q['a']) == (2, 1, 1, 1, 2, 0)")
    need(is_record(p, q) and p['ey'] == q['ey'], "Exact obligation: is_record(p, q) and p['ey'] == q['ey']")
    x, y, a = (23, 22, 0)
    uw, vw = ([], [])
    for _ in range(17):
        ex, ey = (x & 1, y & 1)
        uw.append(ex)
        vw.append(ey)
        a += ex - ey
        x, y = (T(x, 5), T(y, 5))
    need((x, y, a) == (8749, 8958, 0) and y - x == 209 > 23, 'Exact obligation: (x, y, a) == (8749, 8958, 0) and y - x == 209 > 23')
    return dict(negative_root_first_integer=rows, rational_price_counterexample=dict(n=str(rational), h=str((rational - 1) / 2), L=row['L'], x=str(row['x']), y=str(row['y']), D=16, input_word=''.join(map(str, row['u'])), lower_original_word=''.join(map(str, row['v'])), whole_input_floor=row['floor']), non_strict_record_failure=dict(n=111, t=22, x=577, y=593, D=16, next_x=866, next_y=890, next_D=24), changing_lag_failure=dict(n=7, t=9, x=2, y=1, a=1, next_x=1, next_y=2, next_a=0), quinary_later_balance_counterexample=dict(n=23, L=17, x=x, y=y, D=y - x, input_word=''.join(map(str, uw)), lower_original_word=''.join(map(str, vw))))

def carry_extrema():
    checked = 0
    for length in range(1, 11):
        classes = {}
        for word in itertools.product((0, 1), repeat=length):
            C, s = carry(word)
            classes.setdefault(s, []).append(C)
        for s, values in classes.items():
            e = length - s
            need(min(values) == 3 ** s - 2 ** s, 'Exact obligation: min(values) == 3 ** s - 2 ** s')
            need(max(values) == 2 ** e * (3 ** s - 2 ** s), 'Exact obligation: max(values) == 2 ** e * (3 ** s - 2 ** s)')
            checked += len(values)
    return dict(max_length=10, words=checked)

def same_cut_gap_control():
    ev = runpy.run_path(str(Path(__file__).resolve().parents[3] / 'L4862_half_source_reset_depth_obstruction' / 'evidence' / 'main.py'))
    need(len(ev['run_checks']()) == 6, "Exact obligation: len(ev['run_checks']()) == 6")
    rows = []
    for q in (4, 6, 10, 50):
        Xword = '110' * q
        Yword = '00' + '1' * (3 * q - 3)
        ax = ay = Fraction(1)
        bx = Fraction(0)
        by = Fraction(1)
        lag = 0
        equal = []
        for j in range(len(Yword) + 1):
            if lag == 0:
                need(ax == ay, 'Exact obligation: ax == ay')
                equal.append((j, int(by - bx)))
            if j == len(Yword):
                break
            ex, ey = (int(Xword[j]), int(Yword[j]))
            ax, bx = (3 ** ex * ax / 2, (3 ** ex * bx + ex) / 2)
            ay, by = (3 ** ey * ay / 2, (3 ** ey * by + ey) / 2)
            lag += ex - ey
            if j + 1 >= 2:
                need(lag == 2 - (j + 1) // 3, 'Exact obligation: lag == 2 - (j + 1) // 3')
        need(equal == [(0, 1), (6, 4), (7, 6), (8, 9)], 'Exact obligation: equal == [(0, 1), (6, 4), (7, 6), (8, 9)]')
        need(4 * 2 ** 6 < 3 ** 6, 'Exact obligation: 4 * 2 ** 6 < 3 ** 6')
        need(ev['D_word_with_zero_tail']('110' * (q - 2)) == 6, "Exact obligation: ev['D_word_with_zero_tail']('110' * (q - 2)) == 6")
        rows.append(dict(q=q, local_lag_zero_visits=equal, original_record_clock=16, original_input_clock=17, full_input_D_at_17=6, output_D_at_16_lower=9 * q - 21, next_record_gap_lower_if_it_exists=3 * q - 7, record_E_at_16_lower_if_cofinal=7 * (3 * q - 7)))
    return dict(scope='Varying convergent positive ordinary n from L4862, with the same h=(n-1)/2; no claim that h converges or that lag zero returns again', rows=rows)

def run_checks():
    controls()
    extrema=carry_extrema()
    need(extrema==dict(max_length=10,words=2046),'exact word domain')
    rows=record_checks()
    expected=dict(sources=1026,equal_lag_monotonicity_checks=31652,
                  record_intervals=21844,complete_envelope_checks=1562,
                  complete_bounded_gap_transfer_checks=9292,
                  terminal_fixed_clock_mergers=800)
    for key,value in expected.items():
        need(rows[key]==value,'complete finite coverage: '+key)
    same_cut_gap_control()
    return rows['sources']
