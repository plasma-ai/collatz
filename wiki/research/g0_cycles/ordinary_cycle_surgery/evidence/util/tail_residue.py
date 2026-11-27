"""Retained exact checks: tail residue."""

from math import gcd

from .core import require
from .distributed_charge import profile_record
from .inputs import FIXTURES
from .sparse_surgery import data, numerator, rotate_bits


def solve(word, g=3, c=1):
    delta, n, xs = data(word, g, c)
    cut = xs.index(min(xs))
    word = word[cut:] + word[:cut]
    delta, n, xs = data(word, g, c)
    k = len(word)
    mod = gcd(abs(delta), n)
    require(mod <= 5_000_000, "explicit residue-state memory guard")
    weights = []
    b = 0
    for i, e in enumerate(word):
        weights.append(g ** (k - 1 - i) * 2**b)
        b += e
    suffix = [0] * (k + 1)
    for i in range(k - 1, -1, -1):
        suffix[i] = suffix[i + 1] + weights[i]
    mask = (1 << mod) - 1
    attempts = []
    for q in range(1, k - 2):
        if word[q] < 2:
            continue
        # H_q=2 is a single upward pulse. The next phase is H=1,
        # so the later variable tail never directly drops from 2 to 0.
        up = weights[q]
        possible = [r for r in range(q + 2, k) if suffix[r] > 2 * up]
        if not possible:
            attempts.append(dict(up_phase=q, kind="no_dominating_suffix"))
            continue
        tail_start = max(possible)
        target_residue = (2 * up) % mod
        # V=1 marks the lower height zero; V=0 marks height one.
        # A 0->1 transition in V spends one source division and needs e>=2.
        state0, state1 = 1, 0
        history = [(state0, state1)]
        for i in range(1, k):
            zero = state0 | state1
            one = rotate_bits(
                state1 | (state0 if word[i - 1] >= 2 else 0), weights[i], mod, mask
            )
            if i <= q + 1:
                one = 0
            if i >= tail_start:
                zero = 0
            state0, state1 = zero, one
            history.append((state0, state1))
        if not ((state1 >> target_residue) & 1):
            attempts.append(
                dict(
                    up_phase=q,
                    tail_start=tail_start,
                    kind="residue_absent",
                    reachable=state1.bit_count(),
                )
            )
            continue
        v = [0] * k
        state, residue = 1, target_residue
        for i in range(k - 1, 0, -1):
            v[i] = state
            old = (residue - state * weights[i]) % mod
            choices = (0, 1) if state == 0 or word[i - 1] >= 2 else (1,)
            valid = [s for s in choices if (history[i - 1][s] >> old) & 1]
            require(valid, "tail witness backtracking")
            state, residue = valid[0], old
        require(state == 0 and residue == 0, "fixed initial tail state")
        down = sum(w * vi for w, vi in zip(weights, v))
        require(down >= suffix[tail_start] > 2 * up, "forced signed dominance")
        require((down - 2 * up) % mod == 0, "complete source divisor")
        h = [1 + int(i == q) - v[i] for i in range(k)]
        target = tuple(word[i] + h[(i + 1) % k] - h[i] for i in range(k))
        require(min(target) >= 1, "legal distributed target exponents")
        nt = numerator(target, g)
        require(2 * (nt - n) == 2 * up - down, "tail charge identity")
        record = profile_record(word, target, g, c)
        require(
            record["first_gains"]
            and record["strict_start"]
            and record["preserves_conductor"],
            "first-gain strict admitted target",
        )
        _, _, ys = data(target, g, c)
        require(ys[0] < min(xs), "original minimum decreases")
        require(min(ys) > 1, "retained target stays above the base state")
        record.update(
            cut=cut,
            up_phase=q,
            tail_start=tail_start,
            tail_bits=v,
            positive_weight=str(up),
            negative_weight=str(down),
            signed_charge=str(2 * up - down),
            source_denominator=xs[0].denominator,
            target_denominator=ys[0].denominator,
            ordinary=all(y.denominator == 1 for y in ys),
        )
        return dict(admitted=True, attempts=attempts, record=record)
    return dict(admitted=False, attempts=attempts)


def run():
    result = {name: solve(tuple(w)) for name, w in FIXTURES.items()}
    result["native_controls"] = {
        name: solve(w, g, c)
        for name, (w, g, c) in {
            "minus3_5": ((1, 2), 3, -1),
            "minus3_17": ((1, 1, 1, 2, 1, 1, 4), 3, -1),
            "plus5_13_twice": ((1, 1, 5) * 2, 5, 1),
            "plus5_17_twice": ((1, 3, 3) * 2, 5, 1),
        }.items()
    }
    result.pop("standing", None)
    return result
