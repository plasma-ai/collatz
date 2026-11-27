"""Joint signed transfers and exact terminal gluing; author evidence only.

Every operation is replayed in the original integer row. Searches optimize
the stated two-direction slice, not arbitrary matrices or all endpoint factors.
"""

from fractions import Fraction as F
import importlib.util
import itertools
import json
import math
from pathlib import Path
import random

HERE = Path(__file__).resolve().parent
PHASE = HERE.parents[2]
OUTPUT = HERE.parent / 'output'


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


import residue_prices as old

vp, out, lg, require = old.vp, old.out, old.lg, old.require


def norm(ts, q=3):
    H, W, phi = old.norm(ts, q)
    return F(H, W), H, W, phi


def nondegenerate(ts):
    whole = ts + [-sum(ts)]
    return all(
        sum(sub) != 0
        for n in range(1, len(whole))
        for sub in itertools.combinations(whole, n)
    )


def gluing_formula(xs, C, q):
    """Attach C to an arbitrary nonzero signed subtotal S.

    Normalize the full gcd first. The terminal has a strictly later dyadic
    valuation than that full gcd, and a strictly earlier one than z.
    """
    S, z = sum(xs), sum(xs) + C
    require(S and z and C and all(xs), 'nonzero gluing terms')
    g = math.gcd(*xs, C)
    xs, C, S, z = [x // g for x in xs], C // g, S // g, z // g
    h = math.gcd(*xs)
    R = len(xs)
    M0 = max(abs(S), *map(abs, xs))
    M1 = max(abs(z), abs(C), *map(abs, xs))
    lhs, H1, _, _ = norm(xs + [C], q)
    rhs, H0, _, _ = norm(xs, q)
    exact = F(M1 * h * out(S, q), M0 * out(h, q) ** (R + 1) * out(C, q) * out(z, q))
    require(lhs == rhs * exact, 'full signed terminal gluing identity')
    require(H0 <= 2 * H1, 'subtotal primitive height bounded by twice full height')
    if vp(C, 2) <= 0 or vp(z, 2) <= vp(C, 2):
        return False
    b, N, c, nu = vp(C, 2), vp(z, 2), vp(C, q), vp(z, q)
    # This clause is needed. C and z need not attain the full q minimum.
    if nu != 0:
        return False
    require(vp(h, 2) == 0, 'late terminal leaves odd previous gcd')
    mu, s = vp(h, q), vp(S, q)
    require(s >= mu, 'subtotal contains the subgroup smooth gcd')
    if c:
        require(s == mu == 0, 'raised terminal phase leaves a unit subtotal')
    # The right side retains both the terminal dyadic reserve and its raised
    # q phase. Constants are uniform in signs and number of earlier terms.
    bound = (1 << (N - b)) + 2 * q**c
    E, D = out(z, q), out(C, q)
    sharp = (F(1 << (N - b), D) + F(2 * q**c, E)) / out(h, q) ** R
    require(
        lhs <= rhs * sharp,
        'signed terminal bound keeps both cofactors and the local gcd',
    )
    require(lhs <= rhs * bound, 'uniform signed terminal gluing upper bound')
    return True


def gluing_checks():
    rng = random.Random(829420)
    answer = {}
    for q in (3, 5):
        identities = bounds = 0
        for _ in range(10000):
            n = rng.randrange(2, 8)
            xs = [rng.randrange(-2000, 2001) for __ in range(n)]
            C = rng.randrange(-2000, 2001)
            if not all(xs) or not C or not sum(xs) or not (sum(xs) + C):
                continue
            bounds += gluing_formula(xs, C, q)
            identities += 1
        # Target the phase-raised and opposite-sign cases, including arbitrary
        # common outside factors and large local outside gcds.
        for N in range(3, 22):
            for b in range(1, N):
                for c in (0, 1, 2, 7):
                    for sign in (-1, 1):
                        C = sign * (1 << b) * q**c
                        z = (1 << N) * rng.choice([1, 7, 11, 13])
                        if z % q == 0:
                            continue
                        S = z - C
                        A = q ** rng.randrange(1, 12) * rng.choice([1, 7, -11])
                        if A == S or S == 0:
                            continue
                        factor = (
                            rng.choice([1, 7, 11])
                            * (1 << rng.randrange(5))
                            * q ** rng.randrange(5)
                        )
                        bounds += gluing_formula(
                            [A * factor, (S - A) * factor], C * factor, q
                        )
                        identities += 1
        answer[str(q)] = dict(identities=identities, bounds=bounds)
    return answer


def fixture(name, completed=False):
    base = PHASE / 'evidence/arithmetic.py'
    a = module('press_arithmetic', base)
    rows = a.fixture(name)
    B0, Bn, N, O, ts = a.prefix(rows, len(rows))
    xs, z = [3**O * B0] + ts, Bn << N
    require(sum(xs) == z, 'complete retained integer fixture')
    if completed:
        ell, K = max(a.c.runs(Bn - 1), key=lambda pair: pair[1] - pair[0])
        D = (1 << ell) - 1 - ((Bn - 1) % (1 << ell))
        xs += [D << N]
        z = (Bn + D) << N
        require(sum(xs) == z and vp(z, 2) == N + K, 'whole terminal block completion')
        N = vp(z, 2)
    return xs, z, N


def candidates(w0, Q, P, R, T, C, q, coprime=1):
    """Nearest admissible progression points at both roots, with zero-sum
    degeneracies excluded. At most four forbidden isolated points occur.
    """
    starts = [(-w0) // Q, (R - P * w0) // (P * Q)]
    answer = set()
    for k in starts:
        for direction, first in ((-1, k), (1, k + 1)):
            for j in range(4096 if coprime != 1 else 9):
                w = w0 + (first + direction * j) * Q
                if (
                    w
                    and w % q
                    and math.gcd(w, coprime) == 1
                    and P * w != T
                    and P * w != -C
                    and P * w != R
                ):
                    answer.add(w)
                    break
            else:
                raise ValueError('nearest-point finite exclusion guard')
    return answer


def coupled(xs, z, q, G, r, sign, label, phase_cap=None, direction_index=-2):
    """Y0=y0+a*tA, Y2=y2-b*tB, Y1=z-Y0-Y2.

    y0 is the unsplit original source, tA and tB are the last two original
    tolls by default; another original middle toll may be selected.
    Prescribe Y2=sign*G*q**nu*2**b*q**r*W2. All other coefficients
    and the entire residual Y1 are retained. For each r this exhausts the
    chosen source-phase interval and every integer a with the declared G. The infinite tail is an
    upper bound, not necessarily an attained optimum.
    """
    require(
        0 < direction_index % len(xs) < len(xs) - 1,
        'transfer is an original middle toll',
    )
    y0, tA, tB = xs[0], xs[direction_index], xs[-1]
    nu = vp(z, q)
    require(vp(tB, q) == nu and vp(y0, q) >= vp(tA, q) >= nu, 'original phase order')
    require(vp(tB, 2) > vp(tA, 2) >= 0 and vp(z, 2) > vp(tB, 2), 'terminal clock order')
    require(vp(y0, 2) == 0, 'source is odd')
    require(out(z, q) % G == 0, 'prescribed endpoint factor')
    E = out(z, q) // G
    # The second direction may have nonunit outside content (notably the CRT
    # completion). Its least required outside multiplier stays in the row.
    W2 = out(tB, q) // math.gcd(G, out(tB, q))
    nu_factor = q**nu
    N, b = vp(z, 2), vp(tB, 2)
    C = sign * (1 << b) * q**r * W2
    T = (1 << N) * E
    R = T - C
    if not R:
        return dict(
            label=label, feasible=False, reason='identically degenerate subtotal'
        )
    pmin = vp(tA, q) - nu
    Q0 = abs(tA) // q ** vp(tA, q)
    u0 = y0 // q ** vp(tA, q)
    d = math.gcd(G, Q0)
    if u0 % d:
        return dict(
            label=label, feasible=False, reason='source congruence incompatible with G'
        )
    Q = Q0 // d
    w0 = (u0 // d) * pow(G // d, -1, Q) % Q
    if Q & 1:
        if not w0 & 1:
            w0 += Q
        Q *= 2
    if not w0 & 1:
        return dict(
            label=label,
            feasible=False,
            reason='source congruence forces even coefficient',
        )
    guard = math.gcd(E, W2)
    if math.gcd(w0, Q, guard) > 1:
        return dict(
            label=label,
            feasible=False,
            reason='prescribed entire outside gcd is infeasible',
        )
    invq = pow(q, -1, Q)
    P = q**pmin
    target = 2 * max(T, abs(C), abs(R))
    cap = pmin
    tail_power = P
    while tail_power < target:
        cap += 1
        tail_power *= q
    complete_tail = phase_cap is None or phase_cap >= cap
    if phase_cap is not None:
        cap = min(cap, phase_cap)
    best = None
    count = 0
    for h in range(pmin, cap + 1):
        if h >= 1:
            for w in candidates(w0, Q, P, R, T, C, q, guard):
                A = P * w
                B = R - A
                M = max(T, abs(C), abs(A), abs(B))
                num, den = M, E * abs(w) * abs(B) * W2
                require(B % 2 and B % q, 'middle residual has no hidden smooth content')
                if best is None or num * best[1] > best[0] * den:
                    best = num, den, h, w, A, B
                count += 1
        P *= q
        w0 = w0 * invq % Q
    require(best is not None, 'nonempty declared phase slice')
    num, den, h, w, A, B = best
    Y0, Y1, Y2 = [G * nu_factor * v for v in (A, B, C)]
    require(
        (Y0 - y0) % tA == 0 and (tB - Y2) % tB == 0,
        'both original integer transfers exist',
    )
    a, bb = (Y0 - y0) // tA, (tB - Y2) // tB
    require(
        Y1 == sum(xs[1:-1]) - a * tA + bb * tB, 'full middle quotient reconstructed'
    )
    require(sum((Y0, Y1, Y2)) == z, 'one fixed source and endpoint')
    require(nondegenerate([Y0, Y1, Y2]), 'whole compressed row nondegenerate')
    require(math.gcd(Y0, Y1, Y2) == G * nu_factor, 'full gcd exactly as prescribed')
    actual, H, W, phi = norm([Y0, Y1, Y2], q)
    require(actual == F(num, den), 'same full primitive norm')
    require(gluing_formula([Y0, Y1], Y2, q), 'winner fits signed gluing inequality')
    oldratio, _, _, oldphi = norm(xs, q)
    rec = dict(
        label=label,
        q=q,
        N=N,
        b=b,
        phase_r=r,
        terminal_sign=sign,
        direction_index=direction_index % len(xs),
        captured_out_bits=lg(G),
        endpoint_cofactor_bits=lg(E),
        terminal_required_out_bits=lg(W2),
        phase_min=max(1, pmin),
        phase_cap=cap,
        complete_source_phase_tail=complete_tail,
        source_best_phase=h,
        candidate_checks=count,
        Phi=phi,
        original_Phi=oldphi,
        gain=phi - oldphi,
        logH=lg(H),
        outside_cost_bits=lg(W),
        lift_out_bits=sum(lg(out(v, q)) for v in (a, bb) if v),
        a_hex=hex(a),
        b_hex=hex(bb),
        w_hex=hex(w),
        transformed_hex=[hex(v) for v in (Y0, Y1, Y2)],
        norm_hex=[hex(H), hex(W)],
    )
    if complete_tail:
        rec['all_source_phases_upper_Phi'] = max(phi, 1.0)
    return rec


def coupled_checks(mode):
    records = []
    if mode in ('fixtures', 'early', 'completed', 'completed_early'):
        for name in ('deep', 'crt'):
            xs, z, N = fixture(name, completed=mode.startswith('completed'))
            Gfull = out(z)
            factors = [Gfull]
            if name == 'deep' and not mode.startswith('completed'):
                require(Gfull % 26827 == 0, 'retained nontrivial endpoint factor')
                if mode == 'fixtures':
                    factors += [Gfull // 26827, 26827]
            elif mode == 'fixtures':
                factors += [1]
            K = N - vp(xs[-1], 2)
            direction = 1 if mode.endswith('early') else -2
            pmin = vp(xs[direction], 3) - vp(z, 3)
            rgrid = {1, K, max(1, N // 2)}
            if mode.endswith('early'):
                resonance = max(1, pmin - int(vp(xs[-1], 2) / math.log2(3)))
                rgrid.update([resonance, resonance + 1])
            for G in factors:
                for r in sorted(rgrid):
                    for sign in (-1, 1):
                        rec = coupled(
                            xs, z, 3, G, r, sign, name, direction_index=direction
                        )
                        records.append(rec)
                        write('coupled_' + mode, records)
                        print(
                            json.dumps(
                                {k: v for k, v in rec.items() if 'hex' not in k}
                            ),
                            flush=True,
                        )
    elif mode == 'small':
        rng = random.Random(9182)
        # The optimizer's nearest-point reduction is checked independently
        # against all progression coefficients in a broad finite interval.
        tested = 0
        for q in (3, 5):
            for Q in range(2, 24, 2):
                if Q % q == 0:
                    continue
                for w0 in range(1, Q, 2):
                    for _ in range(20):
                        N = rng.randrange(3, 12)
                        b = rng.randrange(1, N)
                        r, h = rng.randrange(1, 8), rng.randrange(1, 8)
                        T = 1 << N
                        C = rng.choice([-1, 1]) * (1 << b) * q**r
                        R = T - C
                        P = q**h
                        if not R:
                            continue

                        def value(w):
                            if not w or w % q == 0 or P * w in (T, -C, R):
                                return F(0)
                            B = R - P * w
                            return F(max(T, abs(C), abs(P * w), abs(B)), abs(w * B))

                        best = max(value(w) for w in candidates(w0, Q, P, R, T, C, q))
                        for k in range(-80, 81):
                            w = w0 + k * Q
                            require(
                                value(w) <= best,
                                'independent nearest-point optimizer check',
                            )
                            if value(w):
                                require(
                                    value(w) == norm([P * w, R - P * w, C], q)[0],
                                    'independent integer norm',
                                )
                            tested += 1
        records = dict(comparisons=tested)
    elif mode == 'controls':
        for q, sign, seed, length in [(3, -1, 10, 30), (5, 1, 8, 40)]:
            x = seed
            y = (q - 2) * x + sign
            source = y
            ts = []
            for n in range(length):
                require(y == (q - 2) * x + sign, 'one control source chart')
                if x & 1:
                    x = (q * x + sign) // 2
                    source *= q
                    ts = [q * t for t in ts]
                else:
                    x //= 2
                    ts.append(sign * (1 << n))
                y = (q - 2) * x + sign
                require(
                    source + sum(ts) == (y << (n + 1)), 'every actual control letter'
                )
                require((y - sign) % (q - 2) == 0, 'control source lattice')
            xs = [source] + ts
            z = sum(xs)
            for direction in (1, -2):
                for r in (1, 3, 10, length // 2):
                    for terminal_sign in (-1, 1):
                        rec = coupled(
                            xs,
                            z,
                            q,
                            out(z, q),
                            r,
                            terminal_sign,
                            f'control {q}x{sign:+}',
                            direction_index=direction,
                        )
                        records.append(rec)
        # Reuse the affine construction, not a detached statement of Delta.
        bank = old.bank_free_checks()
        records = dict(rows=records, affine_diagnostic=bank['seed_seven'])
    else:
        raise ValueError(mode)
    return records


def write(mode, result):
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / f'{mode}.json').write_text(json.dumps(result, indent=2) + '\n')
