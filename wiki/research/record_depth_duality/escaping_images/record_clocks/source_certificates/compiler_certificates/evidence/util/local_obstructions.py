"""Exact first tests of overlap, two-place repetition, and Fourier repairs.

All ordinary-source and interval arithmetic is exact. Fourier values are
numerical diagnostics; the uniform L1 bounds have a separate analytic proof.
No finite test is an infinite-source exclusion.
"""

from fractions import Fraction as F
from itertools import product
import math

P, Q, A, R = 243, 128, 106, 115
S = F(Q, P)
from util import native


def periodic_value(bits):
    return sum((F(e) * S**i for i, e in enumerate(bits)), F(0)) / (1 - S ** len(bits))


def no_triples(bits):
    return all(not bits[i] == bits[i + 1] == bits[i + 2] for i in range(len(bits) - 2))


def overlap_tests():
    # Extremal 0/1-initial tails under the no-triples rule.
    zero_max = periodic_value((0, 1, 1))
    one_min = periodic_value((1, 0, 0))
    if not (zero_max < 1 < F(Q, R) < one_min):
        raise ArithmeticError(
            'Certificate obligation failed: zero_max < 1 < F(Q, R) < one_min'
        )
    if not (zero_max + one_min == F(P, R)):
        raise ArithmeticError(
            'Certificate obligation failed: zero_max + one_min == F(P, R)'
        )
    rows, native_count, periodic_count = [], 0, 0
    for n in range(1, 13):
        nt, safe, smallest = 0, 0, None
        for bits in product((0, 1), repeat=n):
            # Exact arbitrary-tail enclosure, test only positions with >=8
            # specified digits left. This is NOT certification of all n tails.
            ok = True
            for i in range(max(0, n - 7)):
                lo = sum((F(e) * S**j for j, e in enumerate(bits[i:])), F(0))
                hi = lo + S ** (n - i) * F(P, R)
                if not (hi < 1 or lo > F(Q, R)):
                    ok = False
                    break
            safe += ok
            if not no_triples(bits):
                continue
            nt += 1
            values = native.g_word(bits)
            native_count += 1
            smallest = values[0] if smallest is None else min(smallest, values[0])
            if n >= 2 and all(
                not bits[i] == bits[(i + 1) % n] == bits[(i + 2) % n] for i in range(n)
            ):
                for i in range(n):
                    val = periodic_value(bits[i:] + bits[:i])
                    if not (val < 1 if bits[i] == 0 else val > F(Q, R)):
                        raise ArithmeticError(
                            'Certificate obligation failed: val < 1 if bits[i] == 0 else val > F(Q, R)'
                        )
                periodic_count += 1
        rows.append(
            dict(
                n=n,
                no_triples=nt,
                certified_positions=max(0, n - 7),
                arbitrary_tail_safe_prefixes=safe,
                minimum_g=str(smallest),
            )
        )
    return dict(
        zero_max=str(zero_max),
        one_min=str(one_min),
        zero_margin=str(1 - zero_max),
        one_margin=str(one_min - F(Q, R)),
        native_words=native_count,
        periodic_words=periodic_count,
        rows=rows,
    )


def repetition_tests():
    # A source x and the eventually periodic rational source having the same
    # U V^w prefix. Its real value is negative, hence differs from x>0.
    checked = 0
    fixtures = []
    for u in range(4):
        for v in range(1, 5):
            for bits in product((0, 1), repeat=u + v):
                pref, word = bits[:u], bits[u:]
                full = pref + word * 3
                gs = native.g_word(full)
                val = sum(
                    (F(e) * S**i for i, e in enumerate(pref)), F(0)
                ) + S**u * periodic_value(word)
                rat = -F(A, R) - val / P
                if not (rat < 0 < gs[0]):
                    raise ArithmeticError(
                        'Certificate obligation failed: rat < 0 < gs[0]'
                    )
                delta = gs[0] - rat
                if not (delta.numerator % Q ** len(full) == 0):
                    raise ArithmeticError(
                        'Certificate obligation failed: delta.numerator % Q ** len(full) == 0'
                    )
                if not (delta.denominator % 2 == 1):
                    raise ArithmeticError(
                        'Certificate obligation failed: delta.denominator % 2 == 1'
                    )
                checked += 1
                if bits == (0,) * (u + v - 1) + (1,):
                    # The clearing polynomial has its top coefficient 1,
                    # proving the full 3-adic denominator cost is present.
                    poly = [0] * (u + v)
                    for i, e in enumerate(pref):
                        poly[i] += e
                        poly[i + v] -= e
                    for i, e in enumerate(word):
                        poly[u + i] += e
                    val_a = sum((F(c) * S**i for i, c in enumerate(poly)), F(0))
                    if not (val_a == val * (1 - S**v)):
                        raise ArithmeticError(
                            'Certificate obligation failed: val_a == val * (1 - S ** v)'
                        )
                    if not (val_a.denominator == P ** (u + v - 1)):
                        raise ArithmeticError(
                            'Certificate obligation failed: val_a.denominator == P ** (u + v - 1)'
                        )
                    fixtures.append(
                        dict(
                            u=u,
                            v=v,
                            polynomial_denominator=str(val_a.denominator),
                            source=str(gs[0]),
                            periodic_source=str(rat),
                        )
                    )
    # Centered repeated contexts supply p^b and q^m, but converting to the
    # original source gives exactly one q^(b+m) divisibility, no extra factor.
    contexts = 0
    for n in range(2, 7):
        for context in product((0, 1), repeat=n):
            tape = context + (1, 0, 1) + context + (0, 1)
            gs = native.g_word(tape)
            for b in range(1, n):
                m = n - b
                i, j = b, n + 3 + b
                delta = gs[j] - gs[i]
                earlier = gs[j - b] - gs[i - b]
                if not (delta and delta % (P**b * Q**m) == 0):
                    raise ArithmeticError(
                        'Certificate obligation failed: delta and delta % (P ** b * Q ** m) == 0'
                    )
                if not (Q**b * delta == P**b * earlier):
                    raise ArithmeticError(
                        'Certificate obligation failed: Q ** b * delta == P ** b * earlier'
                    )
                if not (earlier % Q**n == 0):
                    raise ArithmeticError(
                        'Certificate obligation failed: earlier % Q ** n == 0'
                    )
                contexts += 1
    return dict(
        periodic_approximants=checked,
        top_denominator_fixtures=fixtures,
        repeated_contexts=contexts,
        threshold_log_p_over_q=math.log(P) / math.log(Q),
        complexity_slope=math.log(Q) / math.log(F(P, Q)),
    )


