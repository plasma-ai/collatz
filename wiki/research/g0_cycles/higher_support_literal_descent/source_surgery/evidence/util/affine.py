"""Full incident affine identities, coefficient closure and four-phase evaluation."""
from fractions import Fraction as F
from common import check, phases, rank, primitive, prefix

def smooth(d, primes):
    for p in primes:
        while d % p == 0:
            d //= p
    return d == 1


def certificate(name, w, v, c0, m=3, b=1):
    check(len(w) == len(v) and sum(w) == sum(v), "same full counts")
    xs, ys = phases(w, m, b), phases(v, m, b)
    c, d = c0, ys[0] - c0 * xs[0]
    check(c != 0 and smooth(c.denominator, (2, m)) and smooth(d.denominator, (2, m)),
          "initial localized affine map")
    maps = []
    four_phase = []
    source_sum = target_sum = 0
    for i, (a, e) in enumerate(zip(w, v)):
        check(ys[i] == c * xs[i] + d, "phase evaluation")
        check(smooth(c.denominator, (2, m)) and smooth(d.denominator, (2, m)), "phase locality")
        maps.append([str(c), str(d)])
        # Eliminate the affine constant using a positive weighted sum of three
        # actual source rows.  On the retained source these are four distinct
        # phases and the coefficients are all dyadic.
        rb = d / b
        coefficients = [c-F(m,4)*rb,
                        F(2**w[i]-m,4)*rb,
                        (F(2**w[(i+1)%len(w)],4)-F(m,2))*rb,
                        F(2**w[(i+2)%len(w)],2)*rb]
        check(sum(coefficients[j]*xs[(i+j)%len(w)] for j in range(4)) == ys[i],
              "four actual source phases")
        four_phase.append([str(t) for t in coefficients])
        cp = c * F(2 ** a, 2 ** e)
        dp = (m * d + b * (1 - c)) / 2 ** e
        # H_next o F_a = F_e o H on every input, not just source values.
        check(cp * F(m, 2 ** a) == F(m, 2 ** e) * c, "edge slope")
        check(cp * F(b, 2 ** a) + dp == F(m, 2 ** e) * d + F(b, 2 ** e), "edge intercept")
        c, d = cp, dp
        source_sum += a
        target_sum += e
    check(c == c0 and d == ys[0] - c0 * xs[0], "affine-state closure")
    target_q = ys[0].denominator
    check(xs[0].denominator % target_q == 0, "conductor containment")
    return dict(name=name, m=m, b=b, source=w, target=v,
                source_phases=[str(x) for x in xs], target_phases=[str(y) for y in ys],
                maps=maps, four_phase_coefficients=four_phase,
                source_q=xs[0].denominator, target_q=target_q,
                source_rank=[rank(w,m,b)[0], str(rank(w,m,b)[1])],
                target_rank=[rank(v,m,b)[0], str(rank(v,m,b)[1])],
                positive=min(ys)>0, strict_rank=rank(v,m,b)<rank(w,m,b),
                nonfixed=len(set(ys))>1)


def certify(name, w, v, m=3, b=1):
    w = tuple(w)
    primitive_target = primitive(tuple(v))
    check(len(w) % len(primitive_target) == 0, "whole-count presentation available")
    v = primitive_target * (len(w)//len(primitive_target))
    check(sum(w) == sum(v), "target full total")
    x, y = phases(w, m, b)[0], phases(v, m, b)[0]
    cancel = x.denominator//y.denominator
    check(x.denominator % y.denominator == 0, "selected native target")
    c0 = None
    for e in range(max(0, cancel.bit_length()-1), max(0, cancel.bit_length()-1)+128):
        candidate = F(cancel, 2**e)
        if smooth((y-candidate*x).denominator, (2,)):
            c0 = candidate
            break
    if c0 is None:
        q = y.denominator
        t = (y.numerator*pow(x.numerator, -1, q)) % q or q
        c0 = F(cancel*t)
    out = certificate(name, w, v, c0, m, b)
    check(out["positive"] and out["nonfixed"] and out["strict_rank"], "selected target consumers")
    check(len(set(out["source_phases"][:4])) == 4 if len(w) >= 4 else True,
          "four distinct actual source phases where source period permits")
    return out


def quotient_product(w, h):
    k, a = len(w), sum(w)
    u = [2 ** s for s in prefix(w)][::-1]
    result = [F(0)] * k
    for i, ui in enumerate(u):
        for j, hj in enumerate(h):
            result[(i+j) % k] += ui * hj * (2 ** a if i+j >= k else 1)
    return result
