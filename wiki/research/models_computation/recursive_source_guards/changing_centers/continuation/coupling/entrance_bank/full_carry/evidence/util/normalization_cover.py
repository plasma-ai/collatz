"""An ordinary positive counterexample to compulsory normalization."""
from .common import need

def normalization_counterexample():

    def orbit(x):
        out = []
        while x not in out:
            out.append(x)
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        return out
    original = orbit(31)
    donor = orbit(27)
    need('original.index(167) == 23 and donor.index(167) == 26', original.index(167) == 23 and donor.index(167) == 26)
    need('112 == 168 * 2 // 3', 112 == 168 * 2 // 3)
    smaller = {}
    for Q in range(2, 32, 2):
        if Q % 3 == 0:
            continue
        path = orbit(Q - 1)
        need('1 in path and 111 not in path', 1 in path and 111 not in path)
        smaller[str(Q)] = path
    return dict(original=31, R=32, target=167, source_clock=23, donor_head=27, donor_price=28, donor_clock=26, normalized_target_head=111, normalized_target_price=112, canonical_heads_below_R=smaller)
