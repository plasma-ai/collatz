"""Source-driven simultaneous changes; every accepted rank is primitive."""
from fractions import Fraction as F
from itertools import combinations
from common import check, phases, rank, primitive, canon
from selection import parity, exponent_word, describe, carry

def atomic(name, w, m=3, b=1, desired_q=None, depth=2, guard=False, normalize_each=False):
    w = canon(w)
    source_rank = rank(w, m, b)
    original_q = phases(w, m, b)[0].denominator
    if min(phases(w, m, b)) <= 0:
        return dict(name=name, rejected="negative source")
    qgoal = original_q if desired_q is None else desired_q
    paths = [describe(w, m, b)]
    scans = []
    while True:
        a, k = sum(w), len(w)
        d = 2**a-m**k
        bits = parity(w)
        ones = tuple(i for i, c in enumerate(bits) if c)
        zeros = tuple(i for i, c in enumerate(bits) if not c)
        q = paths[-1]["conductor"]
        best = None
        native = rejected_guard = strict = raw = 0
        seen = set()
        for nchanges in range(1, depth+1):
            for remove in combinations(ones, nchanges):
                for add in combinations(zeros, nchanges):
                    cbits = list(bits)
                    for i in remove:
                        cbits[i] = 0
                    for i in add:
                        cbits[i] = 1
                    raw += 1
                    y = F(b * carry(cbits, m), d)
                    qnew = y.denominator
                    if q % qnew:
                        continue
                    native += 1
                    if guard and qnew % qgoal and qgoal % qnew:
                        rejected_guard += 1
                        continue
                    v = canon(exponent_word(cbits))
                    if v in seen:
                        continue
                    seen.add(v)
                    rv = rank(v, m, b)
                    if rv >= rank(w, m, b) or rv >= source_rank or len(primitive(v)) == 1:
                        continue
                    strict += 1
                    key = (rv, v)
                    if best is None or key < best[0]:
                        best = (key, nchanges, remove, add)
        scans.append(dict(raw=raw, native=native, guarded_out=rejected_guard, strict_classes=strict))
        if best is None:
            break
        (_, w), nchanges, removed, added = best
        presented_word = list(w)
        if normalize_each:
            w = primitive(w)
        row = describe(w, m, b)
        row.update(exchanges=nchanges, removed=list(removed), added=list(added),
                   presented_word=presented_word)
        check(paths[-1]["conductor"] % row["conductor"] == 0, "each-step containment")
        paths.append(row)
        check(len(paths) < 100, "declared path cap")
    out = dict(name=name, depth=depth, retained_factor_guard=guard,
               normalize_each=normalize_each, requested_conductor=qgoal,
               original_rank=[source_rank[0], str(source_rank[1])], path=paths, scans=scans,
               final_in_requested_grid=qgoal % paths[-1]["conductor"] == 0)
    print("atomic", name, "depth", depth, "guard", guard, "steps", len(paths)-1,
          "last", paths[-1]["primitive_period"], paths[-1]["conductor"],
          paths[-1]["maximum"], flush=True)
    return out
