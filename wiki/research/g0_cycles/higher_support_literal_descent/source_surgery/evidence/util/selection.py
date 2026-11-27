"""Complete finite carry matching, retaining the full native modulus."""
from collections import defaultdict, Counter
from fractions import Fraction as F
from math import gcd
from common import check, phases, primitive, rank, canon

def parity(w):
    return tuple(c for a in w for c in (1,) + (0,) * (a - 1))


def exponent_word(bits):
    cuts = [i for i, c in enumerate(bits) if c]
    check(bool(cuts), "nonzero parity word")
    return tuple(y - x for x, y in zip(cuts, cuts[1:] + [cuts[0] + len(bits)]))


def carry(bits, m=3):
    n = 0
    for i, c in enumerate(bits):
        n = (m if c else 1) * n + c * 2 ** i
    return n


def shortcut_phases(bits, m=3, b=1):
    d = 2 ** len(bits) - m ** sum(bits)
    x = F(b * carry(bits, m), d)
    out = []
    for c in bits:
        check(x.denominator % 2 and x.numerator % 2 == c, "actual shortcut parity")
        out.append(x)
        x = ((m * x + b) if c else x) / 2
    check(x == out[0], "shortcut closure")
    return out


def flux_profile(source, target):
    check(len(source) == len(target) and sum(source) == sum(target), "equal cell")
    h = 0
    path = [h]
    for a, e in zip(source, target):
        h += e - a
        path.append(h)
    check(h == 0, "closed parity flux")
    return max(path) - min(path), [x - min(path) for x in path]


def best_alignment(source, target):
    rows = []
    for r in range(len(target)):
        rotated = target[r:] + target[:r]
        width, path = flux_profile(source, rotated)
        rows.append((width, sum(a != e for a, e in zip(source, rotated)), r, path))
    return min(rows)


def halves(length, m):
    for mask in range(1 << length):
        bits = tuple((mask >> j) & 1 for j in range(length))
        yield bits, sum(bits), carry(bits, m)


def matching_words(a, k, m, modulus):
    """Meet in the middle; no target word or target numerator is supplied."""
    t = a // 2
    right = defaultdict(list)
    for bits, weight, n in halves(a - t, m):
        right[weight, n % modulus].append(bits)
    inverse_two = pow(2 ** t, -1, modulus) if modulus > 1 else 0
    for left, weight, n in halves(t, m):
        wanted = k - weight
        if not 0 <= wanted <= a - t:
            continue
        residue = (-pow(m, wanted, modulus) * n * inverse_two) % modulus
        for tail in right.get((wanted, residue), ()):
            bits = left + tail
            check(carry(bits, m) % modulus == 0, "full admission modulus")
            yield bits


def describe(w, m=3, b=1):
    xs = phases(w, m, b)
    return dict(word=list(w), primitive_period=len(primitive(w)),
                phases=[str(x) for x in xs], conductor=xs[0].denominator,
                maximum=str(max(xs)), positive=min(xs) > 0)


def selector(name, w, m=3, b=1, desired_q=None):
    xs = phases(w, m, b)
    q = xs[0].denominator
    qgoal = q if desired_q is None else desired_q
    check(q % qgoal == 0, "requested native conductor divides source")
    a, k = sum(w), len(w)
    d = abs(2 ** a - m ** k)
    modulus = d // gcd(d, abs(b) * qgoal)
    source_bits = parity(w)
    accepted, admitted = {}, set()
    literal_words = 0
    for bits in matching_words(a, k, m, modulus):
        literal_words += 1
        v = canon(exponent_word(bits))
        if v in admitted:
            continue
        admitted.add(v)
        ys = phases(v, m, b)
        check(qgoal % ys[0].denominator == 0, "native admission implication")
        if min(ys) <= 0 or len(primitive(v)) == 1 or rank(v, m, b) >= rank(w, m, b):
            continue
        width, flips, shift, path = best_alignment(source_bits, parity(v))
        accepted[v] = dict(**describe(v, m, b), flux_width=width, bit_flips=flips,
                           target_binary_rotation=shift, flux_path=path)
    rows = sorted(accepted.values(), key=lambda r: (r["flux_width"], r["primitive_period"],
                                                  F(r["maximum"]), r["word"]))
    result = dict(name=name, m=m, b=b, source=describe(w, m, b),
                  requested_conductor=qgoal, full_admission_modulus=modulus,
                  admitted_binary_words=literal_words, admitted_rotation_classes=len(admitted),
                  lower_classes=len(rows),
                  lower_flux_histogram=dict(sorted(Counter(r["flux_width"] for r in rows).items())),
                  lower_targets=rows)
    print(name, "modulus", modulus, "admitted", len(admitted), "lower", len(rows),
          "flux", result["lower_flux_histogram"], flush=True)
    return result
