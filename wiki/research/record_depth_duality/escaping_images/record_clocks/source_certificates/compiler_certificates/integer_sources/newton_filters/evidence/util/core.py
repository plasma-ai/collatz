"""Exact finite differences and native source prices; no search solver."""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import product
from math import comb, log2

R = Q(9, 8)


def need(ok, why):
    if not ok:
        raise ArithmeticError(why)


def differences(values, order):
    out = list(values)
    for _ in range(order):
        out = [y - x for x, y in zip(out, out[1:])]
    return out


def state_path(g, bits):
    vals = [g]
    for e in bits:
        need((-vals[-1]) % 8 == e, 'one-source guard')
        vals.append((9 * vals[-1] + e) // 8)
    return vals


def cylinder(bits):
    p, q, off = 1, 1, 0
    for e in bits:
        off = 9 * off + q * e
        p *= 9
        q *= 8
    return (-off * pow(p, -1, q)) % q or q


def B(q):
    # Exact half-l1 norm of sum_{j=1}^q 8^(j-1) Delta^j.
    return (16**q - (-1) ** q) // 17


def eval_r(c):
    return sum(Q(x) * R**j for j, x in enumerate(c))


def derivative_filter(p, q):
    c = [0] * (len(p) + q)
    for j, x in enumerate(p):
        for a in range(q + 1):
            c[j + a] += x * comb(q, a) * (-1) ** (q - a)
    return c


def formula_audit():
    checked = 0
    extrema = {q: [0, 0] for q in range(1, 6)}
    for bits in product((0, 1), repeat=7):
        g = cylinder(bits)
        vals = state_path(g, bits)
        ks = [(v + e) // 8 for v, e in zip(vals, bits)]
        for q in range(1, 6):
            err = sum(8 ** (j - 1) * differences(bits, j)[0] for j in range(1, q + 1))
            need(
                8**q * differences(ks, q)[0] == ks[0] + err,
                'exact finite-difference identity',
            )
            need(abs(err) <= B(q), 'binary finite-difference error bound')
            if ks[0] > B(q):
                need(differences(ks, q)[0] > 0, 'source-sized positivity')
            extrema[q][0] = min(extrema[q][0], err)
            extrema[q][1] = max(extrema[q][1], err)
            checked += 1
    bits = [0, 1, 1, 0]
    vals = state_path(56, bits)
    ks = [(v + e) // 8 for v, e in zip(vals, bits)]
    need(
        differences(ks, 2)[0] == 0 and ks[0] <= B(2),
        'old root outside the new positivity guard',
    )
    ks_root = list(ks)
    sharp = []
    for q in range(1, 21):
        bits = [(q - i) % 2 for i in range(q + 1)]
        g = 8 * B(q) - bits[0]
        vals = state_path(g, bits)
        ks = [(v + e) // 8 for v, e in zip(vals, bits)]
        need(
            ks[0] == B(q) and differences(ks, q)[0] == 0,
            'exact threshold is attained on one positive alternating prefix',
        )
        sharp.append(dict(q=q, g=str(g), K0=ks[0]))
    counter_bits = [1, 0, 1, 0, 1, 0]
    counter_g = 8 * B(5) - 1 - 8**6
    vals = state_path(counter_g, counter_bits)
    ks_counter = [(v + e) // 8 for v, e in zip(vals, counter_bits)]
    need(
        counter_g == 231303 and differences(ks_counter, 5)[0] == -1,
        'coherent finite positive boundary does not imply absolute monotonicity',
    )
    return dict(
        checks=checked,
        error_extrema=extrema,
        sharp_threshold=sharp,
        negative_curvature=dict(
            g=counter_g,
            bits=counter_bits,
            states=vals,
            K=ks_counter,
            q=5,
            difference=-1,
        ),
        old_root=dict(g=56, K=ks_root, q=2, threshold=B(2), difference=0),
    )


def audit_ray(bits, p, q, m, g=None, digit_bound=1):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    need(
        p and all(isinstance(x, int) and x >= 0 for x in p),
        'nonzero nonnegative integer p',
    )
    c = derivative_filter(p, q)
    length = m + len(c)
    need(len(bits) >= length, 'complete endpoint')
    bits = bits[:length]
    if g is None:
        g = cylinder(bits)
    vals = state_path(g, bits)
    ks = [(v + e) // 8 for v, e in zip(vals, bits)]
    s = [sum(c[j] * bits[i + j] for j in range(len(c))) for i in range(m + 1)]
    need(len(set(s)) == 1, 'constant actual filtered output')
    A = sum(c[j] * vals[j] for j in range(len(c)))
    Z = A + s[0]
    need(
        Z == 8 * sum(p[j] * differences(ks[j:], q)[0] for j in range(len(p))),
        'same-source finite-difference state',
    )
    need(Z % 8 ** (m + 1) == 0, 'all actual integer divisions')
    need(ks[0] > digit_bound * B(q), 'positive-state threshold is paid')
    need(Z > 0, 'root removed')
    pr = eval_r(p)
    allowance = digit_bound + 8 * digit_bound * B(q)
    need(Z <= pr * (g + allowance) / 8**q, 'full source upper bound')
    floor = Q(8 ** (m + q + 1), 1) / pr - allowance
    need(g >= floor, 'exception-free finite-difference price')
    return dict(
        q=q,
        m=m,
        degree=len(p) - 1,
        source=str(g),
        source_bits=g.bit_length(),
        p_support=[[j, x] for j, x in enumerate(p) if x],
        height=max(p),
        constant=s[0],
        state=str(Z),
        floor=str(floor),
        price_bits=3 * (m + q + 1) - log2(pr.numerator) + log2(pr.denominator),
        threshold=digit_bound * B(q),
        K0=ks[0],
        endpoint=str(vals[-1]),
    )


def delay(a):
    b, t = a + 2, (a - 1) // 2
    D = t * b
    width = a + b - 1
    bits = [int(j % 2 == 0) for j in range(a)]
    pulses = {ell * b - 1 for ell in range(1, t + 1)}
    for n in range(D + width + 2 - a):
        bits.append(bits[n] + int(n in pulses))
    p = [sum(u + v == j for u in range(a) for v in range(b)) for j in range(width)]
    gains = [
        sum(p[j] * (bits[i + j + 1] - bits[i + j]) for j in range(len(p)))
        for i in range(D)
    ]
    need(gains == [1] * D, 'triangular score has constant first derivative')
    out = audit_ray(bits, p, 1, D - 1)
    out.update(a=a, D=D)
    if a >= 5:
        m = D - 1
        need(len(p) <= m and len(p) < D, 'dual fits the same m rows and degree budget')
        # The same retained prefix permits no ordinary positive filter at all
        # at this length: the triangular weights separate every available column.
        for j in range(len(p) + 1):
            need(
                sum(p[i] * (bits[i + j + 1] - bits[i + j]) for i in range(len(p))) == 1,
                'same-endpoint positive-cone obstruction',
            )
        out['no_positive_ray_at_same_m_and_endpoint'] = True
    return out


def audit_mixed(bits, m, generators, weights, g=None, digit_bound=1):
    need(
        weights
        and any(weights)
        and all(isinstance(w, int) and w >= 0 for w in weights),
        'positive integer weights',
    )
    end = max(q + j for (q, j), w in zip(generators, weights) if w) + m + 1
    bits = bits[:end]
    if g is None:
        g = cylinder(bits)
    states = state_path(g, bits)
    ks = [(z + e) // 8 for z, e in zip(states, bits)]
    degree = end - m - 1
    c = [0] * (degree + 1)
    mass = Q(0)
    error = Q(0)
    evaluation = Q(0)
    pairs = []
    for (q, j), w in zip(generators, weights):
        if not w:
            continue
        term = derivative_filter([0] * j + [w], q)
        for k, x in enumerate(term):
            c[k] += x
        mass += Q(w, 8**q)
        error += Q(w * B(q), 8**q)
        evaluation += Q(w, 8**q) * R**j
        pairs.append(dict(q=q, j=j, weight=w))
    outputs = [sum(c[j] * bits[i + j] for j in range(len(c))) for i in range(m + 1)]
    need(len(set(outputs)) == 1, 'constant mixed forcing')
    Z = sum(c[j] * states[j] for j in range(len(c))) + outputs[0]
    need(
        Z
        == 8
        * sum(
            w * differences(ks[j:], q)[0] for (q, j), w in zip(generators, weights) if w
        ),
        'mixed native state',
    )
    need(Z % 8 ** (m + 1) == 0, 'exact mixed divisibility')
    need(eval_r(c) == evaluation and evaluation > 0, 'positive native evaluation')
    theta = digit_bound * error / mass
    guarded = Q(ks[0]) > theta
    if guarded:
        need(Z > 0, 'weighted threshold discharges root')
        need(
            Z <= evaluation * (g + digit_bound) + 8 * digit_bound * error,
            'weighted upper bound',
        )
        floor = (8 ** (m + 1) - 8 * digit_bound * error) / evaluation - digit_bound
        need(g >= floor, 'paid mixed source inequality')
    else:
        floor = None
    return dict(
        bits=''.join(map(str, bits)),
        m=m,
        source=str(g),
        K0=ks[0],
        generators=pairs,
        c=c,
        constant=outputs[0],
        state=str(Z),
        theta=str(theta),
        guarded=guarded,
        digit_bound=digit_bound,
        evaluation=str(evaluation),
        error=str(error),
        floor=str(floor),
        endpoint=str(states[-1]),
    )


def normal_form():
    count = 0
    for max_order in range(1, 7):
        for q in range(max_order):
            k = max_order - q
            for j in range(20):
                left = derivative_filter([0] * j + [1], q)
                right = [0] * max(len(left), max_order + 1)
                for h in range(min(j, k - 1) + 1):
                    term = derivative_filter([comb(j, h)], q + h)
                    for i, a in enumerate(term):
                        right[i] += a
                if j >= k:
                    tail = [comb(j - 1 - a, k - 1) for a in range(j - k + 1)]
                    term = derivative_filter(tail, max_order)
                    if len(right) < len(term):
                        right.extend([0] * (len(term) - len(right)))
                    for i, a in enumerate(term):
                        right[i] += a
                while right and right[-1] == 0:
                    right.pop()
                while left and left[-1] == 0:
                    left.pop()
                need(left == right, 'integral nonnegative canonical expansion')
                count += 1
    return count
