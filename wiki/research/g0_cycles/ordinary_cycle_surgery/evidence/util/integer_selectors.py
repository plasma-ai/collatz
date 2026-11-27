"""Complete integer-center selector scans at the stated slope and words."""
from fractions import Fraction as F

from .core import require as need
from .inputs import FIXTURES, load_asset
from .selector_core import cycle, decode, numerator


def primitive(w):
    for d in range(1, len(w) + 1):
        if len(w) % d == 0 and w == w[:d] * (len(w) // d):
            return w[:d]

def centers(x, minimum, lam):
    top = lam * (x + 5)
    low = max(F(0), top - minimum)
    a = low.numerator // low.denominator + 1
    if a % 2 == 0:
        a += 1
    while a < top:
        yield a
        a += 2

def full_select(word, slopes=(F(1, 3),)):
    xs, delta = cycle(word)
    need(delta > 0, "positive defect")
    m = min(xs)
    rows, checked, valid_numerators = [], 0, 0
    for cut, x in enumerate(xs):
        src = word[cut:] + word[:cut]
        rho = numerator(src)
        for lam in slopes:
            for alpha in centers(x, m, lam):
                checked += 1
                N = lam * (rho + 5 * delta) - alpha * delta
                if N.denominator != 1:
                    continue
                valid_numerators += 1
                tgt = decode(len(src), sum(src), int(N))
                if tgt is None:
                    continue
                ys, dd = cycle(tgt)
                need(dd == delta and ys[0] == lam * (x + 5) - alpha, "chart endpoint")
                need(min(ys) < m, "strict original minimum")
                need(xs[0].denominator == ys[0].denominator, "full denominator")
                rows.append(dict(cut=cut, slope=str(lam), alpha=alpha,
                                 target=list(tgt), target_minimum=str(min(ys)),
                                 blocks=sum(e > 1 for e in tgt),
                                 primitive_counts=[len(primitive(tgt)), sum(primitive(tgt))]))
    return dict(counts=[len(word), sum(word)], minimum=str(m),
                denominator=str(xs[0].denominator), tested=checked,
                integer_numerators=valid_numerators, hits=len(rows), first=rows[:8])



def run():
    scope = load_asset("selector_scope.json")
    output = {name: full_select(word, (F(scope["integer_slope"]),))
              for name, word in FIXTURES.items()}
    p, q = tuple(scope["P"]), tuple(scope["Q"])
    family = []
    for r in range(1, scope["grouped_max"]+1):
        for s in range(1, scope["grouped_max"]+1):
            word = p*r+q*s
            xs, delta = cycle(word)
            if delta <= 0 or min(xs) <= 1:
                continue
            result = full_select(word, (F(scope["integer_slope"]),))
            family.append(dict(r=r, s=s, **result))
    need(len(family) == 169, "complete grouped source domain")
    need(sum(row["hits"] > 0 for row in family) == 38,
         "exact grouped source members with a successful center")
    output["grouped"] = family
    return output
