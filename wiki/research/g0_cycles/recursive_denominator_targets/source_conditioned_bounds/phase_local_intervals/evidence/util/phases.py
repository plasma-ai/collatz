"""Exact phase-local repetition tests; all assertions stay on under -O."""

import math


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def phases(w, q=3):
    k, a = len(w), sum(w)
    d = (1 << a) - q**k
    n, s = 0, 0
    for e in w:
        n = q * n + (1 << s)
        s += e
    ns = [n]
    for e in w:
        z = q * n + d
        require(z % (1 << e) == 0, "nonintegral numerator transport")
        n = z >> e
        ns.append(n)
    require(ns[-1] == ns[0], "seam failure")
    return d, ns[:-1]


def scan(w, residue_modulus=None):
    """Each prefix-tree group gives all pairs the same exact binary future.

    At depth n, sum b, an ordinary cycle requires pair distance >= 2^(b+1).
    Taking the adjacent values in numerical order finds its smallest pair.
    Evaluates ALL repeated-factor pairs, not one longest repeated factor.
    """
    k = len(w)
    d, ns = phases(w)
    require(d > 0, "positive cell required")
    require(len(set(ns)) == k, "primitive source required")
    stack = [(list(range(k)), 0, 0)]
    best = None
    best_residue = None
    if residue_modulus:
        dinv = pow(d, -1, residue_modulus)
    largest_weight = 0
    max_length = 0
    while stack:
        ids, length, b = stack.pop()
        modulus = 1 << (b + 1)
        ids.sort(key=lambda i: ns[i])
        delta, i, j = min((ns[v] - ns[u], u, v) for u, v in zip(ids, ids[1:]))
        denominator = d * modulus
        candidate = (delta, denominator, i, j, length, b)
        if best is None or (delta << (best[5]+1)) < (best[0] << (b+1)):
            best = candidate
        if residue_modulus:
            reference = ns[ids[0]]
            latest = {}
            for j in ids:
                require((ns[j]-reference) % modulus == 0, "prefix division failed")
                colour = (((ns[j]-reference) // modulus) * dinv) % residue_modulus
                for old_colour, i in latest.items():
                    residue = (colour-old_colour) % residue_modulus or residue_modulus
                    dd = ns[j]-ns[i]
                    threshold = d * modulus * residue
                    if best_residue is None or ((dd << (best_residue[5]+1)) * best_residue[6]
                                                 < (best_residue[0] << (b+1)) * residue):
                        best_residue = (dd, threshold, i, j, length, b, residue)
                latest[colour] = j
        if length:
            largest_weight = max(largest_weight, modulus, 2 * 3**length)
            max_length = max(max_length, length)
        require(length < k, "nonprimitive words did not separate")
        children = {}
        for i in ids:
            e = w[(i + length) % k]
            children.setdefault(e, []).append(i)
        stack.extend((child, length + 1, b + e)
                     for e, child in children.items() if len(child) > 1)
    delta, den, i, j, n, b = best
    # Check the witness directly, including the factor's other endpoint.
    require(all(w[(i+t) % k] == w[(j+t) % k] for t in range(n)), "false factor")
    endpoint_delta = abs(ns[(i+n) % k] - ns[(j+n) % k])
    require((endpoint_delta << b) == 3**n * delta, "factor transport failed")
    result = {
        "K": k, "A": sum(w), "excludes": delta < den,
        "global_excludes": (max(ns) - min(ns)) < d * largest_weight,
        "log2_min_ratio": math.log2(delta) - math.log2(den),
        "witness": [i, j, n, b], "longest_repeat": max_length,
        "log2_range": math.log2(max(ns)-min(ns)) - math.log2(d),
        "log2_min": math.log2(min(ns)) - math.log2(d),
    }
    if best_residue:
        dd, threshold, i, j, n, b, residue = best_residue
        require((ns[j]-ns[i]) % (1 << (b+1)) == 0, "unpaid residue witness")
        t = (ns[j]-ns[i]) >> (b+1)
        require((t * dinv) % residue_modulus == residue % residue_modulus, "wrong colour")
        result.update({
            "modulus": residue_modulus, "residue_excludes": dd < threshold,
            "residue_log2_min_ratio": math.log2(dd) - math.log2(threshold),
            "residue_witness": [i,j,n,b,residue],
        })
    return result
