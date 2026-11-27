"""Check the retained cyclic word and reconstruct its integer window roots."""
from fractions import Fraction

L = 22
BRANCH = ((16,9,0),(32,27,1),(64,81,5))

def require(test,message):
    if not test:
        raise ValueError(message)

def cyclic_distinct(word):
    ext = word + word[:L - 1]
    return len({tuple(ext[i:i + L]) for i in range(len(word))}) == len(word)


def aff(word):
    a = k = t = 0
    for j in word:
        p, q, u = BRANCH[j]
        t = q * t + (1 << a) * u
        a += j + 4
        k += j + 2
    return a, k, t



def check_windows(path):
    raw=path.read_text().strip()
    require(len(raw)==193361 and set(raw)<=set('012'),'word input domain')
    w=list(map(int,raw))
    k=sum(w)+2*len(w)
    a=k+2*len(w)
    B = len(w)
    require(1 << a > 3**k, 'total contraction fails')
    require(cyclic_distinct(w), 'cyclic windows are not unique')
    # Unique length-L factors imply primitivity of the cyclic word.


    # Rational logarithm enclosure, verified by integer powers. It certifies the
    # entire drift strip without retaining enormous powers for every prefix.
    den = 10000
    lo, hi = 15849, 15850
    require(2**lo < 3**den < 2**hi, 'logarithm enclosure fails')
    # Use much sharper rational bounds from a positive atanh series.
    def log_interval(x, n=120):
        t = Fraction(x - 1, x + 1)
        s = 2 * sum(t**(2 * j + 1) / (2 * j + 1) for j in range(n))
        error = 2 * t**(2 * n + 1) / ((2 * n + 1) * (1 - t*t))
        return s, s + error

    l2, u2 = log_interval(2)
    l3, u3 = log_interval(3)
    ratio_lo, ratio_hi = l3 / u2, u3 / l2
    scale = 10**30
    cl = (ratio_lo.numerator * scale) // ratio_lo.denominator - scale
    ch = -((-ratio_hi.numerator * scale) // ratio_hi.denominator) - scale
    sk = 0
    low = high = 0
    for i, j in enumerate(w, 1):
        sk += j + 2
        low = min(low, sk * cl - 2 * i * scale)
        high = max(high, sk * ch - 2 * i * scale)
    require(low > -1000001 * scale // 1000000, 'lower strip boundary fails')
    require(high < 1000001 * scale // 1000000, 'upper strip boundary fails')

    # Rolling affine data for each length-L future window.
    future = []
    aa, kk, tt = aff(w[:L])
    for i in range(B):
        future.append((aa, kk, tt))
        old, new = w[i], w[(i + L) % B]
        p, q, u = BRANCH[old]
        aa0, kk0 = aa - old - 4, kk - old - 2
        rest_t = (tt - 3**kk0 * u) // p
        require(p * rest_t == tt - 3**kk0 * u, 'rolling division fails')
        pp, qq, uu = BRANCH[new]
        aa, kk, tt = aa0 + new + 4, kk0 + new + 2, qq * rest_t + (1 << aa0) * uu
    require((aa, kk, tt) == future[0], 'rolling cycle did not close')

    inv_future, inv_past, inv_crt = {}, {}, {}
    moduli = [(1 << future[i][0]) * 3**future[(i - L) % B][1] for i in range(B)]
    H = max(moduli)
    states = []
    for i, (af, kf, tf) in enumerate(future):
        ap, kp, tp = future[(i - L) % B]
        pf, qp = 1 << af, 3**kp
        key = (af, kf)
        if key not in inv_future:
            inv_future[key] = pow(3**kf, -1, pf)
        keyp = (ap, kp)
        if keyp not in inv_past:
            inv_past[keyp] = pow(1 << ap, -1, qp)
        keyc = (af, kp)
        if keyc not in inv_crt:
            inv_crt[keyc] = pow(pf, -1, qp)
        r = (-tf * inv_future[key]) % pf
        s = (tp * inv_past[keyp]) % qp
        x = r + pf * (((s - r) * inv_crt[keyc]) % qp)
        x += max(0, (H - x + moduli[i] - 1) // moduli[i]) * moduli[i]
        require(H <= x < 2 * H, 'height box fails')
        require((3**kf * x + tf) % pf == 0, 'future cylinder fails')
        require(((1 << ap) * x - tp) % qp == 0, 'past cylinder fails')
        states.append(x)
    require(len(set(states)) == B, 'states are not distinct')
    require(2 * H < B**15, 'claimed sub-B^15 height fails')

    # Replay actual native windows independently in both directions. The windows
    # are genuine finite paths; adjacent selected states need not glue.
    native_checks = 0
    for i, x in enumerate(states):
        y = x
        for j in range(L):
            p, q, t = BRANCH[w[(i + j) % B]]
            require((q * y + t) % p == 0, 'nonintegral forward step')
            y = (q * y + t) // p
            require(y > 11, 'forward real guard fails')
            native_checks += 1
        y = x
        for j in range(1, L + 1):
            p, q, t = BRANCH[w[(i - j) % B]]
            require((p * y - t) % q == 0, 'nonintegral backward step')
            y = (p * y - t) // q
            require(y > 11, 'backward real guard fails')
            native_checks += 1

    defects = [BRANCH[w[i]][0] * states[(i + 1) % B]
               - BRANCH[w[i]][1] * states[i] - BRANCH[w[i]][2] for i in range(B)]
    require(any(defects), 'unexpected ordinary cycle')
    overlaps = [(1 << future[i][0]) * 3**future[(i + 1 - L) % B][1]
                for i in range(B)]
    require(all(t % m == 0 for t, m in zip(defects, overlaps)),
            'overlap defect divisibility fails')
    quotients = [t // m for t, m in zip(defects, overlaps)]
    out = dict(B=B, L=L, A=a, K=k, H=str(H), H_bits=H.bit_length(),
               maximum_state=str(max(states)), minimum_state=str(min(states)),
               sub_B_power_15=2*H < B**15, native_block_checks=native_checks,
               nonzero_edge_defects=sum(t != 0 for t in defects),
               overlap_quotient_min=min(quotients), overlap_quotient_max=max(quotients),
               overlap_quotient_nonzero_min=min(abs(t) for t in quotients if t),
               first_edge_defect=str(defects[0]),
               drift_lower_numerator=low, drift_upper_numerator=high,
               drift_denominator=scale,
               scope='cyclic symbolic word and distinct positive ordinary window roots; no gluing')
    return out
