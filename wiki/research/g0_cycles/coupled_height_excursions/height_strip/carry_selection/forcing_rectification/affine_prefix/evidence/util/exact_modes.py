"""Exact source denominators, affine roots, native targets and signed controls."""
from pathlib import Path
import json
from fractions import Fraction
from itertools import combinations
from math import gcd
INPUTS = Path(__file__).resolve().parents[1] / 'assets/sources.json'

def require(condition, detail):
    if not condition:
        raise ValueError(detail)

def rho(word, multiplier=3):
    r, prefix = (0, 0)
    for i, e in enumerate(word):
        r += multiplier ** (len(word) - 1 - i) * 2 ** prefix
        prefix += e
    return r

def words(t, a):
    for cuts in combinations(range(1, a), t - 1):
        yield tuple((y - x for x, y in zip((0,) + cuts, cuts + (a,))))

def v2(n):
    require(n > 0, 'n > 0')
    return (n & -n).bit_length() - 1

def canonical(alpha, word):
    q = [0]
    for b, e in zip(alpha, word):
        q.append(q[-1] + e - b)
    require(q[-1] == 0, 'q[-1] == 0')
    q = [n - min(q) for n in q[:-1]]
    require(min(q) == 0 and max(q) <= sum(alpha) - len(alpha), 'min(q) == 0 and max(q) <= sum(alpha) - len(alpha)')
    return q

def check_carries(R, q, alpha, d):
    for i, b in enumerate(alpha):
        terms = (R[i], 2 * R[i], d * 2 ** q[i])
        wanted = 2 ** b * R[(i + 1) % len(R)]
        width = max(wanted.bit_length(), *(x.bit_length() for x in terms)) + 2
        carry = 0
        for bit in range(width + 1):
            s = carry + sum((x >> bit & 1 for x in terms))
            require(s % 2 == wanted >> bit & 1, 's % 2 == wanted >> bit & 1')
            carry = s // 2
        require(carry == 0 and wanted >> width == 0, 'carry == 0 and wanted >> width == 0')

def decode(numerator, t, a):
    """Unique positive t-word, total a, with this rho, or exact obstruction.

    rho(e_0,...)=3^(t-1)+2^e_0*rho(tail), with odd tail.
    The last exponent is fixed by the total and absent from rho.
    """
    if numerator.denominator != 1:
        return {'ok': False, 'reason': 'nonintegral coefficient', 'value': str(numerator)}
    n = numerator.numerator
    remaining, prefix = (a, [])
    for length in range(t, 1, -1):
        delta = n - 3 ** (length - 1)
        if delta <= 0:
            return {'ok': False, 'reason': 'nonpositive residual', 'prefix': prefix, 'residual': delta}
        e = v2(delta)
        if e == 0 or e > remaining - length + 1:
            return {'ok': False, 'reason': 'exponent budget', 'prefix': prefix, 'next': e, 'remaining': remaining, 'length': length}
        prefix.append(e)
        n = delta // 2 ** e
        remaining -= e
    if n != 1 or remaining < 1:
        return {'ok': False, 'reason': 'terminal coefficient', 'prefix': prefix, 'residual': n, 'last': remaining}
    w = tuple(prefix + [remaining])
    require(rho(w) == numerator and len(w) == t and (sum(w) == a), 'rho(w) == numerator and len(w) == t and (sum(w) == a)')
    return {'ok': True, 'word': w}

def source(d, w):
    total, K = (sum(w), len(w))
    delta = 2 ** total - 3 ** K
    if K % 2 or total % 2 or delta <= 0:
        return None
    x0 = Fraction(d * rho(w), delta)
    if x0.denominator != 1:
        return None
    x, xs = (x0, [])
    for e in w:
        require(x.denominator == 1 and x.numerator % 2 and (x > 0), 'x.denominator == 1 and x.numerator % 2 and (x > 0)')
        xs.append(int(x))
        x = (3 * x + d) / 2 ** e
    require(x == x0, 'x == x0')
    return xs

def F(n, alpha):
    value = 3 * n + (n & -n)
    if value % 2 ** alpha:
        return None
    return value // 2 ** alpha

def path(n, alpha):
    trace = [n]
    for b in alpha:
        n = F(n, b)
        if n is None:
            return None
        trace.append(n)
    return trace

