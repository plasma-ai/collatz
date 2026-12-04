"""Exact detached-prefix repairs and adjacent nontrivial unit paths."""
from pathlib import Path
import json
from fractions import Fraction as F
from itertools import combinations
INPUTS = Path(__file__).resolve().parents[1] / 'assets/sources.json'

def require(condition, detail):
    if not condition:
        raise ValueError(detail)

def rho(w):
    n, e = (0, 0)
    for j, b in enumerate(w):
        n += 3 ** (len(w) - 1 - j) * 2 ** e
        e += b
    return n

def words(k, a):
    if a < k:
        return
    for cuts in combinations(range(1, a), k - 1):
        yield tuple((v - u for u, v in zip((0,) + cuts, cuts + (a,))))

def cycle(w, d):
    delta = 2 ** sum(w) - 3 ** len(w)
    n = F(d * rho(w), delta)
    start, row = (n, [])
    for b in w:
        require(n.denominator == 1 and n > 0 and n.numerator % 2, 'n.denominator == 1 and n > 0 and n.numerator % 2')
        row.append(int(n))
        require((3 * int(n) + d) % 2 ** b == 0, '(3 * int(n) + d) % 2 ** b == 0')
        n = (3 * n + d) / 2 ** b
    require(n == start, 'n == start')
    return row

def canonical(alpha, word):
    q = [0]
    for b, v in zip(alpha, word):
        q.append(q[-1] + v - b)
    require(q[-1] == 0, 'q[-1] == 0')
    q = [u - min(q) for u in q[:-1]]
    require(min(q) == 0 and max(q) <= sum(alpha) - len(alpha), 'min(q) == 0 and max(q) <= sum(alpha) - len(alpha)')
    return q

def carry_check(R, q, alpha, d):
    for i, b in enumerate(alpha):
        terms = (R[i], 2 * R[i], d * 2 ** q[i])
        end = 2 ** b * R[(i + 1) % len(R)]
        require(sum(terms) == end, 'sum(terms) == end')
        width = max(end.bit_length(), *(z.bit_length() for z in terms)) + 2
        carry = 0
        for bit in range(width + 1):
            z = carry + sum((n >> bit & 1 for n in terms))
            require(z % 2 == end >> bit & 1, 'z % 2 == end >> bit & 1')
            carry = z // 2
        require(carry == 0 and end >> width == 0, 'carry == 0 and end >> width == 0')

