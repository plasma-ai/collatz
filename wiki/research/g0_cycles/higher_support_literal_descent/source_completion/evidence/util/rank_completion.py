"""Follow actual edges inside a declared bound and retain the original rank guard."""

from collections import Counter
from completion_common import F, odd_step, canonical


def run(starts, source, m, b, cap=100000, envelope=None):
    K, M = (len(source), max(source))
    bound = M if envelope is None else envelope
    cache = {}
    cycles = {}
    paths = {}
    outcomes = Counter()
    hits = {}
    examples = {}
    checks = 0
    for start, origin in sorted(starts.items()):
        x = start
        seen = {}
        path = []
        word = []
        reason = None
        cycle_key = None
        entry = None
        while True:
            if x <= 0 or (x >= bound if envelope is None else x > bound):
                reason = "height_escape"
                entry = x
                break
            if x in cache:
                reason, cycle_key = cache[x]
                entry = x
                break
            if x in seen:
                j = seen[x]
                target = tuple(path[j:])
                w = tuple(word[j:])
                cycle_key = canonical(target)
                rank = (len(target), max(target))
                reason = (
                    "lower_return"
                    if 1 < len(target) and rank < (K, M)
                    else "fixed_point"
                    if len(target) == 1
                    else "rank_failure"
                )
                cycles[cycle_key] = dict(
                    values=list(map(str, target)),
                    word=w,
                    period=len(target),
                    maximum=str(max(target)),
                    conductor=target[0].denominator,
                )
                entry = x
                break
            if len(cache) + len(path) >= cap:
                reason = "resource_boundary"
                entry = x
                break
            seen[x] = len(path)
            path.append(x)
            y, e = odd_step(x, m, b)
            if y is None or e == 0:
                reason = "invalid"
                entry = x
                break
            if start.denominator % y.denominator:
                raise ArithmeticError("native conductor containment")
            escapes = y >= bound if envelope is None else y > bound
            if m == 3 and b > 0 and (bound > b) and escapes:
                if e != 1 or x < F(2 * bound - b, 3):
                    raise ArithmeticError("escape through the top exponent-one strip")
            word.append(e)
            x = y
            checks += 1
        if reason != "resource_boundary":
            for v in path:
                cache[v] = (reason, cycle_key)
        outcomes[reason] += 1
        row = dict(
            start=origin,
            seed=str(start),
            reason=reason,
            entry=str(entry),
            followed_steps=len(path),
            prefix_values=list(map(str, path)),
            prefix_word=word,
        )
        if reason == "lower_return":
            hits.setdefault(cycle_key, dict(**cycles[cycle_key], route=row))
        else:
            examples.setdefault(reason, row)
    for r in cycles.values():
        target = tuple(map(F, r["values"]))
        w = r["word"]
        if len(set(target)) != len(target):
            raise ArithmeticError("primitive target")
        for i, x in enumerate(target):
            if m * x + b != 2 ** w[i] * target[(i + 1) % len(target)]:
                raise ArithmeticError("every literal edge and seam")
    for r in hits.values():
        if not (1 < r["period"] and (r["period"], F(r["maximum"])) < (K, M)):
            raise ArithmeticError("original source rank")
    return dict(
        starts=len(starts),
        visited=len(cache),
        actual_edges_checked=checks,
        bound=str(bound),
        bound_inclusive=envelope is not None,
        complete=not outcomes["resource_boundary"],
        outcomes=dict(outcomes),
        hits=list(hits.values()),
        failure_examples=examples,
        rejected_cycles=[v for k, v in cycles.items() if k not in hits],
    )
