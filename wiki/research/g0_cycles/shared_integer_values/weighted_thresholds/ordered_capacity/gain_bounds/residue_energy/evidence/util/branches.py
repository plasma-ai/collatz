"""Exact first-run lifts and counterexamples for L10331.

Finite domains and actual small-source trajectories are tested; the universal
initial inequality remains open. All computations use integer or rational arithmetic.
"""
from fractions import Fraction as F


def need(test, message):
    if not test:
        raise ValueError(message)


def state(a, b, e, f):
    c = max(1, 2*a-b+1)
    d = b+c-2*a
    P = 3**(a+b+2)
    C = 3**(b+1)*(2**(e-1)-1)+(2**(f-1)-1)*2**(b+e)
    M = 2**(b+c+e+f)
    v = -C*pow(P, -1, M) % M
    w, rem = divmod(P*v+C, M)
    vp, remp = divmod(3**(a+1)*v+2**(e-1)-1, 2**(b+e))
    need(rem == remp == 0 and min(v, vp, w) > 0 and v % 2 and vp % 2,
         'cofactor equations')
    return dict(a=a, b=b, c=c, d=d, e=e, f=f, P=P, C=C, M=M,
                v=v, vp=vp, w=w)


def energy(s, power):
    return F(3**(5*s['d'])*s['w']**power, 2**(5*s['d'])*s['v']**10)


def branches():
    counts = [0]*12
    growth = [0]*12
    worst = [F(0)]*12
    witnesses = [None]*12
    first_growth = [None]*12
    first_heavy_failure = None
    checked = 0
    for a in range(1, 65):
        for b in range(1, 2*a+1):
            for e in range(2, 9):
                for f in range(2, 9):
                    s = state(a, b, e, f)
                    t = state(a+1, b, e, f)
                    k, rem = divmod(3*t['v']-s['v'], s['M'])
                    need(rem == 0 and 0 <= k < 12, 'a-lift k')
                    need(4*t['w'] == s['w']+k*s['P'], 'a-lift quotient')
                    need(t['vp'] == s['vp']+k*3**(a+1)*2**(s['c']+f),
                         'same middle cofactor')
                    ratio = F(59049*s['v']**10*(s['w']+k*s['P'])**3,
                              64*(s['v']+k*s['M'])**10*s['w']**3)
                    counts[k] += 1
                    checked += 1
                    if ratio > 1:
                        growth[k] += 1
                        if first_growth[k] is None:
                            first_growth[k] = dict(old=s, new=t, ratio=str(ratio))
                    if ratio > worst[k]:
                        worst[k] = ratio
                        witnesses[k] = dict(old=s, new=t)
                    # The heavier quotient weight contracts for every k.
                    heavy = F(59049*s['v']**10*(s['w']+k*s['P'])**8,
                              65536*(s['v']+k*s['M'])**10*s['w']**8)
                    need(heavy <= F(59049, 65536), 'heavy a contraction')
                    if k:
                        need(heavy < F(59049, 65536), 'strict for positive k')
                        need(16*t['v'] >= 2**(b+e+f), 'positive branch is in safe region')
                        need(energy(t, 3) < 1, 'every positive branch lands below one')
                    if first_heavy_failure is None and energy(s, 8) > 1:
                        first_heavy_failure = dict(state=s, energy=str(energy(s, 8)))
    return dict(domain='1<=a<=64, 1<=b<=2a, 2<=e,f<=8', checked=checked,
                counts=counts, growing_branches=growth,
                largest_ratios=[str(r) for r in worst],
                first_growth=first_growth, witnesses=witnesses,
                heavy_initial_failure=first_heavy_failure)


def valuation2(x):
    need(x > 0, 'positive valuation argument')
    return (x & -x).bit_length()-1


def small_sources():
    checked = 0
    eligible = 0
    best = F(0)
    bestarg = None
    maxrun = None
    last_eligible_a = 0
    power = 3
    for a in range(1, 10001):
        power *= 3
        for v in range(1, 64, 2):
            checked += 1
            h = valuation2(power*v-1)
            e = h+1
            middle = power*v+2**h-1
            b = valuation2(middle)-e
            if b < 1:
                continue
            vp = middle >> (b+e)
            midpower = 3**(b+1)*vp
            f = valuation2(midpower-1)+1
            tail = midpower+2**(f-1)-1
            cmax = valuation2(tail)-f
            c0 = max(1, 2*a-b+1)
            if maxrun is None or b+cmax > maxrun['b']+maxrun['cmax']:
                maxrun = dict(a=a, v=v, b=b, cmax=cmax, e=e, f=f)
            if cmax < c0:
                continue
            s = state(a, b, e, f)
            need(s['v'] == v % s['M'], 'actual source residue')
            need(s['v'] == v, 'small source is least residue')
            eligible += 1
            last_eligible_a = a
            J = energy(s, 3)
            need(J <= 1, 'initial-energy counterexample')
            if J > best:
                best = J
                bestarg = s
    return dict(domain='1<=a<=10000, odd 1<=v<=63, actual next two descent rows',
                sources=checked, initial_candidates=eligible,
                last_eligible_a=last_eligible_a, maximum=str(best),
                argmax=bestarg, longest_later_runs=maxrun)


def check():
    result = dict(branches=branches(), small_sources=small_sources())
    br, small = result['branches'], result['small_sources']
    need(br['checked'] == 203840, 'complete first-run transition domain')
    need(br['growing_branches'][:2] == [16965,6671], 'growing branch counts')
    need(all(x == 0 for x in br['growing_branches'][2:]), 'other branches contract')
    need(br['counts'][1] == 16880, 'positive exceptional branch coverage')
    need(small['sources'] == 320000 and small['initial_candidates'] == 6, 'small-source coverage')
    need(small['last_eligible_a'] == 2, 'finite small-source domain')
    need(br['heavy_initial_failure']['energy'] == '106678698153984/41426511213649', 'heavy boundary witness')
    return result