def weights(n):
    mod = Q**n
    return mod, [Q**t * pow(P, -t - 1, mod) % mod for t in range(n)]


def constrained_filter_tests():
    # Independent exhaustive small check of the all-degree classification in
    # the written local-rigidity proof: a nonconstant integer affine binary filter on the no-triples
    # shift is a signed coordinate or a signed three-coordinate sum.
    checked, good, native_good = 0, 0, []
    for n in range(1, 9):
        language = [bits for bits in product((0, 1), repeat=n) if no_triples(bits)]
        for coeff in product((-1, 0, 1), repeat=n):
            if not coeff[-1]:
                continue
            checked += 1
            lo, hi = 10**6, -(10**6)
            for bits in language:
                z = sum(c * e for c, e in zip(coeff, bits))
                lo = min(lo, z)
                hi = max(hi, z)
                if hi - lo > 1:
                    break
            if hi - lo > 1:
                continue
            if not (hi - lo == 1):
                raise ArithmeticError('Certificate obligation failed: hi - lo == 1')
            d = -lo
            inds = [i for i, c in enumerate(coeff) if c]
            if not (len(inds) in (1, 3)):
                raise ArithmeticError(
                    'Certificate obligation failed: len(inds) in (1, 3)'
                )
            if not (inds == list(range(inds[0], inds[-1] + 1))):
                raise ArithmeticError(
                    'Certificate obligation failed: inds == list(range(inds[0], inds[-1] + 1))'
                )
            if not (len(set(coeff[i] for i in inds)) == 1):
                raise ArithmeticError(
                    'Certificate obligation failed: len(set((coeff[i] for i in inds))) == 1'
                )
            good += 1
            offset = F(A * (sum(coeff) - 1) - d, R)
            if offset.denominator == 1:
                if not (
                    len(inds) == 1 and coeff[inds[0]] == 1 and d == 0 and offset == 0
                ):
                    raise ArithmeticError(
                        'Certificate obligation failed: len(inds) == 1 and coeff[inds[0]] == 1 and (d == 0) and (offset == 0)'
                    )
                native_good.append(
                    dict(n=n, coeff=coeff, ratio=str(F(P, Q) ** inds[0]))
                )
    return dict(
        coefficients_tested=checked, binary_filters=good, native_filters=native_good
    )


