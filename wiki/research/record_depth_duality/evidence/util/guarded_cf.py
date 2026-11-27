"""Exact composition tests for the full mechanical guarded maps.

This does not extend the existing endpoint census. Complete branch lists
are used only through 12 blocks (five for multiplier five); larger
continued-fraction blocks are represented by their exact factor DAG.
"""

from __future__ import annotations

import json
from bisect import bisect_right
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path

from .native import require


def floor_log2_ratio(x):
    n, d = x.numerator, x.denominator
    k = n.bit_length() - d.bit_length()
    if k >= 0:
        return k - (n < (d << k))
    return k - ((n << -k) < d)


def driver(a, q, phase=F(1)):
    require(1 <= phase < 2, '1 <= phase < 2')
    s = [floor_log2_ratio(phase * a**j) for j in range(q + 1)]
    return tuple(s[j + 1] - s[j] for j in range(q))


def phase_after(a, word, phase=F(1)):
    ans = phase * a ** len(word) / 2 ** sum(word)
    require(1 <= ans < 2, '1 <= ans < 2')
    return ans


def factors(a, q):
    # A rational t=2^theta labels a rotation phase. All breakpoints
    # t=2^ceil(j log2 a)/a^j are rational; no floating-point guards.
    cuts = [F(1), F(2)]
    cuts += [F(2 ** ((a**j).bit_length()), a**j) for j in range(1, q + 1)]
    cuts.sort()
    ans = [
        (left, right, driver(a, q, (left + right) / 2))
        for left, right in zip(cuts, cuts[1:])
    ]
    require(
        len({w for _, _, w in ans}) == q + 1, 'len({w for _, _, w in ans}) == q + 1'
    )
    return ans


@dataclass(frozen=True)
class FullMap:
    a: int
    word: tuple
    corrections: tuple

    @property
    def p(self):
        return 2 ** sum(self.word)

    @property
    def modulus(self):
        return self.a ** len(self.word)

    def classes(self, sign=1):
        inv = pow(self.p, -1, self.modulus)
        return sorted(
            ((sign * r * inv) % self.modulus or self.modulus, r)
            for r in self.corrections
        )

    def least(self, sign=1):
        return self.classes(sign)[0][0]


def atom(a, e):
    return FullMap(a, (e,), tuple(2**j for j in range(e)))


def concatenate(u, v):
    require(u.a == v.a, 'u.a == v.a')
    corrections = tuple(
        sorted(v.p * r + u.modulus * s for r in u.corrections for s in v.corrections)
    )
    require(
        len(set(corrections)) == len(corrections),
        'len(set(corrections)) == len(corrections)',
    )
    return FullMap(u.a, u.word + v.word, corrections)


def complete_map(a, word):
    ans = FullMap(a, (), (0,))
    for e in word:
        ans = concatenate(ans, atom(a, e))
    return ans


def direct(a, sign, z, word):
    states = [z]
    digits = []
    for e in word:
        allowed = {2**j for j in range(e)}
        d = (sign * 2**e * z) % a
        if d not in allowed:
            return None
        z = (2**e * z - sign * d) // a
        require(z > 0, 'z > 0')
        states.append(z)
        digits.append(d)
    return states, digits


