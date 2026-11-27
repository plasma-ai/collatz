"""Exact shifted-window, finite-core, rational-control and conditional-policy checks."""
from util.checks import require
from fractions import Fraction
from heapq import nlargest
import json
import sys
from util.horizon import horizon, local, profile, rank, step

def endpoint_scan(bound, c=8):
    nxt = {1: 1}
    for m in range(3, bound, 2):
        n = m
        seen = set()
        while n not in nxt:
            seen.add(n)
            nxt[n] = step(n)[0]
            n = nxt[n]
        require(n not in seen, 'n not in seen')
    lam = {n: local(n, c)[0] for n in nxt}
    ranks = {n: n ** 10 << lam[n] for n in nxt}
    failures = []
    events = 0
    core_avoiding = 0
    growth_failures = []
    largest_gain_rate = None
    for n in sorted(nxt):
        s, a = step(n)
        if 19 - 10 * a + lam[s] - lam[n] <= 0:
            continue
        events += 1
        h = a + horizon(s, c)
        x, A, t, minimum = (n, 0, 0, n)
        first = None
        while True:
            y, v = step(x)
            if A + v > h:
                break
            x, A, t = (y, A + v, t + 1)
            minimum = min(minimum, x)
            if first is None and ranks[x] < ranks[n]:
                first = (t, x)
        if ranks[x] >= ranks[n]:
            failures.append(dict(n=n, endpoint=x, at=t, first_drop=first, lambda0=lam[n], endpoint_lambda=lam[x], initial_rank_bits=ranks[n].bit_length(), endpoint_rank_bits=ranks[x].bit_length()))
        if minimum >= 33:
            core_avoiding += 1
            gain = 19 * t - 10 * A + lam[x] - lam[n]
            row = dict(n=n, endpoint=x, T=t, gain=gain, minimum=minimum)
            if largest_gain_rate is None or gain * largest_gain_rate['T'] > largest_gain_rate['gain'] * t:
                largest_gain_rate = row
            if gain > 3 * t:
                growth_failures.append(row)
    targets = nlargest(16, (n for n in nxt if n > 1), key=lambda n: Fraction(lam[n], n.bit_length() - 1))
    return dict(bound=bound, c=c, distinct=len(nxt), events=events, endpoint_failures=len(failures), first_failures=failures[:12], core_avoiding_events=core_avoiding, growth_failures=growth_failures[:12], growth_failure_count=len(growth_failures), largest_gain_rate=largest_gain_rate, high_rank_tails=[dict(n=n, scaled_lambda=lam[n], log_floor=n.bit_length() - 1) for n in targets])

def v2_int(n):
    require(n, 'n')
    n = abs(n)
    return (n & -n).bit_length() - 1

def rational_step(x):
    z = 3 * x + 1
    a = v2_int(z.numerator) - v2_int(z.denominator)
    require(a > 0, 'a > 0')
    return (z / (1 << a), a)

def rational_horizon(x, c):
    p, q = (x.numerator ** c, x.denominator ** c)
    h = p.bit_length() - q.bit_length()
    if h >= 0:
        if p < q << h:
            h -= 1
    elif p << -h < q:
        h -= 1
    require(h >= 0, 'h >= 0')
    require(q << h <= p < q << h + 1, 'q << h <= p < q << h + 1')
    return h

def rational_local(x, c, details=False):
    h = rational_horizon(x, c)
    A = w = best = arg = arg_budget = 0
    for t in range(1, h + 2):
        x, a = rational_step(x)
        A += a
        if A > h:
            return (best, arg, arg_budget) if details else best
        w += 19 - 10 * a
        if w > best:
            best, arg, arg_budget = (w, t, A)
    raise AssertionError('valuation budget')

def rational_rank(x, c):
    return x ** 10 * (1 << rational_local(x, c))

