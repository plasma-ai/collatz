"""Finite starting-label check, distinct from exponent-word enumeration."""

from closed_cut_checks import need


def check_starting_labels():
    count = 0
    for n in range(3, 200001, 2):
        y, p, exponent_sum = n, 1, 0
        for _ in range(400):
            z = 3*y+1
            e = (z & -z).bit_length()-1
            y = z >> e
            p *= 3
            exponent_sum += e
            if p < (1 << exponent_sum):
                need(y < n, "first contracting prefix must descend in the declared range")
                count += 1
                break
        else:
            need(False, "start unresolved at the declared 400-step cap")
    need(count == 99999, "complete declared starting-label range")
    return count
