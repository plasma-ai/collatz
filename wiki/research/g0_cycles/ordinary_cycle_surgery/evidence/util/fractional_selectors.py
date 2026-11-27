"""Complete numerator-progression scans for the nine stated slopes."""
from fractions import Fraction as F
from math import gcd

from .core import require as need
from .inputs import FIXTURES, load_asset
from .integer_selectors import primitive
from .selector_core import cycle, decode, numerator


def select(word, slopes, minimum_rank=True):
    xs, delta = cycle(word)
    m = min(xs)
    need(delta > 0, "positive source")
    # Every positive target at these totals has a cut strictly below this bound.
    ceiling = m if minimum_rank else F(len(word) * 2**sum(word), 3 * delta)
    records = []
    by_slope = []
    for lam in slopes:
        p, q = lam.numerator, lam.denominator
        need(gcd(q, delta) == 1, "invertible chart denominator")
        checked = hits = 0
        for cut, x in enumerate(xs):
            src = word[cut:] + word[:cut]
            rho = numerator(src)
            N = (p * rho * pow(q, -1, delta)) % delta
            if not N % 2:
                N += delta
            top = min(ceiling * delta, lam * (rho + 5 * delta))
            while 0 < N < top:
                checked += 1
                alpha = (lam * (rho + 5 * delta) - N) / delta
                need(alpha > 0, "positive dual center")
                target = decode(len(word), sum(word), N)
                if target is not None:
                    ys, dd = cycle(target)
                    need(dd == delta and ys[0] == lam * (x + 5) - alpha,
                         "full closed affine return")
                    better = min(ys) < m if minimum_rank else (
                        len(primitive(target)) < len(word)
                        or sum(e > 1 for e in target) < sum(e > 1 for e in word))
                    if better:
                        hits += 1
                        records.append(dict(cut=cut, slope=str(lam), alpha=str(alpha),
                                            target=list(target), target_minimum=str(min(ys)),
                                            full_gcd=str(gcd(N, delta))))
                N += 2 * delta
        by_slope.append(dict(slope=str(lam), candidates=checked, hits=hits))
    return dict(minimum=str(m), bound=str(ceiling), slope_rows=by_slope, records=records)



def run():
    slopes = tuple(F(x) for x in load_asset("selector_scope.json")["fractional_slopes"])
    return {name: select(word, slopes) for name, word in FIXTURES.items()}