def rational_control(c=8):
    cycle = [Fraction(19, 5), Fraction(31, 5), Fraction(49, 5)]
    require([rational_step(x) for x in cycle] == [(cycle[1], 1), (cycle[2], 1), (cycle[0], 3)], '[rational_step(x) for x in cycle] == [(cycle[1], 1), (cycle[2], 1), (cycle[0], 3)]')
    ranks = {x: rational_rank(x, c) for x in cycle}
    q = min(cycle, key=ranks.__getitem__)
    x, a = rational_step(q)
    h = rational_horizon(x, c)
    A = 0
    window = [x]
    for _ in range(h + 1):
        y, v = rational_step(x)
        if A + v > h:
            break
        x, A = (y, A + v)
        window.append(x)
    f = min((ranks[x] for x in window))
    require(f == ranks[q], 'f == ranks[q]')
    lifts = []
    for k in (1, 2, 3, 4, 8, 16, 32):
        B = 5 * k + 1
        j = next((j for j in range(1, 6) if (19 + (1 << B) * j) % 5 == 0))
        n = (19 + (1 << B) * j) // 5
        require(n > 1 and n % 2, 'n > 1 and n % 2')
        x = n
        vals = []
        for _ in range(3 * k):
            x, a = step(x)
            vals.append(a)
        require(vals == [1, 1, 3] * k, 'vals == [1, 1, 3] * k')
        require(v2_int(5 * n - 19) >= B, 'v2_int(5 * n - 19) >= B')
        require(5 * n - 19 >= 1 << B, '5 * n - 19 >= 1 << B')
        require(horizon(n, c) > 5 * k, 'horizon(n, c) > 5 * k')
        lifts.append(dict(k=k, n=str(n), word_bits=5 * k, compatibility_bits=v2_int(5 * n - 19), own_horizon=horizon(n, c)))
    return dict(c=c, cycle=[str(x) for x in cycle], horizons={str(x): rational_horizon(x, c) for x in cycle}, lambdas={str(x): rational_local(x, c) for x in cycle}, min_state=str(q), min_rank=str(ranks[q]), shifted_min_rank=str(f), strict_descent=f < ranks[q], shifted_length=len(window), endpoint=str(window[-1]), endpoint_descends=ranks[window[-1]] < ranks[q], integer_lifts=lifts)

def barrier_cases():
    cases = [(9, 1), (27, 8), (204447, 8), (29298405119, 8), (1136939359903, 8), (35140604398799008052524135, 8)]
    rows = []
    for m, c in cases:
        p = profile(m, c)
        J0, T, M0 = (p['J'][0], p['J'][1], p['M'][0])
        C = 0
        first = None
        before_drop = []
        r0 = m ** 10 << M0
        for t in range(1, T + 1):
            C = 3 * C + (1 << p['A'][t - 1])
            E = 3 ** t * m + C
            require(E == p['pts'][t] << p['A'][t], "E == p['pts'][t] << p['A'][t]")
            rt = p['pts'][t] ** 10 << p['M'][t] - p['W'][t]
            exponent = 19 * t + M0 - p['M'][t]
            lhs, rhs = (E ** 10, m ** 10)
            if exponent >= 0:
                rhs <<= exponent
            else:
                lhs <<= -exponent
            require((rt >= r0) == (lhs >= rhs), '(rt >= r0) == (lhs >= rhs)')
            if first is None:
                if rt < r0:
                    first = (t, p['pts'][t])
                else:
                    require(p['M'][t] > M0, "p['M'][t] > M0")
                    require(7 * (p['M'][t] - M0) > 10 * t, "7 * (p['M'][t] - M0) > 10 * t")
                    require(p['R'][t] > J0, "p['R'][t] > J0")
                    require(p['K'][t] >= p['A'][J0 + 1], "p['K'][t] >= p['A'][J0 + 1]")
                    before_drop.append((t, p['M'][t] - M0, p['R'][t]))
        rows.append(dict(n=str(m), c=c, original_last=J0, shifted_last=T, first_drop=first, M0=M0, M1=p['M'][1], max_inner_M=max(p['M'][:T + 1]), global_M=max(p['M']), endpoint=p['pts'][T], endpoint_M=p['M'][T], initial_rank_bits=r0.bit_length(), endpoint_rank_bits=rt.bit_length(), barriers_before_first_drop=before_drop))
    return rows

