"""Exact first tests for bounded edits of literal orbit words.

The theorem is proved in the accompanying attack, not by these fixtures.
Native signed and quinary controls retain disjoint cycles and satisfy the
lower bound; no coverage or convergence inference is made from edit cost.
"""

def need(condition, message):
    if not condition:
        raise RuntimeError(message)

def itinerary(start, length, multiplier=3, constant=1):
    states = [start]
    word = []
    x = start
    for _ in range(length):
        need(x > 0, 'positive orbit')
        word.append(x % 2)
        x = (multiplier * x + constant) // 2 if x % 2 else x // 2
        states.append(x)
    return (word, states)

def distance(first, second):
    row = list(range(len(second) + 1))
    for i, left in enumerate(first, 1):
        nxt = [i]
        for j, right in enumerate(second, 1):
            nxt.append(min(nxt[-1] + 1, row[j] + 1, row[j - 1] + (left != right)))
        row = nxt
    return row[-1]

def cycle(start, multiplier, constant):
    states = []
    seen = set()
    x = start
    while x not in seen:
        need(len(states) < 1000, 'unresolved control cycle')
        seen.add(x)
        states.append(x)
        x = (multiplier * x + constant) // 2 if x % 2 else x // 2
    need(x == start, 'control start must lie on its cycle')
    return states

def bound_holds(length, edits, height_bits, multiplier):
    if multiplier == 3:
        return 3 * length * 5 ** (edits + 1) < 5 * (height_bits + 1) * (8 ** (edits + 1) - 5 ** (edits + 1))
    return 3 * length * 2 ** (edits + 1) < 2 * (height_bits + 1) * (5 ** (edits + 1) - 2 ** (edits + 1))

def main():
    controls = []
    for multiplier, constant, first, second in [(3, -1, 1, 5), (3, -1, 5, 17), (5, 1, 1, 13), (5, 1, 1, 17)]:
        ca = cycle(first, multiplier, constant)
        cb = cycle(second, multiplier, constant)
        need(set(ca).isdisjoint(cb), 'disjoint native control cycles')
        records = []
        for length in [16, 32, 64, 128, 256, 512]:
            a, _ = itinerary(first, length, multiplier, constant)
            b, _ = itinerary(second, length, multiplier, constant)
            edits = distance(a, b)
            height_bits = max(first, second).bit_length()
            need(bound_holds(length, edits, height_bits, multiplier), 'edit lower bound')
            records.append(dict(length=length, edits=edits))
        controls.append(dict(multiplier=multiplier, constant=constant, first_cycle=ca, second_cycle=cb, records=records))
    joining = []
    for first, second in [(3, 1), (7, 3), (27, 31), (31, 15), (127, 7)]:
        a, sa = itinerary(first, 256)
        b, sb = itinerary(second, 256)
        common = [(i, sb.index(x), x) for i, x in enumerate(sa) if x in sb]
        need(common, 'literal joining fixture')
        i, j, x = common[0]
        need(sa[i] == sb[j] == x, 'exact common future')
        join_cost = distance(a[:i], b[:j])
        aligned_length = min(len(a) - i, len(b) - j)
        need(a[i:i + aligned_length] == b[j:j + aligned_length], 'common literal tail')
        need(distance(a[:i + aligned_length], b[:j + aligned_length]) <= join_cost, 'bounded edits after a real join')
        joining.append(dict(first=first, second=second, first_join=[i, j, x], prefix_join_edit_cost=join_cost, equal_length_distance=distance(a, b)))
    result = dict(disjoint_native_controls=controls, actual_joining_controls=joining, scope='bounded edit complexity collapses to an actual common future; growing complexity is not excluded')
    return result
