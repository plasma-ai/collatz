"""Retained exact checks: distributed charge."""

from itertools import combinations
from math import gcd

from .core import require
from .inputs import FIXTURES, load_asset
from .sparse_surgery import data, numerator


def profile_record(source, target, g=3, c=1):
    delta, n, xs = data(source, g, c)
    _, nt, ys = data(target, g, c)
    charge = [0]
    for e, f in zip(source, target):
        charge.append(charge[-1] + f - e)
    require(charge[-1] == 0, "equal total and cyclic height")
    lo = min(charge)
    height = [z - lo for z in charge[:-1]]
    first = next((i for i, (e, f) in enumerate(zip(source, target)) if e != f), None)
    return dict(
        source=list(source),
        target=list(target),
        profile=height,
        first_difference=first,
        first_gains=(first is not None and target[first] > source[first]),
        initial_height=height[0],
        maximum_height=max(height),
        source_start=str(xs[0]),
        target_start=str(ys[0]),
        target_minimum=str(min(ys)),
        all_above_one=min(ys) > 1,
        strict_start=ys[0] < xs[0],
        full_gcd=gcd(abs(delta), n),
        preserves_conductor=nt % gcd(abs(delta), n) == 0,
        changed_positions=sum(e != f for e, f in zip(source, target)),
    )


def four_events(word, g=3, c=1):
    delta, n, xs = data(word, g, c)
    cut = xs.index(min(xs))
    word = word[cut:] + word[:cut]
    delta, n, xs = data(word, g, c)
    k = len(word)
    mod = gcd(abs(delta), n)
    weights = []
    a = 0
    for i, e in enumerate(word):
        weights.append(g ** (k - 1 - i) * 2**a)
        a += e
    prefix = [0]
    for w in weights:
        prefix.append(prefix[-1] + w)
    tested = negative = admitted = separated = 0
    best = None
    best_y = None
    for p, q, r, s in combinations(range(k), 4):
        if min(word[q], word[r]) < 2:
            continue
        # Prefix heights first gain, return to zero, fall below zero,
        # and regain zero. The two nonzero windows are disjoint.
        pos = prefix[q + 1] - prefix[p + 1]
        neg = prefix[s + 1] - prefix[r + 1]
        J = 2 * pos - neg
        require(J % 2 == 0, "integral half-charge")
        target = list(word)
        for i, d in ((p, 1), (q, -1), (r, -1), (s, 1)):
            target[i] += d
        nt = numerator(target, g)
        require(2 * (nt - n) == J, "paired-window charge identity")
        yes = J % mod == 0
        require(yes == (nt % mod == 0), "full gcd admission of paired charge")
        tested += 1
        negative += J < 0
        if not (J < 0 and yes):
            continue
        admitted += 1
        # A quantitative separation guard, chosen before the test:
        # every circular distance between changes is <=ceil(K/3).
        spread = max(q - p, r - q, s - r, k - s + p) <= (k + 2) // 3
        separated += spread
        if not spread:
            continue
        _, _, ys = data(target, g, c)
        require(ys[0] < min(xs), "literal target decreases original minimum")
        require(min(ys) > 1, "nontrivial retained distributed target")
        if best is None or ys[0] < best_y:
            best = profile_record(word, tuple(target), g, c)
            best.update(
                positions=[p, q, r, s],
                positive_window=str(pos),
                negative_window=str(neg),
                signed_charge=str(J),
                cut=cut,
                denominator=ys[0].denominator,
            )
            best_y = ys[0]
    return dict(
        K=k,
        A=sum(word),
        full_gcd=mod,
        tested=tested,
        negative_charges=negative,
        admitted_negative=admitted,
        separated_admitted_negative=separated,
        best=best,
    )


def run():
    pulse = {name: four_events(tuple(w)) for name, w in FIXTURES.items()}
    old = load_asset("affine_witnesses.json")
    aligned = []
    for name, row in old.items():
        source = tuple(FIXTURES[name])
        _, _, xs = data(source)
        i = xs.index(min(xs))
        source = source[i:] + source[:i]
        for r in row["records"]:
            target = tuple(r["target"])
            _, _, ys = data(target)
            j = ys.index(min(ys))
            target = target[j:] + target[:j]
            z = profile_record(source, target)
            require(
                z["strict_start"] and z["preserves_conductor"],
                "retained rational repairs at their separate minima",
            )
            z["name"] = name
            aligned.append(z)
    result = dict(
        four_event_tests=pulse,
        retained_minimum_alignments=aligned,
        standing="author exact first tests; full ordinary selection remains open",
    )
    result.pop("standing", None)
    return result
