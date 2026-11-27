"""Exact finite-volume first-exit trace; cycles below the boundary contribute 0.

K(X) = zeta(2) + offset(X). Each offset is rational, computed by a finite
functional graph without assuming global orbit completion. Source mass outside
the interval is unchanged. The affine growing-ray control retains its source.
"""
from fractions import Fraction as F
from .record_clocks import require



def finite_volume(X, ray=False):
    def T(x):
        return 2*x+1 if ray else ((3*x+1)//2 if x & 1 else x//2)
    def g2(x):
        if ray:
            return F(2*x, 2*x+1)**2
        return F(3*x, 3*x+1)**2 if x & 1 else F(1)
    survival = {}
    for y in range(1, X):
        path, index, x = [], {}, y
        while x < X and x not in survival and x not in index:
            index[x] = len(path)
            path.append(x)
            x = T(x)
        if x >= X:
            value = F(1)
        elif x in survival:
            value = survival[x]
        else:
            value = F(0)  # a witnessed cycle inside [1,X)
        for x in reversed(path):
            value = g2(x)*value
            survival[x] = value
    interior = sum((survival[y]/y**2 for y in range(1, X)), F(0))
    raw_interior = sum((F(1, y*y) for y in range(1, X)), F(0))
    require(all(F(0) <= v <= F(1) for v in survival.values()),
            'positive carry bounds each source survival')
    return interior-raw_interior, interior, survival


def certificate():
    result = {}
    for label, ray in [('three_map', False), ('affine_ray', True)]:
        rows, prior = [], None
        for X in (16, 64, 256, 1024):
            offset, interior, survival = finite_volume(X, ray)
            if prior is not None:
                require(offset <= prior, 'height-stopped trace is monotone')
            prior = offset
            if ray:
                require(survival[1] >= F(1, 4), 'fixed ray source survives every boundary')
            rows.append({'threshold': X, 'escaping_sources_below_threshold':
                         sum(v > 0 for v in survival.values()),
                         'trace_lower_approx': float(interior+F(1, X)),
                         'trace_upper_approx': float(interior+F(1, X-1)),
                         'source_1_survival': str(survival[1])})
        result[label] = rows
    return result
