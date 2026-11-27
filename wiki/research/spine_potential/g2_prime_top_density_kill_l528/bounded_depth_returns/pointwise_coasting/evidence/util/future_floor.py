"""Exact finite checks; author code, with optimization-safe obligations."""
from .arithmetic import require
from fractions import Fraction as F

def log_interval(integer, terms=120):
    z = F(integer - 1, integer + 1)
    low = 2 * sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), F(0))
    error = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return (low, low + error)

def tail(j, ratio):
    return ratio ** j * (j + 1 - j * ratio) / (1 - ratio) ** 2

def cycle_data(source, multiplier=3, sign=1):
    vals, seen = ([], {})
    z = source
    while z not in seen:
        require(z > 0, 'positive orbit left its domain')
        if len(vals) > 10000:
            raise RuntimeError('finite cycle check exceeded its cap')
        seen[z] = len(vals)
        vals.append(z)
        z = (multiplier * z + sign) // 2 if z % 2 else z // 2
    return (vals, seen[z])

def native_depth(z, multiplier, sign):
    value = (multiplier - 2) * z + sign
    require(value != 0, 'native shifted coordinate vanished')
    value = abs(value)
    return (value & -value).bit_length() - 1

def full_cycle_d(source, multiplier=3, sign=1):
    vals, cycle_start = cycle_data(source, multiplier, sign)
    return (max((3 * native_depth(z, multiplier, sign) - 2 * h for h, z in enumerate(vals))), min(vals[cycle_start:]))


def run():
    require(2*39**20 >= 40**20, "first geometric majorant failed")
    require(2*399**200 >= 400**200, "second geometric majorant failed")
    tails = []
    for j in (29, 100, 1000, 10000):
        bound = 2*(tail(j, F(39,40)) + 3*tail(j, F(399,400)))
        stop = j + 15
        partial = 2*sum(((h+1)*(F(39,40)**h+3*F(399,400)**h)
                         for h in range(j, stop)), F(0))
        rest = 2*(tail(stop, F(39,40)) + 3*tail(stop, F(399,400)))
        require(partial + rest == bound, "tail decomposition failed")
        tails.append({"J": j, "upper_approx": float(bound),
                      "ceiling": -(-bound.numerator//bound.denominator)})

    l2, u2 = log_interval(2)
    l3, u3 = log_interval(3)
    lo, hi = l2/u3, u2/l3
    p_old, p = 0, 1
    q_old, q = 1, 0
    clocks, extra = [], 0
    for _ in range(18):
        a = lo.numerator//lo.denominator
        require(a == hi.numerator//hi.denominator, "CF digit not certified")
        p_old, p = p, a*p + p_old
        q_old, q = q, a*q + q_old
        if q >= 1000:
            err_lo, err_hi = p*l3-q*u2, p*u3-q*l2
            require(err_hi < 0 or err_lo > 0, "unit is not certified nontrivial")
            absolute_upper = max(abs(err_lo), abs(err_hi))
            require(absolute_upper < F(2,q), "unit approximation bound failed")
            require(q**3 >= 32, "2/q <= q^(-2/5) failed")
            if err_hi < 0:
                # R<1 has the sign compatible with an output deposit. A
                # hypothetical valley at height floor~q^2 supplies enough
                # local reciprocal budget. No affine incidence is supplied.
                extra += q
                t = q**20
                floor = q*q//4
                require(extra <= t, "linear accumulated-clock check failed")
                require(0 <= p <= q+1, "invalid output odd count")
                require(absolute_upper < F(q+1, floor+1),
                        "finite-interval reciprocal budget failed")
                require(2**200 * floor <= q**200,
                        "2/q <= floor^(-1/200) failed")
                clocks.append({"p": p, "q": q, "output_gap": q+1,
                               "input_time": t, "clock_at_event": t+extra,
                               "log_unit_interval_approx": [float(err_lo), float(err_hi)],
                               "input_height_exponent_in_q": 80,
                               "hypothetical_joint_future_floor": floor})
        lo, hi = 1/(hi-a), 1/(lo-a)

    cycles = []
    for multiplier, sign, base in ((3,1,1), (3,-1,5), (5,1,1)):
        for r in (3, 8, 16, 32):
            z = base*2**r
            envelope, floor = full_cycle_d(z, multiplier, sign)
            require(envelope == 0, "shallow state control failed")
            require(floor == base, "cycle floor control failed")
            cycles.append({"multiplier": multiplier, "sign": sign,
                           "source": z, "depth_envelope": envelope,
                           "future_floor": floor})

    vals, _ = cycle_data(27)
    post_bit = []
    for t, z in enumerate(vals):
        if t >= (27).bit_length() and z > 1:
            d, floor = full_cycle_d(z)
            if d == 0:
                post_bit.append({"t": t, "x": z, "D": d, "future_floor": floor})
    require(bool(post_bit), "ordinary post-bit shallow control absent")

    residue_checks = []
    for multiplier, sign in ((3,1), (3,-1), (5,1)):
        checked = 0
        for n in range(1, 301):
            z, had_odd = n, False
            for _ in range(80):
                e = z % 2
                z = (multiplier*z+sign)//2 if e else z//2
                had_odd |= bool(e)
                if had_odd:
                    require(z % multiplier != 0, "post-odd unit invariant failed")
                    checked += 1
        residue_checks.append({"multiplier": multiplier, "sign": sign,
                               "checked_post_odd_states": checked})
    result = {"tail_majorants": tails, "clock_only_models": clocks,
              "shallow_cycle_controls": cycles,
              "fixed_source_27_post_bit_controls": post_bit,
              "post_odd_unit_controls": residue_checks}
    return result
