"""Retained exact checks: affine returns."""

from fractions import Fraction as F
from math import gcd

from .core import require
from .inputs import FIXTURES, load_asset


def v2(x):
    x = F(x)
    require(x != 0 and x.denominator % 2 == 1, "nonzero odd denominator")
    n = abs(x.numerator)
    return (n & -n).bit_length() - 1


def affine(word):
    c = 0
    b = 0
    for e in word:
        c = 3 * c + 2**b
        b += e
    return len(word), b, c


def orbit(word):
    k, a, c = affine(word)
    d = 2**a - 3**k
    require(d > 0, "positive defect")
    x = F(c, d)
    xs = [x]
    for e in word:
        n = 3 * xs[-1] + 1
        require(v2(n) == e, "exact positive exponent")
        xs.append(n / 2**e)
    require(xs[-1] == x, "positive closed orbit")
    return xs[:-1], d, c


def primitive(word):
    for p in range(1, len(word) + 1):
        if len(word) % p == 0 and word == word[:p] * (len(word) // p):
            return word[:p]


def positive_path(y, k):
    states = [F(y)]
    word = []
    for _ in range(k):
        n = 3 * states[-1] + 1
        e = v2(n)
        require(e >= 1, "odd positive path")
        word.append(e)
        states.append(n / 2**e)
    return states, word


def guarded_return_controls():
    rows = []
    for y, k, a, endpoint, next_a, next_end in load_asset("helper_controls.json")[
        "open_guards"
    ]:
        xs, word = positive_path(y, k)
        require(
            y >= 33 and 3 * k < 2 * a and 5 * a < 8 * k,
            "actual countercycle minimum and ratio band",
        )
        require(sum(word) == a and xs[-1] == endpoint, "first return counts")
        require(all(x > y for x in xs[1:-1]), "strict open minimum guard")
        delta = 2**a - 3**k
        require(delta > 0, "positive defect at guarded return")
        z = F(2**a + delta * y, 3**k)
        z0 = z
        for e in word:
            require(z > 1, "canonical dual corridor")
            n = 3 * z - 1
            require(n > 0 and v2(n) == e, "native guarded dual valuation")
            z = n / 2**e
        require(z == 1 + y - endpoint and z > 1, "nonclosing endpoint defect")
        after, after_word = positive_path(endpoint, k)
        require(
            sum(after_word) == next_a and after[-1] == next_end,
            "successor loses fixed budget",
        )
        require(next_a != a, "not a forward invariant count domain")
        # Exhaust the proposed finite invariant-set repair on this open guard.
        edges = {}
        for candidate in range(3, y, 2):
            ys, ww = positive_path(candidate, k)
            if sum(ww) == a and 3 <= ys[-1] <= candidate:
                edges[candidate] = int(ys[-1])
        initial_size = len(edges)
        survivors = set(edges)
        rounds = 0
        while True:
            kept = {s for s in survivors if edges[s] in survivors}
            if kept == survivors:
                break
            survivors = kept
            rounds += 1
        require(not survivors, "open guards do not force invariant nonemptiness")
        rows.append(
            dict(
                start=y,
                K=k,
                A=a,
                endpoint=endpoint,
                word=word,
                states=list(map(str, xs)),
                dual_start=str(z0),
                dual_end=str(z),
                next_A=next_a,
                next_endpoint=next_end,
                invariant_initial_candidates=initial_size,
                invariant_pruning_rounds=rounds,
                invariant_survivors=sorted(survivors),
            )
        )
    return rows


def run():
    rows = load_asset("affine_witnesses.json")
    checked = 0
    summaries = {}
    for name, saved in rows.items():
        word = tuple(FIXTURES[name])
        source, delta, _ = orbit(word)
        require(str(min(source)) == saved["minimum"], "source minimum")
        local = []
        for r in saved["records"]:
            cut = r["cut"]
            src = word[cut:] + word[:cut]
            tgt = tuple(r["target"])
            target, dd, n = orbit(tgt)
            k, a, rho = affine(src)
            require(affine(tgt)[:2] == (k, a), "separate counts")
            lam, alpha = F(r["slope"]), F(r["alpha"])
            require(alpha > 0 and v2(alpha) == 0, "positive odd dual center")
            require(dd == delta, "full defect")
            require(
                F(n) == lam * (rho + 5 * delta) - alpha * delta,
                "full numerator identity",
            )
            require(target[0] == lam * (source[cut] + 5) - alpha, "phase chart")
            require(min(target) < min(source), "strict original minimum")
            require(str(min(target)) == r["target_minimum"], "saved minimum")
            require(str(gcd(n, delta)) == r["full_gcd"], "full gcd")
            # Check the identity as affine functions, not merely on the cycle.
            slope = F(3**k, 2**a)
            offset = 5 * lam - alpha
            require(
                lam * F(rho, 2**a) + offset == slope * offset + F(n, 2**a),
                "formal chart closure",
            )
            # The native negative orbit is forced by the target word.
            z = (2**a * alpha + n) / 3**k
            z0 = z
            for e in tgt:
                nz = 3 * z - 1
                require(nz > 0 and v2(nz) == e, "exact positive dual step")
                z = nz / 2**e
            require(z == alpha, "native dual endpoint")
            require(
                z0 == alpha + lam * (rho + 5 * delta) / 3**k,
                "source-derived dual start",
            )
            require(
                any(y > x for x, y in zip(source[cut:] + source[:cut], target)),
                "necessary synchronized crossing",
            )
            require(
                gcd(n, delta) == gcd(rho, delta),
                "denominator preserved on these witnesses",
            )
            p = primitive(tgt)
            local.append(
                dict(
                    cut=cut,
                    slope=str(lam),
                    alpha=str(alpha),
                    target_minimum=str(min(target)),
                    target_blocks=sum(e > 1 for e in tgt),
                    primitive_counts=[len(p), sum(p)],
                )
            )
            checked += 1
        summaries[name] = dict(
            source_counts=[len(word), sum(word)],
            source_blocks=sum(e > 1 for e in word),
            source_minimum=str(min(source)),
            verified_records=len(local),
            records=local,
        )
    guard_rows = guarded_return_controls()
    result = dict(
        verified_affine_returns=checked,
        sources=summaries,
        guarded_returns=guard_rows,
        standing="author-recorded finite witness replay; no universal selector",
    )
    result.pop("standing", None)
    return result
