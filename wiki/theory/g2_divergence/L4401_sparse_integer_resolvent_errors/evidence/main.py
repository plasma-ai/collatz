"""Exact finite checks of the sparse integer error construction.

Run from the repository root with uv run --no-sync python -O followed by
this path. All inputs are given by the construction below; integer and
Fraction arithmetic only. Reconstructs the initial 20149 values selected
by a stopping threshold of 20000, finishing its last segment. Checks
parity, depths, distinctness, reset precision, affine exclusion bounds,
pd inequalities on the retained future, the finite source identity, and
six dyadic error norms. The infinite claims require the accompanying proof.
Expected runtime: a few seconds. The --quick option uses the same domain.
No output files or external data are required.
"""

from collections import Counter
from fractions import Fraction as Q

from tools import Checker, evidence_parser


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def valuation2(n):
    require(n != 0, "valuation at zero must be handled separately")
    n = abs(n)
    return (n & -n).bit_length() - 1


def shortcut(n, a=3, c=1):
    return (a*n+c)//2 if n % 2 else n//2


def prefix_residue(bits, start, length):
    modulus = 1 << length
    inverse3 = pow(3, -1, modulus)
    residue = 0
    for bit in reversed(bits[start:start+length]):
        residue = ((2*residue-1)*inverse3 if bit else 2*residue) % modulus
    return residue


def fast_stage(j):
    depth = 8+j
    deep = []
    for d in (depth, depth+1, depth+2, depth+3):
        deep.extend([1]*d+[0])
    return deep+[1, 1, 0]*(depth+1)+[0]*depth


def run(horizon=20000, base_level=3):
    bits, stage_indices, anchors, ends = [], [], [], []
    j = 0
    while len(bits) < horizon*2+200:
        word = fast_stage(j)
        depth = 8+j
        require(len(word) == 8*depth+13, "exact fast-stage length")
        require(sum(word) == 6*depth+8, "exact fast-stage odd count")
        # 3**(2*o)>2**(3*o), so log2(3)>3/2. This suffices for
        # log2(lambda)>D-1>=length/11, including the D=8 endpoint.
        require(11*(depth-1) >= len(word), "uniform stage growth bound")
        anchors.append(len(bits)+4*depth+10)
        bits.extend(word)
        stage_indices.extend([j]*len(word))
        ends.append(len(bits))
        j += 1
    depths = [0]*len(bits)
    for t in range(len(bits)-2, -1, -1):
        depths[t] = 1+depths[t+1] if bits[t] else 0
    suffix = [0]*len(bits)
    suffix[-1] = 3*depths[-1]-2*(len(bits)-1)
    for t in range(len(bits)-2, -1, -1):
        suffix[t] = max(3*depths[t]-2*t, suffix[t+1])
    for anchor in anchors[:-1]:
        require(depths[anchor] == 2 and suffix[anchor] <= 6-2*anchor,
                "fast grammar finite pd check")

    # The first residue defines the fixed source once. It is never changed.
    first_length = 1
    first_precision = first_length+max(base_level+1, max(depths[:2])+1, first_length)
    seed = prefix_residue(bits, 0, first_precision)
    require(seed > 0, "positive original source")
    y, start, seen, ns = Q(seed), 0, set(), []
    defects, segments = [], []
    while start < horizon:
        length = max(1, start//100)
        precision = length+max(base_level+1,
                               max(depths[start:start+length+1])+1, length)
        modulus = 1 << precision
        residue = prefix_residue(bits, start, precision)
        quotient = (y-residue)/modulus
        ceiling = -((-quotient.numerator)//quotient.denominator)
        candidate = residue+modulus*ceiling
        old_image = shortcut(ns[-1]) if ns else None
        skipped = 0
        while True:
            path, local_seen = [], set()
            x = candidate
            valid = candidate != old_image
            for h in range(length):
                require(x % 2 == bits[start+h], "exact segment parity prefix")
                require(valuation2(x+1) == depths[start+h], "exact segment literal depth")
                if x in seen or x in local_seen:
                    valid = False
                path.append(x)
                local_seen.add(x)
                x = shortcut(x)
            if valid:
                break
            candidate += modulus
            skipped += 1
        forbidden_bound = start*length+length*(length-1)//2+1
        require(skipped <= forbidden_bound, "finite affine exclusion count")
        require(0 <= candidate-y < (forbidden_bound+1)*modulus,
                "polynomial-times-modulus rounding bound")
        if ns:
            delta = candidate-old_image
            require(delta != 0, "reset has nonzero transfer error")
            require(valuation2(old_image+1) == depths[start],
                    "reset preserves the exact depth of the true next state")
            previous = segments[-1]
            minimum_precision = min(previous["precision"]-previous["length"], precision)
            val = valuation2(delta)
            require(val >= minimum_precision >= base_level,
                    "large dyadic valuation at each reset")
            defects.append({'time': start, 'valuation': val,
                            'guaranteed_valuation': minimum_precision})
        ns.extend(path)
        seen.update(path)
        segments.append({"start": start, "length": length, "precision": precision,
                         "skipped": skipped})
        for h in range(length):
            y = (3*y+1)/2 if bits[start+h] else y/2
        start += length

    require(len(ns) == len(seen), "whole sequence distinct on retained window")
    require(ns[0] == seed, "original source unchanged")
    require(all(valuation2(shortcut(x)+1) == valuation2(y+1)
                for x, y in zip(ns, ns[1:])),
            "all scalar depth-projector transfer equations hold, including resets")
    require(len(ns) == 20149 and len(segments) == 690 and len(defects) == 689,
            'exact declared construction domain')
    require(seed == 767, 'declared single original source')
    require(sum(a < len(ns) for a in anchors) == 62, 'declared shallow anchor count')
    # Check the finite inhomogeneous identity with its terminal monomial.
    left, right = Counter(), Counter()
    for t, n in enumerate(ns):
        left[t, n] += 1
        left[t+1, shortcut(n)] -= 1
    right[0, seed] = 1
    for t, (x, y) in enumerate(zip(ns, ns[1:]), start=1):
        right[t, y] += 1
        right[t, shortcut(x)] -= 1
    right[len(ns), shortcut(ns[-1])] -= 1
    clean = lambda values: {key: value for key, value in values.items() if value}
    require(clean(left) == clean(right), 'finite source identity retains all errors and endpoint')
    # Independently group each error coefficient by its spatial residue.
    for q in (1, 2, 3, 4, 5, 8):
        squared_norm = 0
        for record in defects:
            t = record['time']
            coefficients = Counter()
            coefficients[ns[t] % (1 << q)] += 1
            coefficients[shortcut(ns[t-1]) % (1 << q)] -= 1
            squared_norm += sum(value*value for value in coefficients.values())
        require(squared_norm == 2*sum(record['valuation'] < q for record in defects),
                'finite dyadic norm agrees with direct residue coefficient Parseval')
    return len(ns), len(segments), len(defects)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        values, segments, defects = run()
        checker.check('literal integer construction and finite pd restrictions', values == 20149)
        checker.check('exact segments with nonzero high-precision resets',
                      segments == 690 and defects == 689)
        checker.check('finite source identity and six dyadic Parseval controls', True)
    except (RuntimeError, ValueError, ZeroDivisionError) as error:
        checker.check(str(error), False)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