def original_minimum(fmap, sign):
    # Include the two initial odd inverses, not a reset at a block boundary.
    a = fmap.a
    p = 4 * fmap.p
    mod = a * a * fmap.modulus
    correction = lambda r: fmap.p * (a + 2) + a * a * r
    out = []
    for r in fmap.corrections:
        rr = correction(r)
        y = sign * rr * pow(p, -1, mod) % mod or mod
        # Native positive is enough for plus. For minus, directly shift
        # above the exact strict-record threshold, retaining every bit.
        if sign == -1:
            z0 = (4 * y + a + 2) // (a * a)
            states, digits = direct(a, sign, z0, fmap.word)
            inverse_bits = [1, 1]
            for e, d in zip(fmap.word, digits):
                inverse_bits += (
                    [0] * (e - 1 - (d.bit_length() - 1))
                    + [1]
                    + [0] * (d.bit_length() - 1)
                )
            rbit, k, n, threshold = 0, 0, 0, F(0)
            for b in inverse_bits:
                rbit = 2 * rbit + b * a**k
                k += b
                n += 1
                threshold = max(threshold, F(rbit, a**k - 2**n))
            if y <= threshold:
                y += mod * (
                    (threshold.numerator // threshold.denominator - y) // mod + 1
                )
        out.append(y)
    return min(out)


def cf_convergents(a, count=8):
    def log_interval(n, terms=40):
        t = F(n - 1, n + 1)
        lower = 2 * sum((t ** (2 * j + 1) / F(2 * j + 1) for j in range(terms)), F(0))
        remainder = 2 * t ** (2 * terms + 1) / (F(2 * terms + 1) * (1 - t * t))
        return lower, lower + remainder

    alo, ahi = log_interval(a)
    blo, bhi = log_interval(2)
    low, high = alo / bhi, ahi / blo
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    out = []
    for _ in range(count):
        b = low.numerator // low.denominator
        require(
            b == high.numerator // high.denominator,
            'b == high.numerator//high.denominator',
        )
        p, q = b * pm1 + pm2, b * qm1 + qm2
        out.append((p, q, b))
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
        low, high = 1 / (high - b), 1 / (low - b)
    return out


def cf_dag(a, convergents):
    """All phase cells and their correct, phase-shifted children."""
    cells = {q: factors(a, q) for _, q, _ in convergents}
    decomposition = {}
    for index in range(2, len(convergents)):
        _, q, b = convergents[index]
        qp, qpp = convergents[index - 1][1], convergents[index - 2][1]
        require(q == b * qp + qpp, 'q == b*qp+qpp')
        decomposition[q] = [qp] * b + [qpp]
    nodes = []
    for q in sorted(cells):
        for number, (left, right, word) in enumerate(cells[q]):
            child_records = []
            for sample in (
                (left + right) / 2,
                (2 * left + right) / 3,
                (left + 2 * right) / 3,
            ):
                now = sample
                children = []
                rebuilt = ()
                for size in decomposition.get(q, []):
                    boundaries = [c[0] for c in cells[size]]
                    ci = bisect_right(boundaries, now) - 1
                    subword = cells[size][ci][2]
                    children.append((size, ci))
                    rebuilt += subword
                    now = phase_after(a, subword, now)
                if q in decomposition:
                    require(rebuilt == word, 'rebuilt == word')
                child_records.append(children)
            require(
                child_records[0] == child_records[1] == child_records[2],
                'child_records[0] == child_records[1] == child_records[2]',
            )
            nodes.append(
                dict(
                    q=q,
                    cell=number,
                    phase_left=str(left),
                    phase_right=str(right),
                    word=word,
                    corrections=prod(word),
                    children=child_records[0],
                )
            )
    return nodes


def run():
    report = {'scope': 'composition/phase tests, not an enlarged endpoint census'}
    existing = json.loads(
        (Path(__file__).resolve().parents[1] / 'assets' / 'expected.json').read_text()
    )['blocks']
    controls = []
    for a, sign, qmax in ((3, 1, 12), (3, -1, 12), (5, 1, 5)):
        checked = 0
        for q in range(1, qmax + 1):
            w = driver(a, q)
            fmap = complete_map(a, w)
            require(
                len(fmap.corrections) == prod(w), 'len(fmap.corrections) == prod(w)'
            )
            for split in range(q + 1):
                left, right = w[:split], w[split:]
                t = phase_after(a, left)
                require(
                    right == driver(a, q - split, t), 'right == driver(a, q-split, t)'
                )
                composed = concatenate(complete_map(a, left), complete_map(a, right))
                require(composed == fmap, 'composed == fmap')
            last = 0
            for x, r in fmap.classes(sign):
                states, digits = direct(a, sign, x, w)
                require(
                    fmap.p * x - sign * r == fmap.modulus * states[-1],
                    'fmap.p*x-sign*r == fmap.modulus*states[-1]',
                )
                require(states[-1] > last, 'states[-1] > last')
                last = states[-1]
                # Every residue guard, plus periodicity in the same input.
                for lift in (1, 2):
                    shifted, _ = direct(a, sign, x + lift * fmap.modulus, w)
                    require(
                        shifted[-1] == states[-1] + lift * fmap.p,
                        'shifted[-1] == states[-1] + lift*fmap.p',
                    )
                checked += 1
            key = (
                'minimum_plus_endpoint'
                if sign == 1
                else 'minimum_minus_literal_endpoint'
            )
            require(
                original_minimum(fmap, sign) == existing[str(a)][q][key],
                'original_minimum(fmap, sign) == existing[str(a)][q][key]',
            )
        controls.append(dict(a=a, sign=sign, blocks=qmax, classes_checked=checked))
    report['controls'] = controls

    # At each convergent, retain both the usual near-identity phase branch
    # and the exceptional phase interval which the original phase may hit.
    cf = []
    for p, q, b in cf_convergents(3):
        if q > 53:
            break
        w = driver(3, q)
        r = F(3**q, 2**p)
        f = factors(3, q)
        cf.append(
            dict(
                p=p,
                q=q,
                partial_quotient=b,
                prefix_length=sum(w),
                prefix_Bs=sum(e == 2 for e in w),
                prefix_slope=str(F(2 ** sum(w), 3**q)),
                near_identity_phase_ratio=str(r),
                usual_phase_interval=[str(max(F(1), 1 / r)), str(min(F(2), 2 / r))],
                number_of_phase_factors=len(f),
                correction_counts=sorted(set(prod(wd) for _, _, wd in f)),
            )
        )
        for left, right, wd in f:
            midpoint = (left + right) / 2
            for split in {0, 1, q // 2, q}:
                t = phase_after(3, wd[:split], midpoint)
                require(
                    wd[split:] == driver(3, q - split, t),
                    'wd[split:] == driver(3, q-split, t)',
                )
    report['continued_fraction_DAG'] = cf
    convergents = [row for row in cf_convergents(3) if row[1] <= 53]
    dag = cf_dag(3, convergents)
    report['DAG_nodes'] = len(dag)

    # Scalar minimum recurrences: a counterexample concerns that precise
    # recurrence, not an eventual exponential lower bound.
    counterexamples = {}
    for q in range(2, 13):
        for left, right, w in factors(3, q):
            whole = complete_map(3, w)
            for cut in range(1, q):
                u, v = complete_map(3, w[:cut]), complete_map(3, w[cut:])
                mu, mv, muv = u.least(), v.least(), whole.least()
                key = 'supermultiplicativity'
                if muv < mu * mv and key not in counterexamples:
                    counterexamples[key] = dict(
                        word=w,
                        cut=cut,
                        phase_interval=[str(left), str(right)],
                        m_u=mu,
                        m_v=mv,
                        m_uv=muv,
                    )
                # Exact full-input state retained for the first plateau.
                if (
                    len(u.word) >= 2
                    and muv == mu
                    and 'concatenation_plateau' not in counterexamples
                ):
                    states, digits = direct(3, 1, muv, w)
                    counterexamples['concatenation_plateau'] = dict(
                        word=w,
                        cut=cut,
                        input=muv,
                        states=states,
                        digits=digits,
                        m_u=mu,
                        m_v=mv,
                        m_uv=muv,
                    )
    # A phase-zero example as well: A followed by BABA, not just an
    # arbitrary rotation factor. Inputs are block entrances here.
    w = driver(3, 5)
    first, tail = complete_map(3, w[:1]), complete_map(3, w[1:])
    whole = complete_map(3, w)
    require(
        (first.least(), tail.least(), whole.least()) == (2, 13, 20),
        '(first.least(), tail.least(), whole.least()) == (2, 13, 20)',
    )
    counterexamples['phase_zero_product_failure'] = dict(
        word=w, cut=1, m_u=2, m_v=13, m_uv=20, states=direct(3, 1, 20, w)[0]
    )
    report['scalar_counterexamples'] = counterexamples
    u, v = driver(3, 5), driver(3, 7)
    report['phase_reset_counterexample'] = dict(
        first=u,
        restarted=v,
        correct_tail=driver(3, 7, phase_after(3, u)),
        full=driver(3, 12),
    )
    require(u + v != driver(3, 12), 'u+v != driver(3, 12)')

    # All corrections have a compact exact generating polynomial. Test its
    # product identity without treating different corrections as one map.
    polynomial_checks = 0
    for q in (1, 2, 5, 12, 41, 53):
        w = driver(3, q)
        ss = 0
        weights = []
        for i, e in enumerate(w, 1):
            ss += e
            weights.append(3 ** (i - 1) * 2 ** (sum(w) - ss))
        baseline = sum(weights)
        free = [h for h, e in zip(weights, w) if e == 2]
        if q <= 12:
            sums = sorted(
                baseline + sum(e * h for e, h in zip(bits, free))
                for bits in product((0, 1), repeat=len(free))
            )
            require(
                tuple(sums) == complete_map(3, w).corrections,
                'tuple(sums) == complete_map(3, w).corrections',
            )
            polynomial_checks += len(sums)
        # Evaluate the composition polynomial at exact small rings.
        for ring, point in ((1000003, 2), (1000033, 7)):
            whole = (
                pow(point, baseline, ring)
                * prod((1 + pow(point, h, ring)) % ring for h in free)
                % ring
            )
            cut = q // 2

            def ev(subword, variable):
                s = sum(subword)
                accum = 0
                val = 1
                for i, e in enumerate(subword, 1):
                    accum += e
                    h = 3 ** (i - 1) * 2 ** (s - accum)
                    val = (
                        val
                        * sum(pow(variable, h * 2**j, ring) for j in range(e))
                        % ring
                    )
                return val

            lhs = ev(w[:cut], pow(point, 2 ** sum(w[cut:]), ring))
            rhs = ev(w[cut:], pow(point, 3**cut, ring))
            require(whole == lhs * rhs % ring, 'whole == lhs*rhs % ring')
    report['polynomial_exact_small_checks'] = polynomial_checks

    # Exact CRT concatenation with every affine correction and image
    # retained, including the original two-odd prefix.
    crt_checks = 0
    for a, sign, q in ((3, 1, 12), (3, -1, 12), (5, 1, 5)):
        w = driver(a, q)
        for cut in range(q + 1):
            left, right = complete_map(a, w[:cut]), complete_map(a, w[cut:])
            pu, qu = 4 * left.p, a * a * left.modulus
            rows = []
            for r in left.corrections:
                ru = left.p * (a + 2) + a * a * r
                rho = sign * ru * pow(pu, -1, qu) % qu or qu
                eta = (pu * rho - sign * ru) // qu
                require(eta > 0, 'eta > 0')
                for sigma, rv in right.classes(sign):
                    h = (sigma - eta) * pow(pu, -1, right.modulus) % right.modulus
                    y = rho + qu * h
                    rtotal = right.p * ru + qu * rv
                    expected = (
                        sign
                        * rtotal
                        * pow(pu * right.p, -1, qu * right.modulus)
                        % (qu * right.modulus)
                        or qu * right.modulus
                    )
                    require(y == expected, 'y == expected')
                    rows.append(y)
                    crt_checks += 1
            require(
                len(rows) == len(set(rows)) == prod(w),
                'len(rows) == len(set(rows)) == prod(w)',
            )
    report['exact_CRT_concatenations_checked'] = crt_checks

    # Existing minimizer paths, not a new endpoint search: verify all
    # windows used in the restricted power-depth argument.
    window_checks = []
    for a, sign in ((3, 1), (3, -1), (5, 1)):
        total = 0
        for row in existing[str(a)]:
            q = row['q']
            key = (
                'minimum_plus_endpoint'
                if sign == 1
                else 'minimum_minus_literal_endpoint'
            )
            y = row[key]
            z0 = (4 * y - sign * (a + 2)) // (a * a)
            native = direct(a, sign, z0, driver(a, q))
            bits = '11' + ''.join(
                '0' * (e - d.bit_length()) + '1' + '0' * (d.bit_length() - 1)
                for e, d in zip(driver(a, q), native[1])
            )
            x, values = y, [y]
            for bit in map(int, bits):
                num, den = 2 * x - sign * bit, a if bit else 1
                require(num % den == 0, 'num % den == 0')
                x = num // den
                values.append(x)
            require(
                all(0 < v < y for v in values[1:]), 'all(0 < v < y for v in values[1:])'
            )
            require(len(set(values)) == len(values), 'len(set(values)) == len(values)')
            K = 1
            while a**K < y:
                K += 1
            t = (a).bit_length() - 1
            rmax = (a**K).bit_length() - K * t  # ceil(K log2 a)-K t
            count = (K + 1) * t ** (K - rmax) * (t + 1) ** rmax
            require(q <= K - 1 + count, 'q <= K-1+count')
            # The homogeneous height bound is strict, and each additive
            # inverse correction is at most a^2/4 per odd step.
            lower = F(4 * y, a**3) - F(a * a * (q + 2), 4)
            if sign == 1:
                require(min(values) > lower, 'min(values) > lower')
            eword = driver(a, q)
            seen = set()
            for i in range(max(0, q - K + 1)):
                off = 2 + sum(eword[:i])
                length = sum(eword[i : i + K])
                bword = bits[off : off + length]
                code = (eword[i : i + K], bword)
                require(code not in seen, 'code not in seen')
                seen.add(code)
                r, k = 0, 0
                for b in map(int, bword):
                    r = 2 * r + b * a**k
                    k += b
                require(k == K, 'k == K')
                require(
                    (2**length * values[off] - sign * r) % a**K == 0,
                    '(2**length*values[off]-sign*r) % a**K == 0',
                )
                total += 1
        window_checks.append(dict(a=a, sign=sign, windows=total))
    report['restricted_window_checks'] = window_checks
    return report