def actual_cycle(m, d, x0):
    x, w, xs = (x0, [], [])
    for _ in range(100):
        require(x and x % 2, 'x and x % 2')
        xs.append(x)
        raw = m * x + d
        require(raw != 0, 'raw != 0')
        e = v2(abs(raw))
        require(e >= 1, 'e >= 1')
        w.append(e)
        x = raw // 2 ** e
        if x == x0:
            return dict(m=m, d=d, start=x0, values=xs, word=w, odd_period=len(w), total=sum(w))
        require(x not in xs, 'x not in xs')
    raise AssertionError('control did not close')

def run():
    cases = {(int(c['d']), tuple(c['word'])) for c in json.loads(INPUTS.read_text())['sources']}
    rows = []
    for d, w in sorted(cases):
        xs = source(d, w)
        if xs is None:
            continue
        t, a = (len(w) // 2, sum(w) // 2)
        T, c = (2 ** a, 3 ** t)
        D, M = (T - c, T + c)
        common = d
        for x in xs:
            common = gcd(common, x)
        dr = d // common
        xr = [x // common for x in xs]
        require(all((gcd(x, dr) == 1 for x in xr)), 'all((gcd(x, dr) == 1 for x in xr))')
        require(gcd(D, M) == 1 and D * M % dr == 0, 'gcd(D, M) == 1 and D * M % dr == 0')
        dD, dM = (gcd(dr, D), gcd(dr, M))
        require(dD * dM == dr, 'dD * dM == dr')
        h = [sum((w[(i + j) % len(w)] for j in range(t))) - a for i in range(len(w))]
        P = [2 ** max(-h[i], 0) * xr[i] for i in range(len(w))]
        Q = P[t:] + P[:t]
        Su = [Fraction(p + q, dr) for p, q in zip(P, Q)]
        Uu = [Fraction(p - q, dr) for p, q in zip(P, Q)]
        require(all((s.denominator == dD for s in Su)), 'all((s.denominator == dD for s in Su))')
        require(all((u.denominator == dM for u in Uu)), 'all((u.denominator == dM for u in Uu))')
        all_root_failures = []
        for i in range(len(w)):
            wi = w[i:] + w[:i]
            kplus = Fraction(d * rho(wi), M)
            kminus = Fraction(d * rho(wi), D)
            require(kplus == D * xs[i] and kminus == M * xs[i], 'kplus == D * xs[i] and kminus == M * xs[i]')
            require(M * kplus == d * rho(wi), 'M * kplus == d * rho(wi)')
            require(D * kminus == d * rho(wi), 'D * kminus == d * rho(wi)')
            result = decode(kplus / d, t, a)
            if all((w != w[p:] + w[:p] for p in range(1, len(w)) if len(w) % p == 0)):
                require(not result['ok'], "not result['ok']")
            all_root_failures.append(result)
        row = dict(d=d, reduced=dr, t=t, a=a, D=D, M=M, denominator_S=dD, denominator_U=dM, source_x0=xs[0], half_root_offset=D * xs[0], unit_offset=str(Fraction(rho(w), M)), first_root_failure=all_root_failures[0], all_phase_factorizations=sum((r['ok'] for r in all_root_failures)))
        if d in (59, 2741, 2617):
            target_words, translated = ([], [])
            for v in words(t, a):
                nr = rho(v)
                decoded = decode(Fraction(nr), t, a)
                require(decoded['ok'] and tuple(decoded['word']) == v, "decoded['ok'] and tuple(decoded['word']) == v")
                y = Fraction(d * nr, D)
                if y.denominator == 1:
                    shift = int(y) - xs[0]
                    require(D * xs[0] + D * shift == d * nr, 'D * xs[0] + D * shift == d * nr')
                    z, zs = (y, [])
                    for e in v:
                        require(z.denominator == 1 and z.numerator % 2 and (z > 0), 'z.denominator == 1 and z.numerator % 2 and (z > 0)')
                        zs.append(int(z))
                        z = (3 * z + d) / 2 ** e
                    require(z == y, 'z == y')
                    require(not set(xs).intersection(zs), 'not set(xs).intersection(zs)')
                    p = next((p for p in range(1, t + 1) if t % p == 0 and v == v[p:] + v[:p]))
                    require(p < len(w) and a * p // t < sum(w), 'p < len(w) and a * p // t < sum(w)')
                    target_words.append(v)
                    translated.append((abs(shift), shift, v, zs, p))
            row['native_half_words'] = len(target_words)
            row['unit_half_words'] = sum((rho(v) % D == 0 for v in words(t, a)))
            if translated:
                _, shift, v, zs, p = min(translated)
                ell = [max(-u, 0) for u in h]
                alpha = [w[i] + ell[i] - ell[(i + 1) % len(w)] for i in range(t)]
                q = canonical(alpha, v)
                R = [2 ** b * z for b, z in zip(q, zs)]
                check_carries(R, q, alpha, d)
                extremes = []
                for j in range(t):
                    ve = tuple((a - t + 1 if j == i else 1 for i in range(t)))
                    qe = canonical(alpha, ve)
                    extremes.append([Fraction(d * 2 ** qe[i] * rho(ve[i:] + ve[:i]), D) for i in range(t)])
                C = [int(max((ex[i] for ex in extremes))) for i in range(t)]
                require(all((1 <= n <= b for n, b in zip(R, C))), 'all((1 <= n <= b for n, b in zip(R, C)))')
                coeffs, prefix = ([], 0)
                for i, b in enumerate(alpha):
                    coeffs.append(3 ** (t - 1 - i) * 2 ** prefix)
                    prefix += b
                N = sum((cj * 2 ** b for cj, b in zip(coeffs, q)))
                require(d * N % D == 0, 'd * N % D == 0')
                Pn = [2 ** ell[i] * xs[i] for i in range(len(w))]
                Qn0 = Pn[t]
                U0 = Pn[0] - Qn0
                charge = d * sum((cj * (2 ** b - 2 ** e) for cj, b, e in zip(coeffs, q, ell))) - T * U0
                require(charge == D * (R[0] - Pn[0]) and charge != 0, 'charge == D * (R[0] - Pn[0]) and charge != 0')
                require(R[0] != Pn[0] and R[0] != Qn0, 'R[0] != Pn[0] and R[0] != Qn0')
                require(R[0] - Qn0 == R[0] - Pn[0] + U0, 'R[0] - Qn0 == R[0] - Pn[0] + U0')
                row['closest_native_translation'] = dict(shift=shift, word=v, row=zs, alpha=alpha, q=q, normalized=R, complete_envelope=C, N=N, unit_residue=N % D, signed_charge=charge, source_endpoints=[Pn[0], Qn0], primitive_odd=p, primitive_shortcut=a * p // t, upper_carries='checked through zero')
            else:
                row['closest_native_translation'] = None
        rows.append(row)
    alpha = (2, 1, 2)
    jumps = []
    for k in range(4, 21):
        p, q = (2 ** k, 2 ** k + 1)
        pp, qp = (path(p, alpha), path(q, alpha))
        require(pp and qp and (pp[-1] > q) and (qp[-1] <= p), 'pp and qp and (pp[-1] > q) and (qp[-1] <= p)')
        require(pp[-1] - qp[-1] > Fraction(27, 32) * (q - p), 'pp[-1] - qp[-1] > Fraction(27, 32) * (q - p)')
        require(pp[-1] == 2 ** (k + 1), 'pp[-1] == 2 ** (k + 1)')
        if k >= 5:
            require(qp[-1] == 27 * 2 ** (k - 5) + 2, 'qp[-1] == 27 * 2 ** (k - 5) + 2')
        jumps.append(dict(k=k, first=pp, second=qp))
    empty_cell = [{'word': v, 'rho': rho(v), 'mod_D': rho(v) % 5} for v in words(3, 5)]
    require(len(empty_cell) == 6 and all((r['mod_D'] for r in empty_cell)), "len(empty_cell) == 6 and all((r['mod_D'] for r in empty_cell))")
    result = dict(sources=rows, unit_jumps=jumps, empty_3_5=empty_cell)
    controls = [actual_cycle(m, d, x) for m, d, x in [(3, -1, 5), (3, -1, 17), (3, 1, -1), (3, 1, -5), (3, 1, -17), (5, 1, 13), (5, 1, 17)]]
    require(all((c['odd_period'] % 2 or c['total'] % 2 for c in controls)), "all((c['odd_period'] % 2 or c['total'] % 2 for c in controls))")
    type_I_trivial = actual_cycle(3, 7, 5)
    require(type_I_trivial['word'] == [1, 3], "type_I_trivial['word'] == [1, 3]")
    require(gcd(7, 2 ** 2 - 3) == 1 and (3 * 1 + 1) // 4 == 1, 'gcd(7, 2 ** 2 - 3) == 1 and (3 * 1 + 1) // 4 == 1')
    result['scope_controls'] = controls
    result['type_I_trivial_half_outside_scope'] = type_I_trivial
    return result
