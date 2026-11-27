"""Full bidisk residuals with integer coefficients and common denominators."""

from collections import defaultdict
from fractions import Fraction
from math import gcd
from graph import orbit, require


def multiply(h, F):
    out = defaultdict(int)
    for (t, x), c in h.items():
        for (u, y), d in F.items():
            out[t + u, x + y] += c * d
    return {k: c for k, c in out.items() if c}

def norm(h):
    return sum((c * c for c in h.values()))

def product_rows(h, F):
    """Emit whole time rows, so every terminal is charged without a huge dict."""
    hrows, frows = (defaultdict(dict), defaultdict(dict))
    for (t, x), c in h.items():
        hrows[t][x] = c
    for (t, x), c in F.items():
        frows[t][x] = c
    for t in range(max(hrows) + max(frows) + 1):
        row = defaultdict(int)
        for u, fr in frows.items():
            for x, c in hrows.get(t - u, {}).items():
                for y, d in fr.items():
                    row[x + y] += c * d
        yield (t, {x: c for x, c in row.items() if c})

def product_info(h, F):
    squared, support, last = (0, 0, 0)
    for t, row in product_rows(h, F):
        squared += sum((c * c for c in row.values()))
        support += len(row)
        if row:
            last = t
    return (squared, support, last)

def energy(h, den, F):
    return Fraction(norm(h) + product_info(h, F)[0], den * den)

def gradient(h, F):
    out = defaultdict(int, h)
    for t, row in product_rows(h, F):
        for (u, y), d in F.items():
            if t >= u:
                for x, c in row.items():
                    if x >= y:
                        out[t - u, x - y] += c * d
    out.pop((0, 0), None)
    return {k: c for k, c in out.items() if c}

def improve(h, den, F):
    R = gradient(h, F)
    require(R and (0, 0) not in R, 'complete residual identity: R and (0, 0) not in R')
    rho = norm(R)
    gamma = rho + product_info(R, F)[0]
    step = Fraction(rho, gamma)
    hs = {k: step.denominator * c for k, c in h.items()}
    for k, c in R.items():
        hs[k] = hs.get(k, 0) - step.numerator * c
    hs = {k: c for k, c in hs.items() if c}
    ds = den * step.denominator
    common = gcd(ds, *hs.values())
    hs = {k: c // common for k, c in hs.items()}
    ds //= common
    require(hs[0, 0] == ds and all((t >= 0 and x >= 0 for t, x in hs)), 'complete residual identity: hs[0, 0] == ds and all((t >= 0 and x >= 0 for t, x in hs))')
    decrease = Fraction(rho * rho, gamma * den * den)
    require(energy(hs, ds, F) == energy(h, den, F) - decrease, 'complete residual identity: energy(hs, ds, F) == energy(h, den, F) - decrease')
    return (hs, ds, decrease)

def run(n, cuts, steps):
    xs = orbit(n, count=max(cuts), repeat_stop=False)
    h, den = ({(0, 0): 1}, 1)
    out = []
    oldF = None
    for N, count in zip(cuts, steps):
        F = {(t, x): 1 for t, x in enumerate(xs[:N])}
        entry = energy(h, den, F)
        boundary = entry - energy(h, den, oldF) if oldF is not None else Fraction(0)
        decreases = []
        for _ in range(count):
            h, den, decrease = improve(h, den, F)
            decreases.append(decrease)
        product_norm, product_support, product_degree = product_info(h, F)
        E = energy(h, den, F)
        require(E == entry - sum(decreases), 'complete residual schedule balance')
        record = {
            'source': str(n), 'cut': N, 'steps': count,
            'entry_energy': str(entry), 'signed_boundary_cost': str(boundary),
            'complete_savings': str(sum(decreases)), 'energy': str(E),
            'norm_h': str(Fraction(norm(h), den * den)),
            'norm_product': str(Fraction(product_norm, den * den)),
            'normalized_coefficient': 1, 'support': len(h),
            'product_support': product_support,
            'coefficient_time13_space0': str(Fraction(h.get((13, 0), 0), den)),
            'time_degree': max(t for t, _ in h),
            'product_time_degree': product_degree,
            'exact_energy_numerator': str(E.numerator),
            'exact_energy_denominator': str(E.denominator),
        }
        out.append(record)
        oldF = F
    return out
