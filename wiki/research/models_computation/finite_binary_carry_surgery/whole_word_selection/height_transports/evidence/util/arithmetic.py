"""Exact finite-word and height-algebra arithmetic for transport certificates."""

from collections import Counter
from fractions import Fraction as Q
from math import gcd


def require(condition, detail="transport obligation failed"):
    """Keep inner obligations active under Python optimization too."""
    if not condition:
        raise ArithmeticError(detail)


def two(exponent):
    return Q(2**exponent) if exponent >= 0 else Q(1, 2**(-exponent))


def exponent(value):
    value = Q(value)
    if (value <= 0 or value.numerator & (value.numerator - 1)
            or value.denominator & (value.denominator - 1)):
        return None
    return value.numerator.bit_length() - value.denominator.bit_length()


def affine(word, multiplier=3):
    a, b, denominator = 1, 0, 1
    for bit in word:
        require(bit in "01", "nonbinary word")
        if bit == "1":
            a, b = multiplier*a, multiplier*b + denominator
        denominator *= 2
    return a, b, denominator


def labels(word, offset=1, multiplier=3):
    a, b, denominator = affine(word, multiplier)
    require(a != denominator, "singular affine word")
    value = Q(offset*b, denominator-a)
    initial = value
    result = []
    for bit in word:
        result.append(value)
        value = (multiplier*value+offset)/2 if bit == "1" else value/2
    require(value == initial, "affine fixed point did not close")
    native = all(x.denominator == 1 and x.numerator % 2 == int(bit)
                 for bit, x in zip(word, result))
    return result, native


def cycle(start, offset=1, multiplier=3):
    value, seen, result = start, set(), []
    while value not in seen:
        require(value > 0 and len(result) < 1000000, "cycle guard exhausted")
        seen.add(value)
        result.append(value)
        value = (multiplier*value+offset)//2 if value % 2 else value//2
    require(value == start, "input was a tail, not a cyclic phase")
    return result


