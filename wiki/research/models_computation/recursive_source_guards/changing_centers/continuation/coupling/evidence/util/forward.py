import json
import random
from .common import A0, DA, HERE, controller, native, need, update, word

def main():
    out = {}
    nchecks = 0
    for a, eps in ((3, 1), (3, -1), (5, 1)):
        for e in range(-6, 7):
            for c in range(-200, 201):
                for p in (0, 1):
                    got = update(e, c, p, a, eps)[:2] == (0, 0)
                    expected = (e, c) == (0, 0) or (e, c, p) == (1, eps, 1) or (e, c, p) == (-1, -eps, 0)
                    need('got == expected', got == expected)
                    nchecks += 1
    out['trap_preimages'] = nchecks
    panel = json.loads((HERE.parent / 'assets/forward.json').read_text())
    replays = []
    for row in panel:
        j = row['j']
        T, d = (row['t'], row['d'])
        A, N = (A0 + DA * j, 3 * (A0 + DA * j - 2) // 2)
        need('1 <= A + d < N - 1', 1 <= A + d < N - 1)
        modulus = 1 << T + 2
        source = word(pow(3, A, modulus), -10, T)
        donor = word(pow(3, A + d, modulus), -1, T)
        need('(source[0], source[1]) == (d + donor[0], donor[1])', (source[0], source[1]) == (d + donor[0], donor[1]))
        sp = word(pow(3, A, modulus), -10, T - 1)
        dp = word(pow(3, A + d, modulus), -1, T - 1)
        e = d + dp[0] - sp[0]
        u, v = (3 ** max(-e, 0), 3 ** max(e, 0))
        cnum = u * dp[1] - v * sp[1]
        need('cnum % (1 << T - 1) == 0', cnum % (1 << T - 1) == 0)
        c = cnum >> T - 1
        need('(e, c, source[2][-1]) in ((1, 1, 1), (-1, -1, 0))', (e, c, source[2][-1]) in ((1, 1, 1), (-1, -1, 0)))
        replays.append(dict(j=j, t=T, d=d, trap=[e, c, source[2][-1]]))
    out['original_replays'] = replays
    count = 0
    for A in range(4, 31):
        for B in range(1, A + 6):
            x, z, e = (3 ** A - 10, 3 ** B - 1, B - A)
            u, v = (3 ** max(-e, 0), 3 ** max(e, 0))
            c = u * z - v * x
            for _ in range(120):
                en, cn, q = update(e, c, x & 1)
                need('q == z & 1', q == z & 1)
                x, z = (native(x), native(z))
                e, c = (en, cn)
                need('3 ** max(-e, 0) * z == 3 ** max(e, 0) * x + c', 3 ** max(-e, 0) * z == 3 ** max(e, 0) * x + c)
                count += 1
    out['native_integer_steps'] = count
    for Y in range(1, 100, 4):
        for m in range(9):
            a, b = (3 ** m * Y - 1, 3 ** (m + 1) * Y - 1)
            need('(native(native(a)) == native(native(b))) == (m % 2 == 1)', (native(native(a)) == native(native(b))) == (m % 2 == 1))
    out['head_clock_counterexample'] = dict(heads=[1, 3], clock2=[1, 8])
    x, zs, states = (1, [2, 4], [(0, 1), (1, 1)])
    need('[native(z) for z in zs] == [1, 2] and native(x) == 2', [native(z) for z in zs] == [1, 2] and native(x) == 2)
    need('[update(e, c, x & 1)[:2] for e, c in states] == [(-1, 1), (0, 0)]', [update(e, c, x & 1)[:2] for e, c in states] == [(-1, 1), (0, 0)])
    out['minimum_height_counterexample'] = dict(source=x, donors=zs, states=states, heights=[1, 3], first_merger_clock=1)
    j, T = (37, 129)
    A, N = (A0 + DA * j, 3 * (A0 + DA * j - 2) // 2)
    x = (pow(3, A, 1 << T + 2) - 10) % (1 << T + 2)
    pairs = {d: (d, 10 * 3 ** d - 1 if d >= 0 else 10 - 3 ** (-d)) for d in range(-T, T + 1)}
    for t in range(T):
        need('all((s != (0, 0) for s in pairs.values()))', all((s != (0, 0) for s in pairs.values())))
        p = x & 1
        if t == T - 1:
            need('pairs[7] == (-1, -1) and p == 0', pairs[7] == (-1, -1) and p == 0)
            need('pairs[9] == (0, -2)', pairs[9] == (0, -2))
            out['actual_minimum_height_counterexample'] = dict(j=j, A=A, N=N, clock=t, source_parity=p, merging_donor=[7, -1, -1], height_two_donor=[9, 0, -2])
        pairs = {d: update(e, c, p)[:2] for d, (e, c) in pairs.items()}
        x = native(x)
    need('pairs[7] == (0, 0)', pairs[7] == (0, 0))
    need('1 <= A - T and A + T < N - 1', 1 <= A - T and A + T < N - 1)
    periodicity = []
    for t in range(4, 17):
        M = 1 << t
        vals = {pow(3, A0 + DA * j, M) for j in range(1 << t - 4)}
        need('vals == set(range(9, M, 16))', vals == set(range(9, M, 16)))
        periodicity.append(dict(t=t, period=1 << t - 4))
    out['periodicity'] = periodicity
    longest = (0, None)
    starts = [(e, c) for e in range(-10, 11) for c in range(-100, 101)]
    rng = random.Random(9284)
    starts += [(rng.randrange(-100, 101), rng.randrange(-(1 << 200), 1 << 200)) for _ in range(400)]
    for s in starts:
        bits = controller(*s)
        if len(bits) > longest[0]:
            longest = (len(bits), s)
    out['controller'] = dict(states=len(starts), longest=longest)
    controls = []
    for a, eps, x0, z0, T in ((3, -1, 5, 1, 33), (5, 1, 13, 1, 70), (5, 1, 17, 1, 70)):
        x, z, e, c = (x0, z0, 0, z0 - x0)
        states = []
        for t in range(T + 1):
            need('x != z and (e, c) != (0, 0)', x != z and (e, c) != (0, 0))
            if t in (0, T):
                states.append([t, x, z, e, c])
            e, c, q = update(e, c, x & 1, a, eps)
            need('q == z & 1', q == z & 1)
            x, z = (native(x, a, eps), native(z, a, eps))
        controls.append(dict(a=a, eps=eps, states=states))
    out['cycles'] = controls
    need('complete forward certificate domain', [r['j'] for r in panel] == list(range(400)))
    print('forward payments, native traps, controller and controls checked')
