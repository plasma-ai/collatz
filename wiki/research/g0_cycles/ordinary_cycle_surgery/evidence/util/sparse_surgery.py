"""Retained exact checks: sparse surgery."""

from fractions import Fraction as F
from itertools import product
from math import gcd

from .core import require, v2
from .inputs import FIXTURES


def numerator(word, g=3, forcing=None):
    if forcing is None:
        forcing = [1] * len(word)
    n = a = 0
    for e, c in zip(word, forcing):
        n = g * n + c * 2**a
        a += e
    return n


def data(word, g=3, c=1):
    delta = 2 ** sum(word) - g ** len(word)
    require(delta != 0, "nonzero determinant")
    n = numerator(word, g)
    x = F(c * n, delta)
    xs = []
    for e in word:
        xs.append(x)
        top = g * x + c
        require(top > 0 and v2(top) == e, "positive exact cyclic word")
        x = top / 2**e
    require(x == xs[0], "full cyclic closure")
    return delta, n, xs


def pulse_checks(word, g=3, c=1):
    k, a = len(word), sum(word)
    delta, n, xs = data(word, g, c)
    full_gcd = gcd(abs(delta), n)
    threshold = 2 ** (a - k) * (g ** (k // 2) - 2 ** (k // 2))
    tested = admitted = 0
    examples = []
    # i gains r; j loses r. Rotate so i is the last letter of U
    # and j the last letter of V. Every ordered pair and valid r occurs.
    for i in range(k):
        for j in range(k):
            if i == j:
                continue
            cut = (j + 1) % k
            rot = word[cut:] + word[:cut]
            ulen = (i - cut) % k + 1
            u, v = rot[:ulen], rot[ulen:]
            require(u and v and v[-1] == word[j], "nonempty complementary arcs")
            nr = numerator(rot, g)
            nu, nv = numerator(u, g), numerator(v, g)
            require(nr == g ** len(v) * nu + 2 ** sum(u) * nv, "concatenated numerator")
            require(gcd(abs(delta), nr) == full_gcd, "rotation-invariant full gcd")
            for r in range(1, v[-1]):
                target = list(rot)
                target[ulen - 1] += r
                target[-1] -= r
                nt = numerator(target, g)
                p, q = (2**r - 1) * nu, (2**r - 1) * nv
                require(nt - nr == 2 ** sum(u) * q, "two-position charge")
                yes = nt % full_gcd == 0
                require(
                    yes == (p % full_gcd == 0) == (q % full_gcd == 0),
                    "both complementary arc admission criteria",
                )
                require(
                    0 < p < 2 ** (a - k) * (g ** len(u) - 2 ** len(u)), "U charge bound"
                )
                require(
                    0 < q < 2 ** (a - k) * (g ** len(v) - 2 ** len(v)), "V charge bound"
                )
                if full_gcd >= threshold:
                    require(
                        not yes, "large full divisor excludes every two-position edit"
                    )
                tested += 1
                admitted += yes
                if yes and len(examples) < 3:
                    examples.append(
                        dict(gain=i, loss=j, amount=r, cut=cut, target=target)
                    )
    return dict(
        K=k,
        A=a,
        determinant=str(delta),
        full_gcd=str(full_gcd),
        rigidity_threshold=str(threshold),
        rigid=full_gcd >= threshold,
        tested=tested,
        admitted=admitted,
        first_admitted=examples,
    )


def rotate_bits(bits, amount, modulus, mask):
    amount %= modulus
    if amount == 0:
        return bits
    return ((bits << amount) & mask) | (bits >> (modulus - amount))


def binary_split(word, g=3, c=1):
    """Complete DP for one finite word; nonconstant H with H at the minimum=1.

    Source conductor is preserved in the containment sense G|rho_H.
    Ordinary sources have G=abs(Delta), where this is literal integer
    admission. On rational fixtures it is only conductor containment.
    """
    delta, n, xs = data(word, g, c)
    cut = xs.index(min(xs))
    word = word[cut:] + word[:cut]
    delta, n, xs = data(word, g, c)
    k = len(word)
    mod = gcd(abs(delta), n)
    require(mod <= 5_000_000, "explicit finite DP memory guard")
    # A numerator weight is the coefficient of its row's forcing.
    weights, a = [], 0
    for i, e in enumerate(word):
        weights.append(g ** (k - 1 - i) * 2**a % mod)
        a += e
    mask = (1 << mod) - 1
    # State0: last H=0 (a zero has occurred); state1: last H=1,
    # a zero has occurred; unbroken: H has been identically one.
    state0 = state1 = 0
    unbroken = 1 << weights[0]
    history = [(state0, state1, unbroken)]
    for i in range(1, k):
        new0 = state0 if word[i - 1] == 1 else state0 | state1 | unbroken
        new1 = rotate_bits(state0 | state1, weights[i], mod, mask)
        newu = rotate_bits(unbroken, weights[i], mod, mask)
        state0, state1, unbroken = new0, new1, newu
        history.append((state0, state1, unbroken))
    # The closing transition to H0=1 is always legal for e>=1.
    if not ((state0 | state1) & 1):
        return dict(
            K=k,
            A=a,
            cut=cut,
            full_gcd=mod,
            source_minimum=str(xs[0]),
            admitted=False,
            reached_residues=(state0 | state1).bit_count(),
        )
    state, residue = (0 if state0 & 1 else 1), 0
    h = [0] * k
    for i in range(k - 1, 0, -1):
        h[i] = int(state != 0)
        prev_residue = (residue - h[i] * weights[i]) % mod
        if state == 2:
            choices = (2,)
        elif state == 1:
            choices = (0, 1)
        elif word[i - 1] == 1:
            choices = (0,)
        else:
            choices = (0, 1, 2)
        valid = [s for s in choices if (history[i - 1][s] >> prev_residue) & 1]
        require(valid, "DP witness reconstruction")
        state, residue = valid[0], prev_residue
    h[0] = 1
    require(state == 2 and residue == weights[0], "fixed first forcing digit")
    require(0 < sum(h) < k, "proper nonconstant binary forcing")
    target = tuple(word[i] + h[(i + 1) % k] - h[i] for i in range(k))
    require(min(target) >= 1 and sum(target) == a, "legal equal-count target")
    nh = numerator(word, g, h)
    require(nh % mod == 0, "full source divisor admission")
    u = F(c * nh, delta)
    us = []
    for i, e in enumerate(word):
        us.append(u)
        u = (g * u + c * h[i]) / 2**e
    require(u == us[0], "closed component with binary forcing")
    _, nt, ys = data(target, g, c)
    require(nt % mod == 0, "full target conductor containment")
    for i in range(k):
        require(0 < us[i] < xs[i], "strict forcing-component bounds")
        require(ys[i] == (xs[i] + us[i]) / 2 ** h[i], "literal split target")
    require(ys[0] < xs[0] == min(xs), "strict original minimum decrease")
    ordinary = all(x.denominator == 1 for x in xs)
    if ordinary:
        require(
            all(y.denominator == 1 and y.numerator % 2 for y in ys),
            "ordinary target at every phase",
        )
    return dict(
        K=k,
        A=a,
        cut=cut,
        full_gcd=mod,
        admitted=True,
        source_minimum=str(min(xs)),
        target_minimum=str(min(ys)),
        source_ordinary=ordinary,
        target_ordinary=all(y.denominator == 1 for y in ys),
        source_word=word,
        binary_forcing=h,
        target_word=target,
        source_denominator=xs[0].denominator,
        target_denominator=ys[0].denominator,
        component_start=str(us[0]),
    )


def constants():
    require(3 * 64 < 49 * 4, "sqrt(3)/2 < 7/8")
    require(2 * 7**8 < 8**8, "(7/8)^8 < 1/2")
    # The stronger common-context estimate also needs K^2 and K^6.
    # For K=8j,...,8j+7, j>=64, K^2<2^(j-36).
    require((8 * 64 + 7) ** 2 < 2 ** (64 - 36), "finite-bound first block")
    require(
        (8 * (64 + 1) + 7) ** 2 < 2 * (8 * 64 + 7) ** 2, "finite-bound block induction"
    )
    # For K>=2^18, K^6<2^(floor(K/8)-18434).
    require((2**18 + 7) ** 6 < 2 ** (2**15 - 18434), "global-bound first block")
    require(136**6 < 2 * 128**6, "global-bound block induction")
    return "All rational initial and monotonicity inequalities passed."


def brute_split_exists(word, g=3, c=1):
    """Independent small-word completion check, without the residue DP."""
    _, _, xs = data(word, g, c)
    cut = xs.index(min(xs))
    word = word[cut:] + word[:cut]
    delta, n, xs = data(word, g, c)
    mod = gcd(abs(delta), n)
    k = len(word)
    found = 0
    for tail in product((0, 1), repeat=k - 1):
        h = (1,) + tail
        if all(h):
            continue
        f = tuple(word[i] + h[(i + 1) % k] - h[i] for i in range(k))
        if min(f) < 1:
            continue
        _, nt, ys = data(f, g, c)
        if nt % mod == 0 and min(ys) < min(xs):
            found += 1
    return found


def mixed_profile():
    word, h = (1, 1, 3, 2), (1, 1, 2, 0)
    target = tuple(word[i] + h[(i + 1) % 4] - h[i] for i in range(4))
    delta, n, xs = data(word)
    _, nt, ys = data(target)
    weights = []
    a = 0
    for i, e in enumerate(word):
        weights.append(3 ** (3 - i) * 2**a)
        a += e
    charge = sum(w * (2**hi - 2 ** h[0]) for w, hi in zip(weights, h))
    require(target == (1, 2, 1, 3) and delta == 47, "mixed profile words")
    require(
        n == 89 and nt == 85 and charge == -8,
        "signed charge gives exact numerator decrease",
    )
    require(2 ** h[0] * (nt - n) == charge, "weighted profile identity")
    require(min(ys) == F(85, 47) < min(xs) == F(89, 47), "mixed-profile minimum")
    require(h[0] < max(h), "strict decrease without maximum at the minimum")
    require(charge % delta != 0, "mixed charge does not supply ordinary admission")
    return dict(
        source=word,
        target=target,
        profile=h,
        weights=weights,
        source_minimum=str(min(xs)),
        target_minimum=str(min(ys)),
        integral_charge=charge,
        numerator_difference=nt - n,
        offsets=[str((x - y) / 2) for x, y in zip(xs, ys)],
    )


def run():
    native = {
        "minus3_5": ((1, 2), 3, -1),
        "minus3_17": ((1, 1, 1, 2, 1, 1, 4), 3, -1),
        "plus5_13": ((1, 1, 5), 5, 1),
        "plus5_17": ((1, 3, 3), 5, 1),
        "base3": ((2,), 3, 1),
    }
    pulses = {name: pulse_checks(tuple(w), g, c) for name, (w, g, c) in native.items()}
    pulses.update({name: pulse_checks(tuple(w)) for name, w in FIXTURES.items()})
    # Independent small cells exercise all positions, transfers and signs.
    small = dict(words=0, edits=0, rigid_words=0)
    for g in (3, 5):
        for k in range(2, 6):
            for word in product(range(1, 5), repeat=k):
                d = 2 ** sum(word) - g**k
                r = pulse_checks(word, g, 1 if d > 0 else -1)
                small["words"] += 1
                small["edits"] += r["tested"]
                small["rigid_words"] += r["rigid"]
    splits = {name: binary_split(tuple(w), g, c) for name, (w, g, c) in native.items()}
    splits.update({name: binary_split(tuple(w)) for name, w in FIXTURES.items()})
    brute = {
        name: brute_split_exists(tuple(w), g, c) for name, (w, g, c) in native.items()
    }
    brute.update(
        {
            name: brute_split_exists(tuple(FIXTURES[name]))
            for name in ("q59", "affine9", "module8")
        }
    )
    for name, count in brute.items():
        require(
            bool(count) == splits[name]["admitted"],
            "independent complete small profile check",
        )
    result = dict(
        pulse_tests=pulses,
        small_cells=small,
        binary_splits=splits,
        brute_split_counts=brute,
        mixed_profile=mixed_profile(),
        constants=constants(),
        standing="author first tests; no ordinary selection theorem",
    )
    result.pop("standing", None)
    return result
