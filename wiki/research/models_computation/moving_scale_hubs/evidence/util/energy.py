"""Exact finite graph checks; no asymptotic inference."""

from collections import Counter, defaultdict
from fractions import Fraction

from util.graph import boundary_graph


def fibres(A, q, c):
    labels, times = boundary_graph(1, A, q, c)
    count, minimum = (Counter(), {})
    for n in range(1, A):
        if labels[n] >= A:
            b = labels[n]
            count[b] += 1
            minimum.setdefault(b, n)
    return (labels, times, count, minimum)


def minimum_transfer(A, q, c):
    _, _, old, old_min = fibres(A, q, c)
    labels, _, total, total_min = fibres(2 * A, q, c)
    groups = defaultdict(list)
    lost = []
    for b in old:
        target = b if b >= 2 * A else labels[b]
        if target >= 2 * A:
            groups[target].append(b)
        else:
            lost.append(b)
    new = Counter(labels[n] for n in range(A, 2 * A) if labels[n] >= 2 * A)
    k = (2 * A).bit_length()
    weight_functions = {
        "one": lambda m: 1,
        "log": lambda m: m.bit_length(),
        "power": lambda m: 9 ** (m.bit_length() - 1) * 8 ** (k - m.bit_length() + 1),
    }
    result = {"A": A, "map": [q, c], "weights": {}}
    for name, weight in weight_functions.items():
        initial = sum(weight(old_min[b]) * old[b] ** 2 for b in old)
        final = sum(weight(total_min[b]) * total[b] ** 2 for b in total)
        loss = sum(weight(old_min[b]) * old[b] ** 2 for b in lost)
        merge = minimum_drop = old_new = transported = 0
        for target, members in groups.items():
            mass = sum(old[b] for b in members)
            w = weight(total_min[target])
            if not total_min[target] == min(old_min[b] for b in members):
                raise ValueError(
                    "total_min[target] == min((old_min[b] for b in members))"
                )
            diagonal = sum(old[b] ** 2 for b in members)
            merge += w * (mass * mass - diagonal)
            minimum_drop += sum((weight(old_min[b]) - w) * old[b] ** 2 for b in members)
            old_new += 2 * w * mass * new[target]
            transported += w * mass * mass
        source = sum((weight(total_min[b]) * mass * mass for b, mass in new.items()))
        if not final - initial == merge + source + old_new - loss - minimum_drop:
            raise ValueError(
                "final - initial == merge + source + old_new - loss - minimum_drop"
            )
        if not transported - initial == merge - loss - minimum_drop:
            raise ValueError("transported - initial == merge - loss - minimum_drop")
        denominator = 8**k if name == "power" else 1
        result["weights"][name] = {
            "initial_numerator": initial,
            "final_numerator": final,
            "denominator": denominator,
            "loss_numerator": loss,
            "merge_numerator": merge,
            "minimum_drop_numerator": minimum_drop,
            "source_numerator": source,
            "old_new_numerator": old_new,
            "transported_numerator": transported,
            "transport_ratio": transported / initial,
            "violates_5_4_transport": transported**4 > 32 * initial**4,
            "minimum_drop_over_merge": minimum_drop / merge if merge else None,
        }
    return result


def uniform_power_failure():
    A = 183
    _, _, old, old_min = fibres(A, 3, 1)
    labels, _, _, total_min = fibres(2 * A, 3, 1)
    initial, transported, groups = (Counter(), Counter(), Counter())
    for b, mass in old.items():
        initial[old_min[b].bit_length() - 1] += mass * mass
        if labels[b] >= 2 * A:
            groups[labels[b]] += mass
    for b, mass in groups.items():
        transported[total_min[b].bit_length() - 1] += mass * mass
    if not dict(initial) == {4: 256, 5: 80, 6: 68, 7: 18}:
        raise ValueError("dict(initial) == {4: 256, 5: 80, 6: 68, 7: 18}")
    if not dict(transported) == {4: 1225, 5: 16, 6: 33, 7: 5}:
        raise ValueError("dict(transported) == {4: 1225, 5: 16, 6: 33, 7: 5}")
    lower = (
        1170
        - 368 * Fraction(5, 4)
        - 274 * Fraction(5, 4) ** 2
        - 80 * Fraction(5, 4) ** 3
    )
    if not lower == Fraction(1005, 8) > 0:
        raise ValueError("lower == Fraction(1005, 8) > 0")
    if not 5**32 > 2**73:
        raise ValueError("5 ** 32 > 2 ** 73")
    return {
        "A": A,
        "initial_coefficients": dict(initial),
        "transported_coefficients": dict(transported),
        "q_interval": "[1,5/4]",
        "exact_ratio_bound": ">5/2>2**(41/32)",
        "polynomial_lower_bound_after_dividing_q4": "1005/8",
    }