def local_rigidity_tests():
    # Finite bridge table used by the all-length local-modification argument.
    states = list(product((0, 1), repeat=2))
    table = None
    for m in range(1, 7):
        trial = {}
        for left in states:
            for right in states:
                for bridge in product((0, 1), repeat=m):
                    if no_triples(left + bridge + right):
                        trial[
                            ''.join(map(str, left)) + '|' + ''.join(map(str, right))
                        ] = ''.join(map(str, bridge))
                        break
        if len(trial) == 16:
            table = trial
            break
    if not (table is not None and m + 2 < Q):
        raise ArithmeticError(
            'Certificate obligation failed: table is not None and m + 2 < Q'
        )
    # Two admissible same-length blocks differing at one symbol; all their
    # concatenations stay in the constrained language.
    uu, vv = (0, 0, 1, 0, 1), (0, 1, 1, 0, 1)
    for word in product((uu, vv), repeat=5):
        if not (no_triples(sum(word, ()))):
            raise ArithmeticError(
                'Certificate obligation failed: no_triples(sum(word, ()))'
            )
    bu = sum((A + e) * P ** (4 - i) * Q**i for i, e in enumerate(uu))
    bv = sum((A + e) * P ** (4 - i) * Q**i for i, e in enumerate(vv))
    if not (bv - bu == P**3 * Q):
        raise ArithmeticError('Certificate obligation failed: bv - bu == P ** 3 * Q')
    graphs = 0
    for mod in range(5, 301):
        if math.gcd(mod, 6) > 1:
            continue
        f = lambda z, b: (P**5 * z + b) * pow(Q**5, -1, mod) % mod
        # U^{-1} V is the unit translation q/p^2.
        for z in range(mod):
            inv = (Q**5 * f(z, bv) - bu) * pow(P**5, -1, mod) % mod
            if not (inv == (z + Q * pow(P**2, -1, mod)) % mod):
                raise ArithmeticError(
                    'Certificate obligation failed: inv == (z + Q * pow(P ** 2, -1, mod)) % mod'
                )
        todo, seen = [0], {0}
        while todo:
            z = todo.pop()
            for b in (bu, bv):
                zz = f(z, b)
                if zz not in seen:
                    seen.add(zz)
                    todo.append(zz)
        if not (len(seen) == mod):
            raise ArithmeticError('Certificate obligation failed: len(seen) == mod')
        graphs += 1
    return dict(
        bridge_length=m,
        bridge_table=table,
        block_move_size=m + 1,
        maximum_coefficient_in_rigidity_identity=m + 2,
        digit_difference=[int(b - a) for a, b in zip(uu, vv)],
        coprime_residue_graphs=graphs,
    )


def fourier_abs(n, frequency):
    mod, ww = weights(n)
    val = 1.0
    for w in ww:
        residue = frequency * w % mod
        residue = min(residue, mod - residue)
        val *= 2 * abs(math.cos(math.pi * residue / mod))
    return val


def fourier_tests():
    import numpy as np

    low = 2 / Q / math.tan(math.pi / (2 * Q))
    high = 2 / Q / math.sin(math.pi / (2 * Q))
    rows = []
    for n in range(1, 13):
        mod, ww = weights(n)
        # Source set translated by its all-zero source; translation affects
        # Fourier phase only, not any magnitude in this experiment.
        # Primitive frequency whose factors all lie near an integer.
        # Write frequency=b*p^n mod q^n; construct b one q-adic digit at a time.
        b = 1
        phase = [F(1, Q)]
        for j in range(1, n):
            modulus = Q ** (j + 1)
            candidates = []
            for digit in range(Q):
                bnew = b + digit * Q**j
                z = bnew * P**j % modulus
                z = z if 2 * z <= modulus else z - modulus
                candidates.append((abs(z), digit, z, bnew))
            _, _, z, b = min(candidates)
            phase.append(F(z, modulus))
            if not (abs(phase[-1]) <= F(1, 2 * Q)):
                raise ArithmeticError(
                    'Certificate obligation failed: abs(phase[-1]) <= F(1, 2 * Q)'
                )
        frequency = b * P**n % mod
        if not (frequency % 2 == 1):
            raise ArithmeticError('Certificate obligation failed: frequency % 2 == 1')
        large = 2**n * math.prod(abs(math.cos(math.pi * float(t))) for t in phase)
        if not (math.isclose(fourier_abs(n, frequency), large, rel_tol=1e-12)):
            raise ArithmeticError(
                'Certificate obligation failed: math.isclose(fourier_abs(n, frequency), large, rel_tol=1e-12)'
            )
        row = dict(
            n=n,
            l1_mean_lower=low**n,
            l1_mean_upper=high**n,
            low_conductor_relative=math.cos(math.pi / Q),
            primitive_frequency=str(frequency),
            primitive_relative=large / 2**n,
            first_4096_mean=sum(fourier_abs(n, a) for a in range(1, min(4097, mod)))
            / min(4096, mod - 1),
        )
        if n <= 3:
            arr = np.zeros(mod, dtype=np.float64)
            sums = [0]
            for w in ww:
                sums += [(x + w) % mod for x in sums]
            if not (len(set(sums)) == 2**n):
                raise ArithmeticError(
                    'Certificate obligation failed: len(set(sums)) == 2 ** n'
                )
            arr[sums] = 1
            ft = np.fft.rfft(arr)
            total = abs(ft[0]) + abs(ft[-1]) + 2 * sum(np.abs(ft[1:-1]))
            actual = float(total / mod)
            if not (low**n - 1e-9 <= actual <= high**n + 1e-9):
                raise ArithmeticError(
                    'Certificate obligation failed: low ** n - 1e-09 <= actual <= high ** n + 1e-09'
                )
            row['full_l1_mean_numerical'] = actual
            for a in (0, 1, 2, P, mod // Q, frequency):
                a %= mod
                idx = a if a <= mod // 2 else mod - a
                if not (math.isclose(abs(ft[idx]), fourier_abs(n, a), abs_tol=1e-8)):
                    raise ArithmeticError(
                        'Certificate obligation failed: math.isclose(abs(ft[idx]), fourier_abs(n, a), abs_tol=1e-08)'
                    )
        rows.append(row)
    return dict(single_level_lower=low, single_level_upper=high, rows=rows)