def endpoint_battery():
    cases = {'edge7': 7, 'edge11': 11, 'return21': 41, 'return12': 27}
    cases.update({f'2^{k}-1': (1 << k) - 1 for k in (5, 10, 20, 30, 60, 120, 240)})
    cases.update({f'10*2^{k}-1': 10 * (1 << k) - 1 for k in (1, 5, 10, 25, 60, 120)})
    cases.update({f'renewal{k}': ((1 << 6 * k + 2) - 13) // 9 for k in (1, 2, 3, 5, 8, 16)})
    cases.update({f'5*2^{k}-1': 5 * (1 << k) - 1 for k in (21, 53, 117, 245, 757)})
    cases.update({str(n): n for n in (29298405119, 1136939359903, 35140604398799008052524135)})

    def inspect(p, a=3, b=1):
        num, den, c = (p['num'], p['den'], p['c'])
        ranks = {n: rank(n, c, num, den, a, b) for n in p['pts'][:p['T']]}
        ranks[1] = rank(1, c, num, den, a, b) if a != 3 or b != -1 else 1
        tests = []
        growth_tests = []
        for t, X in enumerate(p['X']):
            if not X:
                continue
            n = p['pts'][t]
            endpoint = p['pts'][p['J'][t + 1]]
            tests.append(dict(n=str(n), endpoint=str(endpoint), at=p['J'][t + 1] - t, X=X, descends=ranks[endpoint] < ranks[n], initial_rank_bits=ranks[n].bit_length(), endpoint_rank_bits=ranks[endpoint].bit_length()))
            end_t = p['J'][t + 1]
            if a == 3 and b == 1 and (min(p['pts'][t:end_t + 1]) >= 33):
                gain = p['M'][end_t] - p['M'][t]
                growth_tests.append(dict(n=str(n), endpoint=str(endpoint), T=end_t - t, gain=gain, holds=gain <= 3 * (end_t - t)))
        return dict(events=len(tests), failures=[r for r in tests if not r['descends']], first=tests[:2], core_avoiding_events=len(growth_tests), growth_failures=[r for r in growth_tests if not r['holds']])
    out = {label: inspect(profile(n, 8)) for label, n in cases.items()}
    for a, b, m, num, den in [(3, -1, 5, 19, 10), (3, -1, 17, 19, 10), (5, 1, 13, 121, 50), (5, 1, 17, 121, 50)]:
        p = profile(m, 8, num, den, a, b)
        result = inspect(p, a, b)
        require(result['failures'], "result['failures']")
        out[str((a, b, m))] = result
    return out

def coarse_failure():
    m, c = (52832768957887423, 8)
    s, a = step(m)
    h = a + horizon(s, c)
    x, A, T, C = (m, 0, 0, 0)
    while True:
        y, v = step(x)
        if A + v > h:
            break
        C = 3 * C + (1 << A)
        x, A, T = (y, A + v, T + 1)
    l0, le = (local(m, c)[0], local(x, c)[0])
    M = 19 * T - 10 * A + le
    diff = M - l0
    X = max(0, 19 - 10 * a + local(s, c)[0] - l0)
    require(X == 35, 'X == 35')
    require(7 * diff > 10 * T, '7 * diff > 10 * T')
    require(10 ** 25 > 3 ** 25 * (1 << 43), '10 ** 25 > 3 ** 25 * (1 << 43)')
    require(5 * diff > 9 * T, '5 * diff > 9 * T')
    require(x ** 10 << le < m ** 10 << l0, 'x ** 10 << le < m ** 10 << l0')
    require(x << A == 3 ** T * m + C, 'x << A == 3 ** T * m + C')
    return dict(n=m, endpoint=x, T=T, A=A, budget=h, scaled_X=X, lambda0=l0, endpoint_lambda=le, endpoint_M=M, record_gain=diff, coarse_supplier_lhs=7 * diff, coarse_supplier_rhs=10 * T, initial_rank_bits=(m ** 10 << l0).bit_length(), endpoint_rank_bits=(x ** 10 << le).bit_length())

def control_factors():
    rows = []
    for a, b, n, num, den in [(3, -1, 5, 19, 10), (3, -1, 17, 19, 10), (5, 1, 13, 121, 50), (5, 1, 17, 121, 50)]:
        p = profile(n, 8, num, den, a, b)
        require(p['X'][0] > 0, "p['X'][0] > 0")
        e = p['pts'][p['J'][1]]
        l0 = local(n, 8, num, den, a, b)[0]
        le = local(e, 8, num, den, a, b)[0]
        require(e ** den << le > n ** den << l0, 'e ** den << le > n ** den << l0')
        rows.append(dict(a=a, b=b, n=n, endpoint=e, T=p['J'][1], den=den, lambda0=l0, endpoint_lambda=le))
    return rows

def finite_core():
    require(100 ** 5 < 33 ** 5 * (1 << 8), '100 ** 5 < 33 ** 5 * (1 << 8)')
    require(100 ** 2000 < 33 ** 2000 * (1 << 3199), '100 ** 2000 < 33 ** 2000 * (1 << 3199)')
    rows = []
    for m in range(1, 33, 2):
        n, path = (m, [m])
        for _ in range(1000):
            if n == 1:
                break
            n, _ = step(n)
            path.append(n)
        require(n == 1, 'n == 1')
        rows.append(dict(n=m, steps=len(path) - 1, path=path))
    require(max((row['steps'] for row in rows)) == 41, "max((row['steps'] for row in rows)) == 41")
    return dict(threshold=33, max_core_hitting_time=41, rows=rows)

def large_rational_control():
    c, period, Aperiod = (8, 41, 65)
    q = Fraction(3 ** period - (1 << period), (1 << Aperiod) - 3 ** period)
    cycle, vals, x = ([], [], q)
    for _ in range(period):
        cycle.append(x)
        x, a = rational_step(x)
        vals.append(a)
    require(x == q and vals == [1] * 40 + [25], 'x == q and vals == [1] * 40 + [25]')
    require(min(cycle) >= 33, 'min(cycle) >= 33')
    ranks = {x: rational_rank(x, c) for x in cycle}
    q = min(cycle, key=ranks.__getitem__)
    s, a = rational_step(q)
    h = a + rational_horizon(s, c)
    pts, budgets, x, A = ([q], [0], q, 0)
    for _ in range(h + 1):
        y, v = rational_step(x)
        if A + v > h:
            break
        x, A = (y, A + v)
        pts.append(x)
        budgets.append(A)
    T = len(pts) - 1
    l0 = rational_local(q, c)
    le, future_arg, future_budget = rational_local(x, c, details=True)
    rational_X = max(0, 19 - 10 * a + rational_local(s, c) - l0)
    require(rational_X > 0, 'rational_X > 0')
    gain = 19 * T - 10 * A + le - l0
    require(ranks[x] >= ranks[q], 'ranks[x] >= ranks[q]')
    require(gain > 3 * T, 'gain > 3 * T')
    B = max((a + rational_horizon(x, c) for a, x in zip(budgets, pts)))
    J0 = max((i for i, a in enumerate(budgets) if a <= rational_horizon(q, c)))
    require(T - J0 <= 6, 'T - J0 <= 6')
    require(19 * T - 10 * A - l0 <= 54, '19 * T - 10 * A - l0 <= 54')
    require(le > 3 * T - 54, 'le > 3 * T - 54')
    require(le == 19 * future_arg - 10 * future_budget, 'le == 19 * future_arg - 10 * future_budget')
    require(3 * future_arg > T - 18, '3 * future_arg > T - 18')
    modulus = 1 << B + 1
    lift = q.numerator * pow(q.denominator, -1, modulus) % modulus
    require(lift > 1 and lift % 2, 'lift > 1 and lift % 2')
    require(v2_int(q.denominator * lift - q.numerator) >= B + 1, 'v2_int(q.denominator * lift - q.numerator) >= B + 1')
    lx = local(lift, c)[0]
    ls, av = step(lift)
    defect = max(0, 19 - 10 * av + local(ls, c)[0] - lx)
    return dict(c=c, period=period, period_budget=Aperiod, minimum_cycle_value=str(min(cycle)), rank_minimum_state=str(q), rank_minimum_index=cycle.index(q), T=T, J0=J0, A=A, endpoint=str(x), lambda0=l0, endpoint_lambda=le, gain=gain, three_T=3 * T, scaled_X=rational_X, future_arg=future_arg, future_budget=future_budget, endpoint_descends=ranks[x] < ranks[q], P_descends=min((ranks[z] for z in pts[1:])) < ranks[q], cylinder_bits=B + 1, least_integer_lift=str(lift), lift_horizon=horizon(lift, c), lift_scaled_X=defect, lift_immediate_rank_drop=rank(ls, c) < rank(lift, c))

def policy_bounds():
    rows = []
    for m in (27, 204447, 29298405119, 1136939359903, 35140604398799008052524135, 52832768957887423):
        c = 8
        p = profile(m, c)
        require(p['pts'][p['pre']] == 1, "p['pts'][p['pre']] == 1")
        ranks = {p['pts'][t]: p['pts'][t] ** 10 << p['M'][t] - p['W'][t] for t in range(p['T'])}
        N = m << (p['M'][0] + 9) // 10
        L = 1 + c * (N.bit_length() + 1)
        jump_cap = (N - 1) // 2
        require(N ** 10 >= ranks[m], 'N ** 10 >= ranks[m]')
        require(N ** 5 <= 32 * m ** 41, 'N ** 5 <= 32 * m ** 41')
        t, jumps, endpoints = (0, 0, set())
        while p['pts'][t] != 1:
            n = p['pts'][t]
            require(n not in endpoints and n <= N, 'n not in endpoints and n <= N')
            endpoints.add(n)
            u = t + 1 if p['X'][t] == 0 else p['J'][t + 1]
            u = min(u, p['pre'])
            require(ranks[p['pts'][u]] < ranks[n], "ranks[p['pts'][u]] < ranks[n]")
            require(u - t <= L, 'u - t <= L')
            jumps += 1
            t = u
        require(jumps <= jump_cap, 'jumps <= jump_cap')
        require(t <= jump_cap * L, 't <= jump_cap * L')
        actual_X = Fraction(sum(p['X'][:t]), 10)
        cost_bound = Fraction(9 * (c + 1), 10) * jump_cap * L
        require(actual_X <= cost_bound, 'actual_X <= cost_bound')
        rows.append(dict(n=str(m), lambda0=p['M'][0], endpoint_cap=str(N), jump_length_cap=L, actual_steps=t, actual_jumps=jumps, hitting_time_bound=str(jump_cap * L), actual_cost=str(actual_X), cost_bound=str(cost_bound)))
    return rows

def core_policy_bounds():
    finite_core()
    rows = []
    for m in (27, 204447, 29298405119, 1136939359903, 35140604398799008052524135, 52832768957887423):
        p = profile(m, 8)
        b = m.bit_length() + (p['M'][0] + 9) // 10
        t = good_time = good_jumps = last_length = 0
        while p['pts'][t] > 31:
            end_t = p['J'][t + 1]
            core_hits = [u for u in range(t + 1, end_t + 1) if p['pts'][u] <= 31]
            if core_hits:
                u = core_hits[0]
                last_length = u - t
                require(last_length <= end_t - t <= 8 * b + 9, 'last_length <= end_t - t <= 8 * b + 9')
                t = u
                break
            u = t + 1 if p['X'][t] == 0 else end_t
            gain = p['M'][u] - p['M'][t]
            require(gain <= 3 * (u - t), 'gain <= 3 * (u - t)')
            ru = p['pts'][u] ** 10 << p['M'][u] - p['W'][u]
            rt = p['pts'][t] ** 10 << p['M'][t] - p['W'][t]
            require(ru < rt, 'ru < rt')
            good_time += u - t
            good_jumps += 1
            t = u
        suffix = p['pre'] - t
        require(p['pts'][t] <= 31 and suffix <= 41, "p['pts'][t] <= 31 and suffix <= 41")
        require(good_time + last_length + suffix == p['pre'], "good_time + last_length + suffix == p['pre']")
        require(good_time <= 2000 * b, 'good_time <= 2000 * b')
        time_bound = 2008 * b + 50
        require(p['pre'] <= time_bound, "p['pre'] <= time_bound")
        cost_bound = Fraction(81, 10) * time_bound
        require(Fraction(sum(p['X']), 10) <= cost_bound, "Fraction(sum(p['X']), 10) <= cost_bound")
        rows.append(dict(n=str(m), b=b, good_jumps=good_jumps, good_time=good_time, last_core_jump=last_length, core_address=p['pts'][t], core_suffix=suffix, actual_time=p['pre'], conditional_time_bound=time_bound, conditional_cost_bound=str(cost_bound)))
    return rows
