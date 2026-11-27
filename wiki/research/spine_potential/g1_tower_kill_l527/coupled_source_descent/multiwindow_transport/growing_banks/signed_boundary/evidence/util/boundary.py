"""Exact signed boundaries, literal controls and finite formal schedules."""

from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json

from tools import Checker

CHECKER = Checker(quiet=True)


def check(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def step(x, a=3, c=1):
    return (a * x + c) // 2 if x % 2 else x // 2


def trace(n, length, a=3, c=1):
    xs, word = [n], ''
    for _ in range(length):
        word += str(xs[-1] % 2)
        xs.append(step(xs[-1], a, c))
    return xs, word


def reverse(x, word, a=3, c=1):
    xs = [x]
    for b in word:
        if b == '0':
            x *= 2
        else:
            check((2 * x - c) % a == 0, 'full odd inverse guard')
            x = (2 * x - c) // a
            check(x % 2 == 1, 'literal odd inverse')
        check(x > 0, 'positive reverse state')
        xs.append(x)
    return xs


def shadow(a, emax):
    """All nonzero K paths after first E, E:2K+1, O:2K/a.

    e is bounded; no odd count or height cutoff.  O strictly reduces K,
    while K<=2**e-1, so the search is finite.  Keep literal words.
    """
    stack, rows = [(1, 1, 0, '0')], []
    while stack:
        k, e, s, word = stack.pop()
        check(0 < k <= 2**e - 1, 'shadow interval')
        rows.append((k, e, s, word))
        if e < emax:
            stack.append((2 * k + 1, e + 1, s, word + '0'))
        if k % a == 0:
            stack.append((2 * k // a, e, s + 1, word + '1'))
    return rows


def shadow_test():
    rows = shadow(3, 18)
    seen = {}
    for k, e, s, word in rows:
        check(k + 1 not in seen, 'unique signed first-hit predecessor')
        seen[k + 1] = (e, s, word)
        xs, fw = trace(k + 1, len(word), 3, -1)
        check(xs[-1] == 1 and 1 not in xs[:-1], 'signed first contact')
        check(fw == word[::-1], 'signed word decoder')
        check(fw.count('0') == e and fw.count('1') == s, 'two clocks')
    print(
        json.dumps(
            dict(
                mode='signed_shadow',
                even_cap=18,
                rows=len(rows),
                max_odds=max(r[2] for r in rows),
                exact_tail_majorant=str(F(1, 2**18)),
            )
        )
    )
    # Limiting normalized boundary mass. Actual masses use x/(2**e*(x+1)-M).
    for d in (1, 2, 3, 4, 8, 16, 32, 64):
        mass = [F(0), F(0), F(0)]
        counts = [0, 0, 0]
        for k, e, s, _ in rows:
            if not 1 <= s <= d:
                continue
            for r in range(3):
                if (2 * (2**e * (r + 1) - k - 1) - 1) % 3 == 0:
                    mass[r] += F(1, 4**e)
                    counts[r] += 1
        print(
            json.dumps(
                dict(
                    depth=d,
                    counts=counts,
                    limiting_mass=[str(m) for m in mass],
                    decimal=[float(m) for m in mass],
                )
            )
        )
    # New primitive boundary type becomes available at the second run point.
    k, e, s, word = next(r for r in rows if r[0] == 14)
    check((e, s) == (5, 2), 'new boundary type')
    xs = reverse(8, word + '1')
    check(xs[-1] == 75 and 5 not in xs and 3 not in xs, 'second-point new root')
    print(
        json.dumps(
            dict(
                new_root=75,
                original=3,
                contact=8,
                original_word='11',
                donor_word=(word + '1')[::-1],
                reverse_values=xs,
            )
        )
    )
    checked = 0
    for a, c in ((3, 1), (3, -1), (5, 1)):
        grammar = shadow(a, 10)
        for d in (1, 2, 3, 5, 8):
            for m in (1, 3, 5, 7, 11, 17, 23):
                num = 2**d * m - c
                if num % (a - 2) or num <= 0:
                    continue
                n = num // (a - 2)
                pts, w = trace(n, d, a, c)
                check(w == '1' * d, 'native literal run')
                for k, e, s, word in grammar:
                    if not 1 <= s <= d:
                        continue
                    # At i=s, the full reserve has just been matched.
                    z = 2**e * 2**d * m - c * k
                    check((z - c) % (a - 2) == 0, 'native source lattice')
                    bank = (z - c) // (a - 2)
                    got = reverse(pts[s], word, a, c)[-1]
                    check(got == bank, 'complete shadow bank identity')
                    check(
                        z >= 2**e * 2**d * m - max(c, 0) * (2**e - 1), 'native W bound'
                    )
                    checked += 1
    print(json.dumps(dict(native_exact_bank_checks=checked)))


def row(word):
    s, c = 0, 0
    for t, b in enumerate(word):
        if b == '1':
            s, c = s + 1, 3 * c
        else:
            c += 2**t
    return s, c


def realizer(word):
    s, c = row(word)
    modulus = 2 ** len(word)
    return (-c * pow(3, -s, modulus) - 1) % modulus or modulus


def schedule_test():
    # Each row uses a NEW finite source. No H1 integer is asserted.
    root = next(
        p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
    )
    owner = (
        root
        / 'wiki/research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/evidence/main.py'
    )
    spec = importlib.util.spec_from_file_location('cuts', owner)
    cuts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cuts)
    for kind in ('ramp', 'burst'):
        words = ['1' * (j + 3) + ('0' if kind == 'ramp' else '010') for j in range(30)]
        prefix = ''
        for j, w in enumerate(words, 1):
            prefix += w
            n = realizer(prefix)
            pts, actual = trace(n, len(prefix))
            check(actual == prefix, 'full finite realizer')
            d = j + 2
            run_start = pts[-len(w)]
            k = min(d + (kind == 'burst'), 12)
            mod = 3**k
            # Gap maps applied to -1: E(-1)=-1/2; E O E(-1)=-1/8.
            formal = (-pow(2 if kind == 'ramp' else 8, -1, mod)) % mod
            check(pts[-1] % mod == formal, 'formal gap residue')
            no_paid = None
            if j <= 5:
                no_paid = not cuts.cuts_have_paid(prefix, n, 0)
                check(no_paid, 'small complete price<=1 all-cut census')
            # Full ordinary source descent, S<=s, no price cap at small j.
            no_smaller = None
            if j <= 3:
                no_smaller = (
                    cuts.numerical_predecessor(pts[-1], n, prefix.count('1')) is None
                )
                check(no_smaller, 'small all-price odd-capped census')
            if j <= 5 or j in (10, 20, 30):
                print(
                    json.dumps(
                        dict(
                            kind=kind,
                            windows=j,
                            length=len(prefix),
                            odds=prefix.count('1'),
                            original=n,
                            endpoint=pts[-1],
                            residue_modulus=mod,
                            residue=formal,
                            source=n,
                            no_price1_head=no_paid,
                            no_S_le_s_head=no_smaller,
                        )
                    )
                )


def digit_count(n, base):
    count = 0
    while n:
        n, r = divmod(n, base)
        count += r != 0
    return count


def controls_test():
    w = '111110111110'
    v = '1101111101011011101111010011101101111110011110'
    xn, an = trace(159, len(w))
    xu, au = trace(27, len(v))
    check(an == w and au == v and xn[-1] == xu[-1] == 2308, '159/27')
    lam = F(2) ** (len(v) - len(w)) * F(3) ** (w.count('1') - v.count('1'))
    print(json.dumps(dict(control='159/27', price=str(lam), margin=159 - 27)))
    done, all_seen = 0, set()
    for u in range(1, 871):
        x, path = u, set()
        while x not in path and x not in all_seen:
            check(x != 8383, '871/8383 all-clock obstruction')
            path.add(x)
            x = step(x)
        all_seen.update(path)
        done += 1
    xn, w = trace(871, 35)
    check(xn[-1] == 797 and step(531) == 797 and 531 < 871, '871/531 later merger')
    print(
        json.dumps(
            dict(
                control='871/8383',
                all_smaller_sources_checked=done,
                distinct_values=len(all_seen),
                later_source=531,
                later_clock=35,
            )
        )
    )
    for a, c, n, period in ((3, -1, 5, 3), (5, 1, 13, 10)):
        xs, word = trace(n, period, a, c)
        # Find the native cycle directly so no assumed period is used.
        if xs[-1] != n:
            xs, word = [n], ''
            while True:
                word += str(xs[-1] % 2)
                xs.append(step(xs[-1], a, c))
                if xs[-1] == n:
                    break
                check(len(xs) < 100, 'native cycle closure')
        check(xs[-1] == n, 'native control cycle')
        print(
            json.dumps(
                dict(
                    control=f'{a}x{c:+}',
                    word=word,
                    values=xs,
                    native=[(a - 2) * x + c for x in xs],
                )
            )
        )
    check(F(9 * (7 - 7), 4096) == 0, 'admissible seed-seven zero')
    for d in (4, 16, 64):
        # Equal m at TWO different numbers is not two simple expansions of one.
        for r in (1, 12, 80):
            m = 2**r - 1
            b = 2**d * m
            t = 3**d * m
            check(b // 2**d == t // 3**d == m, 'run pair interface')
            check(digit_count(b, 2) == r, 'no binary digit bound from depth')
            print(
                json.dumps(
                    dict(
                        digit_interface=True,
                        d=d,
                        r=r,
                        binary_digits_of_left=digit_count(b, 2),
                        ternary_digits_of_right=digit_count(t, 3),
                    )
                )
            )


def fresh_test():
    owners = {}
    for u in range(1, 20001):
        x, local = u, set()
        while x not in owners and x not in local:
            check(len(local) < 10000, 'finite trajectory stopped without a conclusion')
            local.add(x)
            owners[x] = u
            x = step(x)
    count = 0
    for n in range(3, 20001, 6):
        y = n + 1
        d = (y & -y).bit_length() - 1
        if d < 2:
            continue
        pts, w = trace(n, d)
        minima = [owners.get(x, 20001) for x in pts]
        hit = next((i for i, u in enumerate(minima) if u < n), None)
        if hit is not None and hit >= 2:
            u = minima[hit]
            x, word, path = u, '', [u]
            while x != pts[hit]:
                word += str(x % 2)
                x = step(x)
                path.append(x)
            check(
                all(x not in path for x in pts[:hit]), 'genuine later-run first contact'
            )
            print(
                json.dumps(
                    dict(
                        n=n,
                        d=d,
                        first_paid_run_contact=hit,
                        minima=minima,
                        u=u,
                        endpoint=pts[hit],
                        word=word,
                        length=len(word),
                        odds=word.count('1'),
                        peak=max(path),
                    )
                )
            )
            count += 1
            if count == 5:
                break
    print(
        json.dumps(
            dict(
                first_late_run_samples=count,
                source_cap=20000,
                distinct_values=len(owners),
            )
        )
    )
    check(
        owners[11547] == owners[17321] == 11547 and owners[25982] == 11391,
        'complete all-clock minimum source witnesses',
    )
    # Exact arithmetic progression of the retained later-contact witness.
    n0, u0 = 11547, 11391
    nw, uw = '11', '111111101011111010000'
    h, suffix = '11111110101111', '1010000'
    check(h + suffix == uw and row(h) == (12, 72576), 'mixed M=15 split')
    check(3**12 * (u0 + 1) == 2**19 * (n0 + 1) - 301952, 'full shifted offset')
    sn, cn = row(nw)
    su, cu = row(uw)
    ns, us = 4 * 3**12, 2**21
    check(
        F(3**sn * ns, 2 ** len(nw)) == F(3**su * us, 2 ** len(uw)),
        'progression endpoint slopes',
    )
    check(ns > us and n0 > u0, 'whole progression pays')
    for depth in (2, 3, 8, 32, 128):
        mod = 2 ** (depth - 1)
        # (n_R+1)/4 has exact valuation depth-2.
        r = ((2 ** (depth - 2) - (n0 + 1) // 4) * pow(3**12, -1, mod)) % mod
        n, u = n0 + ns * r, u0 + us * r
        check(((n + 1) & -(n + 1)) == 2**depth, 'arbitrarily deep literal family')
        nx, na = trace(n, 2)
        ux, ua = trace(u, len(uw))
        check(na == nw and ua == uw and nx[-1] == ux[-1], 'guarded family replay')
        check(
            u < n and all(x not in ux[:-1] for x in nx[:-1]),
            'paid first contact at two',
        )
        print(
            json.dumps(
                dict(
                    family_depth=depth,
                    parameter=r,
                    original=n,
                    donor=u,
                    price=str(F(2**19, 3**12)),
                    strict_margin=n - u,
                )
            )
        )


def completion_test():
    # Phi is conditional on a divergent source. These tests check local
    # algebra and exact finite sums, not Phi on convergent control sources.
    for n in (6, 7, 27, 159, 871, 11547):
        for length in (2, 7, 20):
            xs, w = trace(n, length)
            a = F(3) ** w.count('1') / 2**length
            finite_phi = F(xs[-1] + 1) / a
            even_sum = F(0)
            s = 0
            for j, b in enumerate(w):
                if b == '1':
                    s += 1
                else:
                    even_sum += F(2**j, 3**s)
            check(finite_phi == n + 1 + even_sum, 'finite completion sum')
    # A degree-of-depth multiplier has incompatible universal edge bounds:
    # f(2)>=9 f(0)/4 from two odd edges, f(2)<=2 f(0) from an even reset.
    xs, w = trace(6, 3)
    check(w == '011' and xs == [6, 3, 5, 8], 'native 011 reset control')
    check(F(9, 4) > 2, 'incompatible local multiplier conditions')
    # kappa=Phi/(x+1) instead is a genuine decreasing quantity, but
    # tends to an unattained infimum 1 along a divergent source.
    for n in range(2, 100):
        next_n = step(n)
        a = F(3, 2) if n % 2 else F(1, 2)
        ratio = a * F(n + 1, next_n + 1)
        expected = F(1) if n % 2 else F(n + 1, n + 2)
        check(ratio == expected, 'native kappa ratio')
    print(
        json.dumps(
            dict(
                completion_algebra=True,
                depth_weight_control=xs,
                positive_depth_cycle_multiplier='9/8',
                kappa_odd_ratio='1',
                kappa_even_ratio='(x+1)/(x+2)',
                phi_scope='conditional on author L6000 and a divergent ordinary source',
            )
        )
    )
