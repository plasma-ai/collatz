"""Exact finite first-gain census including empty heads and all paid side donors."""

P3 = [3**i for i in range(5001)]


def gt(a, b):
    return (P3[a[0]] << b[1]) > (P3[b[0]] << a[1])


def step(x, a=3):
    return (a*x+1)//2 if x & 1 else x//2


def audit(bound):
    starts = {}
    targets = {}
    ymax = 0
    for n in range(bound//2+3, bound, 4):
        x, q, t, chi = n, 0, 0, None
        tests = [(0, n, 0, 0, 0)]
        forced = None
        while t == 0 or x >= n:
            if t > 5000:
                raise RuntimeError(('unresolved original', n))
            sig = None
            if x & 1:
                aa, bb, sig, D = q+1, t, 3*x+1, q+1
            elif x % 6 == 4:
                aa, bb, sig, D = q-1, t, (x-1)//3, q-1
            if sig is not None and forced is None:
                if aa < 0 or P3[aa] < 1 << bb:
                    forced = t+1
                else:
                    tests.append((t+1, sig, aa, bb, D))
            q += x & 1
            x = step(x)
            t += 1
            if chi is None and P3[q] < 1 << t:
                chi = t
        starts[n] = (t, chi, forced, tests)
        for _, sig, aa, bb, _ in tests:
            ymax = max(ymax, ((sig << bb)-1)//P3[aa])
            targets[sig] = {(0): (0, 0)}  # empty head
    for y in range(1, ymax+1):
        x, q, t = y, 0, 0
        while P3[q] >= 1 << t:
            if t > 5000:
                raise RuntimeError(('unresolved donor', y))
            if x in targets:
                old = targets[x].get(q)
                if old is None or gt((q,t), old):
                    targets[x][q] = (q,t)
            q += x & 1
            x = step(x)
            t += 1
    rows = []
    for n, (tau, chi, forced, tests) in starts.items():
        oldg = forced
        firstwd = forced
        for tg, sig, aa, bb, D in tests:
            values = targets[sig].values()
            gained = any(gt(c, (aa,bb)) for c in values)
            wd = any(q <= D and gt(c, (aa,bb))
                     for q,c in targets[sig].items())
            if gained:
                oldg = min(tg, oldg) if oldg is not None else tg
            if wd:
                firstwd = min(tg, firstwd) if firstwd is not None else tg
        g = min([v for v in (oldg, chi) if v is not None])
        if chi is None or not g <= chi <= tau:
            raise ValueError(("inconsistent exact gain times", n, g, chi, tau))
        rows.append(dict(n=n, tau=tau, chi=chi, side_gain=oldg,
                         gain=g, word_gain=firstwd))
    omitted = [r for r in rows if r['side_gain'] is None or
               r['gain'] < r['side_gain']]
    horizons = (5, 10, 20, 30, 40, 50, 60, 80, 100, 130, 145)
    table = {}
    strata = {}
    for h in horizons:
        alive = [r for r in rows if h < r['tau']]
        tight = [r for r in alive if h < r['gain']]
        table[h] = dict(alive=len(alive), tight=len(tight),
                        unconditional_tight=sum(h<r['gain'] for r in rows),
                        old_tight=sum(r['side_gain'] is None or h<r['side_gain']
                                      for r in alive))
        if h in (30, 60, 80):
            strata[h] = {str(mod): {
                str(r): [sum(z['n']%mod==r for z in alive),
                         sum(z['n']%mod==r for z in tight)]
                for r in range(mod)} for mod in (3, 8)}
    return dict(bound=bound, starts=len(rows), source_bound=ymax,
                missing_empty=len(omitted),
                missing_empty_strictly_before_descent=sum(
                    r['gain']<r['tau'] for r in omitted),
                omitted_examples=omitted[:12], survival=table, strata=strata,
                coefficient_before_descent=sum(r['chi']<r['tau'] for r in rows),
                rows=rows)