def audit_target(w, d, v, k, shift, m):
    xs, ys = (cycle(w, d), cycle(v, d))
    t, a = (len(v), sum(v))
    D, M = (2 ** a - 3 ** t, 2 ** a + 3 ** t)
    h = [sum((w[(i + j) % (2 * t)] for j in range(t))) - a for i in range(2 * t)]
    ell = [max(-u, 0) for u in h]
    alpha = [w[i] + ell[i] - ell[(i + 1) % (2 * t)] for i in range(t)]
    q = canonical(alpha, v)
    R = [2 ** b * y for b, y in zip(q, ys)]
    P = [2 ** ell[i] * xs[i] for i in range(2 * t)]
    U0 = P[0] - P[t]
    require(D * (P[0] + P[t]) == d * sum((3 ** (t - 1 - i) * 2 ** sum(alpha[:i]) * (2 ** ell[i] + 2 ** ell[i + t]) for i in range(t))), 'D * (P[0] + P[t]) == d * sum((3 ** (t - 1 - i) * 2 ** sum(alpha[:i]) * (2 ** ell[i] + 2 ** ell[i + t]) for i in range(t)))')
    require(M * U0 == d * sum((3 ** (t - 1 - i) * 2 ** sum(alpha[:i]) * (2 ** ell[i + t] - 2 ** ell[i]) for i in range(t))), 'M * U0 == d * sum((3 ** (t - 1 - i) * 2 ** sum(alpha[:i]) * (2 ** ell[i + t] - 2 ** ell[i]) for i in range(t)))')
    require(ys[0] == xs[0] + shift and shift != 0, 'ys[0] == xs[0] + shift and shift != 0')
    E = sum(w[:k])
    require(shift == 2 ** (E + 1) * m, 'shift == 2 ** (E + 1) * m')
    for j in range(k + 1):
        require(ys[j % t] - xs[j] == 3 ** j * 2 ** (E + 1 - sum(w[:j])) * m, 'ys[j % t] - xs[j] == 3 ** j * 2 ** (E + 1 - sum(w[:j])) * m')
    require(v[:k] == w[:k], 'v[:k] == w[:k]')
    caps = []
    for j in range(t):
        extreme = tuple((a - t + 1 if i == j else 1 for i in range(t)))
        qe = canonical(alpha, extreme)
        caps.append([F(d * 2 ** qe[i] * rho(extreme[i:] + extreme[:i]), D) for i in range(t)])
    C = [int(max((row[i] for row in caps))) for i in range(t)]
    require(all((1 <= n <= c for n, c in zip(R, C))), 'all((1 <= n <= c for n, c in zip(R, C)))')
    N = sum((3 ** (t - 1 - i) * 2 ** sum(alpha[:i]) * 2 ** q[i] for i in range(t)))
    charge = d * sum((3 ** (t - 1 - i) * 2 ** sum(alpha[:i]) * (2 ** q[i] - 2 ** ell[i]) for i in range(t))) - 2 ** a * U0
    require(d * N == D * R[0], 'd * N == D * R[0]')
    require(charge == D * (R[0] - P[0]) and charge != 0, 'charge == D * (R[0] - P[0]) and charge != 0')
    require(R[0] != P[0] and R[0] != P[t], 'R[0] != P[0] and R[0] != P[t]')
    require(R[0] - P[t] == R[0] - P[0] + U0, 'R[0] - P[t] == R[0] - P[0] + U0')
    carry_check(R, q, alpha, d)
    p = next((p for p in range(1, t + 1) if t % p == 0 and v == v[p:] + v[:p]))
    require(p < 2 * t and a * p // t < 2 * a, 'p < 2 * t and a * p // t < 2 * a')
    require(not set(xs).intersection(ys), 'not set(xs).intersection(ys)')
    require(len(set(xs)) == len(xs), 'len(set(xs)) == len(xs)')
    return dict(word=v, row=ys, shift=shift, kernel_parameter=m, preserved=k, source_row=xs, alpha=alpha, q=q, normalized=R, complete_envelope=C, source_endpoints=[P[0], P[t]], N=N, unit_residue=N % D, signed_charge=charge, primitive_odd=p, primitive_shortcut=a * p // t, carries='all edges through upper zero boundary')

def prefix_test(d, w, max_tail=3):
    xs = cycle(w, d)
    t, a = (len(w) // 2, sum(w) // 2)
    D, M = (2 ** a - 3 ** t, 2 ** a + 3 ** t)
    heights = [sum((w[(i + j) % (2 * t)] for j in range(t))) - a for i in range(2 * t)]
    require(t % 2 == 1 and a < 2 * t and (D > 0), 'declared odd-half source domain')
    require(len(set(xs)) == 2 * t, 'primitive source odd period')
    require(len({abs(h) for h in heights}) > 1, 'changing absolute half-height')
    require(d * rho(w) == D * M * xs[0], 'd * rho(w) == D * M * xs[0]')
    records = []
    for r in range(1, min(t, max_tail) + 1):
        k, trials, hits, feasible = (t - r, 0, [], 0)
        for phase in range(2 * t):
            wr, xr = (w[phase:] + w[:phase], xs[phase:] + xs[:phase])
            E = sum(wr[:k])
            A = a - E
            if A < r:
                continue
            feasible += 1
            n = 2 ** A * xr[0] - 3 ** r * xr[k]
            require(n == F(D * xr[0] - d * 3 ** r * rho(wr[:k]), 2 ** E), 'n == F(D * xr[0] - d * 3 ** r * rho(wr[:k]), 2 ** E)')
            require(n % 2, 'n % 2')
            native_tail = wr[k:t]
            B = sum(native_tail)
            h = B - A
            P, Q = (2 ** max(-h, 0) * xr[0], 2 ** max(h, 0) * xr[t])
            U, S = (P - Q, P + Q)
            require(n == d * rho(native_tail) + 2 ** min(A, B) * U, 'n == d * rho(native_tail) + 2 ** min(A, B) * U')
            require(U != 0 and M * abs(U) < D * S, 'U != 0 and M * abs(U) < D * S')
            if S <= M:
                require(abs(U) < D and U % D != 0, 'abs(U) < D and U % D != 0')
            for u in words(r, A):
                trials += 1
                delta = d * rho(u) - n
                v = wr[:k] + u
                integral = d * rho(v) % D == 0
                require(integral == (delta % (2 * D) == 0), 'integral == (delta % (2 * D) == 0)')
                if r == 1:
                    require(integral == (U % D == 0), 'integral == (U % D == 0)')
                if delta % (2 * D):
                    continue
                m = delta // (2 * D)
                b = 2 ** (E + 1) * m
                result = audit_target(wr, d, v, k, b, m)
                result.update(phase=phase, tail=u, E=E, A=A, n=n)
                hits.append(result)
        records.append(dict(tail_length=r, preserved=k, eligible_phases=feasible, tail_tests=trials, accepted=len(hits), closest=min(hits, key=lambda h: (abs(h['shift']), h['phase'], h['word'])) if hits else None, unit_accepted=sum((h['unit_residue'] == 0 for h in hits))))
    return dict(d=d, source_word=w, t=t, a=a, D=D, M=M, repairs=records)

def low(n):
    require(n > 0, 'n > 0')
    return n & -n

def path(start, length):
    n, row, w = (start, [start], [])
    for _ in range(length):
        z = 3 * n + 1
        b = low(z).bit_length() - 1
        n = z // 2 ** b
        w.append(b)
        row.append(n)
    return (row, tuple(w))

def phi_trace(start, alpha):
    n, row = (start, [start])
    for b in alpha:
        z = 3 * n + low(n)
        require(z % 2 ** b == 0, 'z % 2 ** b == 0')
        n = z // 2 ** b
        row.append(n)
    return row

def lifted_jumps():
    row, alpha = path(165, 17)
    x, y, t, a = (row[0], row[-1], len(alpha), sum(alpha))
    require(y == 167 and a == 27 and (y > x) and (min(row) > 1), 'y == 167 and a == 27 and (y > x) and (min(row) > 1)')
    require(2 ** a > 3 ** t, '2 ** a > 3 ** t')
    tests = []
    for k in (a + 1, a + 4, a + 12):
        n = 2 ** k * x
        first = phi_trace(n, alpha)
        second = phi_trace(n + x, alpha)
        require(first == [2 ** k * z for z in row], 'first == [2 ** k * z for z in row]')
        for j in range(t + 1):
            require(second[j] == 3 ** j * 2 ** (k - sum(alpha[:j])) * x + row[j], 'second[j] == 3 ** j * 2 ** (k - sum(alpha[:j])) * x + row[j]')
        require(first[-1] > n + x and second[-1] < n, 'first[-1] > n + x and second[-1] < n')
        require(min((z // low(z) for z in first)) > 1, 'min((z // low(z) for z in first)) > 1')
        require(all((z % 2 and z > 1 for z in second)), 'all((z % 2 and z > 1 for z in second))')
        require((first[-1], second[-1]) != (n + x, n), '(first[-1], second[-1]) != (n + x, n)')
        tests.append(dict(k=k, starts=[n, n + x], ends=[first[-1], second[-1]], first_row=first, second_row=second, exchanged_seam_defect=[first[-1] - (n + x), second[-1] - n]))
    return dict(base_row=row, alpha=alpha, t=t, a=a, minimum_odd_core=min(row), tests=tests)

def adjacent_nontrivial_jumps():
    original, old_alpha = path(165, 17)
    alpha = old_alpha[1:] + old_alpha[:1]
    physical, physical_word = path(31, 17)
    require(physical[-1] == 251 and physical_word[:-1] == alpha[:-1], 'physical[-1] == 251 and physical_word[:-1] == alpha[:-1]')
    require(physical_word[-1] == 1 and alpha[-1] == 4, 'physical_word[-1] == 1 and alpha[-1] == 4')
    t, a = (17, 27)
    require(all((sum(alpha[:j]) <= 2 * j for j in range(t + 1))), 'all((sum(alpha[:j]) <= 2 * j for j in range(t + 1)))')
    tests = []
    for k in (35, 39, 47):
        n = 31 * 2 ** k
        lower, upper = (phi_trace(n, alpha), phi_trace(n + 1, alpha))
        require(lower[:-1] == [2 ** k * z for z in physical[:-1]], 'lower[:-1] == [2 ** k * z for z in physical[:-1]]')
        require(lower[-1] == 251 * 2 ** (k - 3), 'lower[-1] == 251 * 2 ** (k - 3)')
        for j in range(t + 1):
            E = sum(alpha[:j])
            require(upper[j] == 3 ** j * 2 ** (k - E) * 31 + 2 ** (2 * j - E), 'upper[j] == 3 ** j * 2 ** (k - E) * 31 + 2 ** (2 * j - E)')
            require(low(upper[j]) == 2 ** (2 * j - E), 'low(upper[j]) == 2 ** (2 * j - E)')
        require(lower[-1] > n + 1 and upper[-1] < n, 'lower[-1] > n + 1 and upper[-1] < n')
        require(min((z // low(z) for z in lower)) == 31, 'min((z // low(z) for z in lower)) == 31')
        require(all((z // low(z) > 1 for z in upper)), 'all((z // low(z) > 1 for z in upper))')
        tests.append(dict(k=k, starts=[n, n + 1], ends=[lower[-1], upper[-1]], lower_row=lower, upper_row=upper, exchanged_seam_defect=[lower[-1] - (n + 1), upper[-1] - n]))
    cutoff = 200
    require((3 * cutoff + 1) ** t < 2 ** a * cutoff ** t, '(3 * cutoff + 1) ** t < 2 ** a * cutoff ** t')
    descents = []
    for start in range(3, cutoff, 2):
        z, steps = (start, 0)
        while z >= start:
            z = (3 * z + 1) // low(3 * z + 1)
            steps += 1
            require(steps <= 10000, 'steps <= 10000')
        descents.append((start, steps, z))
    return dict(alpha=alpha, physical_word=physical_word, physical_row=physical, tests=tests, minimum_odd_cutoff=cutoff, minimum_exclusions=descents, maximum_descent_steps=max((x[1] for x in descents)), unit_fixed_point_exists=False)

def run():
    cases = {(int(c['d']), tuple(c['word'])) for c in json.loads(INPUTS.read_text())['sources']}
    selected = [(d, w) for d, w in sorted(cases) if d in (59, 125, 251, 2617, 2741, 5063, 4371895)]
    base = next((w for d, w in selected if d == 4371895))
    selected.append((19 * 4371895, base))
    repairs = [prefix_test(d, w, 6 if d in (4371895, 83066005) else 3) for d, w in selected]
    jumps = lifted_jumps()
    adjacent = adjacent_nontrivial_jumps()
    out = dict(prefix_repairs=repairs, nontrivial_unit_jump=jumps, adjacent_nontrivial_unit_jump=adjacent)
    return out
