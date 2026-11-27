"""Complete cardinality-graded donor join on three fixed binary sources.

Each half is enumerated exactly; no donor-exchange cutoff is used.
An independent full-word loop checks all positive words of lengths 2--8."""

from __future__ import annotations

from math import comb, gcd
from itertools import product, combinations
from . import binary_shadow as shadow

from .core import require as need


def half_options(word, offset, g):
    # rho is the standard numerator, with dyadic prefix q.
    def walk(j, count, rho, q, mask, loss):
        if j == len(word):
            yield count, rho, mask, loss
            return
        index = offset + j
        e = word[j][0]
        marker = word[j][1]
        if e == 1:
            yield from walk(j + 1, count, (3 * rho + q) % g, (2 * q) % g, mask, loss)
        else:
            for d in (0, 1):
                f = 2 + marker - d
                yield from walk(
                    j + 1,
                    count + d,
                    (3 * rho + q) % g,
                    ((1 << f) * q) % g,
                    mask | (d << index),
                    loss + int(d == 1 and marker == 0),
                )

    yield from walk(0, 0, 0, 1, 0, 0)


def solve(name, word):
    delta, g, c, xs = shadow.rows(word)
    cut = min(range(len(xs)), key=xs.__getitem__)
    word = word[cut:] + word[:cut]
    xs = xs[cut:] + xs[:cut]
    k = len(word)
    split = k // 2
    marked = [(e, int(e == 2 and word[(i + 1) % k] == 1)) for i, e in enumerate(word)]
    demand = sum(t[1] for t in marked)
    left_base = sum(e + marker for e, marker in marked[:split])
    inv_right = pow(3 ** (k - split), -1, g)
    left = {}
    left_rows = 0
    for count, residue, mask, loss in half_options(marked[:split], 0, g):
        left_rows += 1
        key = (count, residue)
        if key not in left:
            left[key] = [1, mask, loss, int(loss == 0), {loss: 1}, {loss: mask}]
        else:
            row = left[key]
            row[0] += 1
            row[3] += int(loss == 0)
            if loss > row[2]:
                row[1:3] = [mask, loss]
            row[4][loss] = row[4].get(loss, 0) + 1
            row[5].setdefault(loss, mask)
    matches = nonidentity = right_rows = 0
    witnesses = []
    best_loss = -1
    losses = {}
    selected = {}
    for count, residue, mask, loss in half_options(marked[split:], split, g):
        right_rows += 1
        wanted_count = demand - count
        if not 0 <= wanted_count <= sum(e == 2 for e, _ in marked[:split]):
            continue
        a_left = left_base - wanted_count
        wanted = (-pow(2, a_left, g) * residue * inv_right) % g
        hit = left.get((wanted_count, wanted))
        if hit is None:
            continue
        multiplicity, left_mask, left_loss, zero_loss_count, left_losses, left_masks = (
            hit
        )
        matches += multiplicity
        nonidentity += multiplicity - (zero_loss_count if loss == 0 else 0)
        for left_degree, multiplicity_degree in left_losses.items():
            degree = left_degree + loss
            losses[degree] = losses.get(degree, 0) + multiplicity_degree
            selected.setdefault(degree, left_masks[left_degree] | mask)
        total_loss = left_loss + loss
        if total_loss <= best_loss:
            continue
        best_loss = total_loss
        fullmask = left_mask | mask
        f = [
            1 if e == 1 else 2 + marker - ((fullmask >> i) & 1)
            for i, (e, marker) in enumerate(marked)
        ]
        need(min(f) >= 1 and sum(f) == sum(word), "complete donor target counts")
        need(
            sum(e > 1 for e in f) == sum(e > 1 for e in word) - total_loss,
            "exact block loss",
        )
        ns = [shadow.num(f[i:] + f[:i]) for i in range(k)]
        need(all(n % g == 0 for n in ns), "complete full-G target at every phase")
        need(
            all(3 * ns[i] + delta == (1 << f[i]) * ns[(i + 1) % k] for i in range(k)),
            "exact target rows",
        )
        need(all(n > delta for n in ns), "all unit-rational target states above one")
        witnesses.append(
            dict(
                loss=total_loss,
                mask=fullmask,
                target_word=f,
                numerator=ns[0],
                min_numerator=min(ns),
                denominator=delta,
                gcd=gcd(delta, ns[0]),
                normalized_min=str(shadow.Fraction(min(ns), delta)),
                source_min=str(shadow.Fraction(min(xs), c)),
                minimum_smaller=min(ns) * c < min(xs) * delta,
            )
        )
    nleft = sum(e == 2 for e, _ in marked[:split])
    nright = sum(e == 2 for e, _ in marked[split:])
    need(
        left_rows == 1 << nleft and right_rows == 1 << nright,
        "complete half enumeration",
    )
    need(nonidentity == matches - 1, "unique loss-zero source target")
    need(
        any(w["loss"] == 0 for w in witnesses) or best_loss > 0,
        "identity or strict witness exists",
    )
    need(
        sum(losses.values()) == matches and losses.get(0) == 1,
        "complete block-loss histogram",
    )
    positive_degrees = sorted(d for d in losses if d > 0)
    first = None
    if positive_degrees:
        degree = positive_degrees[0]
        mask = selected[degree]
        f = [
            1 if e == 1 else 2 + marker - ((mask >> i) & 1)
            for i, (e, marker) in enumerate(marked)
        ]
        n = shadow.num(f)
        ns = [shadow.num(f[i:] + f[:i]) for i in range(k)]
        need(
            n % g == 0 and sum(e > 1 for e in f) == sum(e > 1 for e in word) - degree,
            "minimal-loss witness",
        )
        first = dict(
            loss=degree,
            target_word=f,
            numerator=n,
            gcd=gcd(delta, n),
            minimum=str(shadow.Fraction(min(ns), delta)),
            minimum_smaller=min(ns) * c < min(xs) * delta,
        )
    return dict(
        name=name,
        source=word,
        cut=cut,
        gcd=g,
        delta=delta,
        possible_donor_sets=comb(nleft + nright, demand),
        left_rows=left_rows,
        right_rows=right_rows,
        left_keys=len(left),
        admitted=matches,
        strict_block_targets=nonidentity,
        maximum_block_loss=best_loss,
        block_loss_histogram=losses,
        minimal_loss_witness=first,
        witnesses=witnesses,
    )


