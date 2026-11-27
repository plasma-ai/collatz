"""Finite witnesses for L1462-L1463, signed controls, and seed identities.

Five hundred deterministic actual tapes supplement the written proofs.
"""

from math import gcd
import json
import random
from flint import fmpq, fmpq_mat
from . import chains as j, checks
from .checks import ck


def phi(j, h=3):
    a, r = divmod(j, h)
    return h * a * (a + 1) // 2 + r * (a + 1)


def odd(a):
    a = abs(a)
    return a >> j.v2(a) if a else 0


def prim_budget(ys):
    C = gcd(*ys)
    v = 1 << j.v2(C)
    for y in ys:
        v *= j.out(y // C)
    return v


def run_checks():
    result = {}
    ds = (1, 1, 1, 3)
    M = 65
    ms = j.banks(ds, M)
    j.check_orbit(ds, M)
    ts, K = j.compose(ds)
    fs, T = j.dyadic_image(ds)
    I, R, g = j.group_data(ts, M, [0, 2])
    joint = j.intersect_odd(fs, M, I, R)
    piv, q = j.eval_coords(fs, M)
    jp, jq = j.eval_coords(joint, M)
    content = gcd(*(abs(c) for f in joint for c in f))
    ck(
        (I, R, g, piv[0], q, jp[0], jq, content) == (25, 19, 1, 512, 10, 2560, 50, 5),
        'joint counterexample',
    )
    ck((7 * M + 57) == 512, 'primitive joint certificate')
    result['joint_counterexample'] = dict(
        depths=ds,
        M=M,
        banks=ms,
        I=I,
        R=R,
        g=g,
        original_eval=piv[0],
        original_kernel=q,
        joint_eval=jp[0],
        joint_kernel=jq,
        coefficient_content=content,
        primitive_form=[7, 57],
    )

    ds = (4, 4, 4, 4, 4)
    ts, K = j.compose(ds)
    varied = []
    for M in (42799, 169912111):
        ms = j.banks(ds, M)
        j.check_orbit(ds, M)
        ys = [ts[0] * M, ts[1] + ts[2], ts[3] + ts[4]]
        g = j.out(gcd(*ys))
        ck(g == gcd(ms[-1], 113), 'group gain')
        varied.append(dict(M=M, banks=ms, gain=g))
    ck([x['gain'] for x in varied] == [1, 113], 'M-dependent gain')
    result['multiple_carry_counterexample'] = dict(
        depths=ds, carry_groups=[[0, 1], [2, 3]], I=113, witnesses=varied
    )

    rnd = random.Random(1462)
    rank_two = 0
    gains = 0
    restarts = 0
    for _ in range(500):
        k = rnd.randrange(2, 6)
        ds = tuple(rnd.randrange(1, 8) for _ in range(k + 1))
        M, ms, ts, K = j.least_realizer(ds)
        fs, T = j.dyadic_image(ds)
        piv, q = j.eval_coords(fs, M)
        if q:
            G = rnd.sample(range(k), rnd.randrange(1, k + 1))
            I, R, g = j.group_data(ts, M, G)
            h, a = piv
            delta = M - R
            den = gcd(I, q * delta)
            e = den // gcd(den, h - a * delta)
            jj = j.intersect_odd(fs, M, I, R)
            pp, qq = j.eval_coords(jj, M)
            ck(pp[0] == h * e, 'exact joint ideal')
            ck(qq == q * I // den, 'exact joint kernel')
            universal = gcd(
                *(u * (M + t * 2 ** (K + 1)) + v for u, v in jj for t in (0, 1))
            )
            cont = gcd(*(abs(c) for f in jj for c in f))
            ck(
                odd(universal) == odd(cont),
                'universal odd modulus equals coefficient content',
            )
            rank_two += 1
        # Force initial bank divisible by 3, preserving the entire tape.
        shift = (-M * pow(2 ** (K + 1), -1, 3)) % 3
        M += shift * 2 ** (K + 1)
        ms = j.banks(ds, M)
        j.check_orbit(ds, M)
        ck(M % 3 == 0, 'initial bank divisible by three')
        for b in range(k - 1):
            rem = list(range(b + 1, k))
            for pp in j.partitions(rem):
                ys = [ts[0] * M + sum(ts[l + 1] for l in range(b + 1))] + [
                    sum(ts[l + 1] for l in G) for G in pp
                ]
                scale = 2 ** sum(d + 1 for d in ds[1 : b + 2])
                tsr, Kr = j.compose(ds[b + 1 :])
                ysr = [tsr[0] * ms[b + 1]] + [sum(tsr[l - b] for l in G) for G in pp]
                ck(ys == [scale * y for y in ysr], 'restart sums')
                ck(
                    prim_budget(ys) == scale * prim_budget(ysr),
                    'restart primitive budget',
                )
                restarts += 1
        # General partition gain, with prime powers retained exactly.
        for P in j.partitions(list(range(k + 1))):
            carry = [G for G in P if 0 not in G]
            if not carry:
                continue
            I = gcd(*(j.out(sum(ts[l] for l in G)) for G in carry))
            ys = [sum(ts[l] * (M if l == 0 else 1) for l in G) for G in P]
            ck(j.out(gcd(*ys)) == gcd(ms[-1], I), 'bank-carry gcd equality')
            if I > 1 and gains < 80:
                # Endpoint moves by 2*3^D for each allowed seed shift.
                slope = 2 * ts[0]
                for wanted in (1, I):
                    t = ((wanted - ms[-1]) * pow(slope, -1, I)) % I
                    Mp = M + t * 2 ** (K + 1)
                    msp = j.banks(ds, Mp)
                    yp = [sum(ts[l] * (Mp if l == 0 else 1) for l in G) for G in P]
                    ck(j.out(gcd(*yp)) == wanted, 'both extreme gains attained')
                    ck(gcd(msp[-1], I) == wanted, 'endpoint gain')
                gains += 1
    result['finite_counts'] = dict(
        joint_rank_two=rank_two, prefix_restarts=restarts, nontrivial_gain_pairs=gains
    )

    cycles = []
    for q, eta, seed in [
        (3, 1, 1),
        (3, -1, 1),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 1),
        (5, 1, 13),
    ]:
        x = seed
        xs = []
        while x not in xs:
            xs.append(x)
            x = (q * x + eta) // 2 if x % 2 else x // 2
            ck(x > 0, 'positive control orbit')
            ck(len(xs) < 100, 'short cycle')
        ck(x == seed, 'cycle closes')
        rows = []
        for x in xs:
            if x % 2 == 0:
                continue
            y = (q - 2) * x + eta
            if not y:
                continue  # 3x-1 fixed point is outside this chart.
            d = j.v2(y)
            m = y >> d
            xe = (q**d * m - eta) // (q - 2)
            ck(xe % 2 == 0, 'control run exit')
            g = j.v2(xe)
            xn = xe >> g
            yn = (q - 2) * xn + eta
            dn = j.v2(yn)
            mn = yn >> dn
            ck(2 ** (dn + g) * mn == q**d * m + eta * (2**g - 1), 'signed reset')
            ck((2**g - 1) % gcd(m, mn) == 0, 'signed adjacent gcd')
            if q == 5:
                ck((2**d * m - eta) % 3 == 0, '5x+1 state filter')
            rows.append([d, m, g, dn, mn])
        cycles.append(dict(q=q, offset=eta, seed=seed, states=xs, rows=rows))
    result['actual_controls'] = cycles

    # Exact repeated-depth seed decomposition and moment determinant valuation.
    mod = 2**220
    phi_checks = 0
    moment_checks = 0
    for h in (1, 2, 3):
        for d in (1, 2, 4):
            z = (2 ** (d + 1) * pow(3**d, -1, mod)) % mod
            r = (2 * pow(3, -1, mod)) % mod
            F = 0
            for l in range(250):
                F = (F + pow(z, l, mod) * pow(r, phi(l, h), mod)) % mod
                ck(phi(l + h, h) - phi(l, h) == l + h, 'shift identity')
            split = 0
            for b in range(h):
                for a in range(250):
                    split = (
                        split
                        + pow(z, h * a + b, mod)
                        * pow(r, h * a * (a + 1) // 2 + b * (a + 1), mod)
                    ) % mod
            ck(F == split, 'h-point decomposition')
            ds = [d + (j + h - 1) // h for j in range(90)]
            terms, K = j.compose(ds)
            ck(K >= 220, 'prefix seed precision')
            seed = (-sum(terms[1:]) * pow(terms[0], -1, mod)) % mod
            ck(seed == (-pow(3**d, -1, mod) * F) % mod, 'reset seed equals series')
            phi_checks += 1
        d = 1
        zq = fmpq(4, 3)
        qq = fmpq(3, 2)
        for n in range(1, 7):
            ww = [zq**l / qq ** phi(l, h) for l in range(h, h + n + 4)]
            xx = [zq**h / qq**l for l in range(h, h + n + 4)]
            moments = [
                sum((w * x**k for w, x in zip(ww, xx)), fmpq(0))
                for k in range(2 * n - 1)
            ]
            det = fmpq_mat([[moments[i + j] for j in range(n)] for i in range(n)]).det()
            expected = sum(
                2 * (h + i) + phi(h + i, h) + 2 * (n - 1 - i) * (2 * h + h + i)
                for i in range(n)
            )
            got = j.v2(int(det.numerator)) - j.v2(int(det.denominator))
            ck(got == expected, 'moment determinant unique-minimum valuation')
            moment_checks += 1
    ck(3**5 < 2**8 and 945 > 928, 'two-point Rochev threshold certificate')
    ck(17200 * 2 < 3 * 11913 and 3**2 > 2**3, 'three-point inspected threshold failure')
    result['series_counts'] = dict(
        seed_identities=phi_checks, moment_determinants=moment_checks
    )
    result['checks'] = checks.COUNT
    print(
        json.dumps(
            {k: v for k, v in result.items() if k != 'actual_controls'}, indent=2
        )
    )

    return result