def bezout(a, b):
    if b == 0:
        return 1, 0
    x, y = bezout(b, a % b)
    return y, x-(a//b)*y


def encode(word):
    p, k = len(word), word.count("1")
    require(k > 0, "a positive cycle must have an odd phase")
    g = gcd(p, k)
    p0, k0 = p//g, k//g
    u, v = bezout(p0, k0)
    positions = [i for i, bit in enumerate(word) if bit == "1"]
    first = min(range(k), key=lambda j: k0*positions[j]-p0*j)
    rotation = positions[first]
    word = word[rotation:] + word[:rotation]
    positions = [i for i, bit in enumerate(word) if bit == "1"]
    height = Counter((k0*t-p0*j, (u*t+v*j) % g)
                     for j, t in enumerate(positions))
    require(min(h for h, _ in height) == 0 and height[0, 0] == 1)
    require(all(a == 1 for a in height.values()))
    return word, dict(height), (p, k, g, p0, k0, u, v)


def basis(data):
    _, k, g, p0, k0, u, _ = data
    heights = [(-p0*j) % k0 for j in range(k)]
    torsions = [((j+u*h)//k0) % g for j, h in enumerate(heights)]
    return heights, torsions


def vector(height, data):
    _, k, _, _, k0, u, _ = data
    result = [Q(0)]*k
    for (h, r), coefficient in height.items():
        result[(-u*h+k0*r) % k] += coefficient*two(h//k0)
    require(all(exponent(x) is not None for x in result), "nonpower source")
    return result


def act(values, degree, torsion, data):
    """Multiply by x^degree y^torsion, including negative degrees exactly."""
    _, k, _, _, k0, u, _ = data
    heights, _ = basis(data)
    result = [Q(0)]*k
    for j, value in enumerate(values):
        quotient = (heights[j]+degree)//k0
        target = (j-u*degree+k0*torsion) % k
        result[target] += value*two(quotient)
    return result


def decode(height, data):
    p, k, g, p0, k0, u, v = data
    if len(height) != k or any(a != 1 for a in height.values()):
        return None
    if height.get((0, 0)) != 1:
        return None
    times = {}
    for h, r in height:
        j = (-u*h+k0*r) % k
        if j in times or (h+p0*j) % k0:
            return None
        t = (h+p0*j)//k0
        if (u*t+v*j) % g != r:
            return None
        times[j] = t
    ordered = [times[j] for j in range(k)]
    if (ordered[0] != 0 or ordered[-1] >= p
            or any(a >= b for a, b in zip(ordered, ordered[1:]))):
        return None
    return "".join("1" if t in times.values() else "0" for t in range(p))


def decode_vector(values, data):
    _, _, g, _, k0, u, _ = data
    heights, torsions = basis(data)
    powers = [exponent(x) for x in values]
    if any(a is None for a in powers):
        return None
    height = {(h+k0*a, (r+u*a) % g): 1
              for h, r, a in zip(heights, torsions, powers)}
    lowest = min(h for h, _ in height)
    for h0, r0 in height:
        if h0 == lowest:
            shifted = {(h-h0, (r-r0) % g): a for (h, r), a in height.items()}
            word = decode(shifted, data)
            if word is not None:
                return word
    return None


def source(word, offset, multiplier=3):
    word, height, data = encode(word)
    phases, native = labels(word, offset, multiplier)
    require(native and min(phases) > 0, "source is not a positive native cycle")
    odds = [int(x) for bit, x in zip(word, phases) if bit == "1"]
    coefficients = vector(height, data)
    weighted = [c*n for c, n in zip(coefficients, odds)]
    _, _, _, p0, _, _, v = data
    require(coefficients[0] == 1)
    require(all(x >= 2*y for x, y in
                zip(act(coefficients, p0, -v, data), coefficients)), "source decoder")
    require([x-multiplier*y for x, y in
             zip(act(weighted, p0, -v, data), weighted)]
            == [offset*c for c in coefficients], "native phase identity")
    a, numerator, denominator = affine(word, multiplier)
    return dict(word=word, height=height, data=data, c=coefficients,
                U=weighted, odds=odds, phases=phases, s=offset, m=multiplier,
                D=denominator-a, S=numerator)


def two_phase(src):
    c, weighted, data = src["c"], src["U"], src["data"]
    _, k, _, p0, _, _, v = data
    require(len(set(src["odds"])) == k, "two-phase selector requires primitivity")
    heights, torsions = basis(data)
    stats, outputs = Counter(), []
    for nu in range(1, k):
        shifted = act(c, heights[nu], torsions[nu], data)
        shifted_u = act(weighted, heights[nu], torsions[nu], data)
        target = [x/shifted[0] for x in shifted]
        partner = src["odds"][(-nu) % k]
        require(shifted_u[0]/shifted[0] == partner)
        changed = [(abs(exponent(x)-exponent(y)), j)
                   for j, (x, y) in enumerate(zip(c, target)) if x != y]
        require(changed, "primitive source has a nontrivial monomial symmetry")
        distance, j = min(changed)
        stats["directions"] += 1
        if distance == 1:
            stats["adjacent"] += 1
            continue
        low, high = sorted((exponent(c[j]), exponent(target[j])))
        for h in range(low+1, high):
            stats["candidates"] += 1
            t = (two(h)-c[j])/(target[j]-c[j])
            require(0 < t < 1)
            result = [(1-t)*x+t*y for x, y in zip(c, target)]
            if any(exponent(x) is None for x in result):
                stats["power_failure"] += 1
                continue
            stats["powers"] += 1
            require(all(x >= 2*y for x, y in
                        zip(act(result, p0, -v, data), result)), "positive decoder")
            word = decode_vector(result, data)
            require(word is not None, "power-closed positive vector failed decoding")
            phases, native = labels(word, src["s"], src["m"])
            difference = partner-src["odds"][0]
            require(native == (difference % t.denominator == 0), "phase divisor")
            if not native:
                stats["divisor_failure"] += 1
                continue
            stats["native"] += 1
            image_u = [(1-t)*x+t*y/shifted[0] for x, y in zip(weighted, shifted_u)]
            image_odds = [x/y for x, y in zip(image_u, result)]
            require(all(x.denominator == 1 and x.numerator % 2 for x in image_odds))
            require(all(0 < x < max(src["odds"]) for x in image_odds), "odd cap")
            require(0 < min(phases) <= max(phases) < max(src["phases"]), "whole cap")
            outputs.append(dict(word=word, t=t, difference=difference, nu=nu,
                                phases=phases, maximum=max(phases)))
    return stats, outputs


def bounded_cycles(offset, multiplier, cap):
    """Enumerate every cycle of the finite graph 1 <= n < cap."""
    done = bytearray(cap)
    result = []
    for start in range(1, cap):
        if done[start]:
            continue
        path, positions, value = [], {}, start
        while 0 < value < cap and not done[value] and value not in positions:
            positions[value] = len(path)
            path.append(value)
            value = (multiplier*value+offset)//2 if value % 2 else value//2
        if value in positions:
            orbit = path[positions[value]:]
            first = orbit.index(min(orbit))
            result.append(orbit[first:]+orbit[:first])
        for value in path:
            done[value] = 1
    return sorted(result, key=max)


def solve(columns, target):
    size = len(target)
    matrix = [[Q(columns[j][i]) for j in range(size)]+[Q(target[i])]
              for i in range(size)]
    determinant = Q(1)
    for j in range(size):
        pivot = next((i for i in range(j, size) if matrix[i][j]), None)
        require(pivot is not None, "singular source multiplication operator")
        if pivot != j:
            matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
            determinant = -determinant
        scale = matrix[j][j]
        determinant *= scale
        matrix[j] = [x/scale for x in matrix[j]]
        for i in range(size):
            if i != j:
                scale = matrix[i][j]
                matrix[i] = [a-scale*b for a, b in zip(matrix[i], matrix[j])]
    result = [matrix[j][-1] for j in range(size)]
    require([sum(result[j]*columns[j][i] for j in range(size))
             for i in range(size)] == target, "linear solve residual")
    return result, determinant