def small_check():
    """Independent direct full-word enumeration against the modular join."""
    checked = 0
    candidates = 0
    for k in range(2, 9):
        for word in product((1, 2), repeat=k):
            delta = (1 << sum(word)) - 3**k
            if delta <= 0:
                continue
            prefixes = [0]
            for e in word:
                prefixes.append(prefixes[-1] + e)
            rho = sum(3 ** (k - 1 - i) * (1 << prefixes[i]) for i in range(k))
            g = gcd(delta, rho)
            marked = [
                (e, int(e == 2 and word[(i + 1) % k] == 1)) for i, e in enumerate(word)
            ]
            demand = sum(m for e, m in marked)
            twos = [i for i, e in enumerate(word) if e == 2]
            brute = {}
            for donor in combinations(twos, demand):
                ds = set(donor)
                f = [
                    1 if e == 1 else 2 + marker - int(i in ds)
                    for i, (e, marker) in enumerate(marked)
                ]
                b = 0
                n = 0
                for i, e in enumerate(f):
                    n += 3 ** (k - 1 - i) * (1 << b)
                    b += e
                candidates += 1
                if n % g == 0:
                    loss = sum(e > 1 for e in word) - sum(e > 1 for e in f)
                    brute[loss] = brute.get(loss, 0) + 1
            split = k // 2
            left_base = sum(e + m for e, m in marked[:split])
            inv = pow(3 ** (k - split), -1, g)
            table = {}
            for d, n, mask, loss in half_options(marked[:split], 0, g):
                table[(d, n, loss)] = table.get((d, n, loss), 0) + 1
            joined = {}
            for d, n, mask, loss in half_options(marked[split:], split, g):
                dl = demand - d
                if dl < 0 or dl > sum(e == 2 for e, m in marked[:split]):
                    continue
                key = (-pow(2, left_base - dl, g) * n * inv) % g
                for ll in range(split + 1):
                    multiplicity = table.get((dl, key, ll), 0)
                    if multiplicity:
                        joined[ll + loss] = joined.get(ll + loss, 0) + multiplicity
            need(joined == brute, "independent small complete-word join count")
            checked += 1
    return dict(words=checked, candidate_words=candidates)


def run(fixtures):
    return dict(
        rows=[solve(name, list(fixtures[name])) for name in ("S1", "S2", "V7")],
        small_check=small_check(),
    )
