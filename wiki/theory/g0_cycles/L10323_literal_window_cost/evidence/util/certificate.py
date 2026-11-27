"""Exact compressed-word verification using outward integer intervals."""
from fractions import Fraction as F
from math import gcd


def need(condition, label):
    if not condition:
        raise ValueError(label)


def numerator(word, multiplier=3):
    value = total = 0
    for e in word:
        need(type(e) is int and e >= 1, 'positive exponent')
        value = multiplier*value+(1 << total)
        total += e
    return value


def least(word, multiplier=3, offset=1):
    total = sum(word)
    modulus = 1 << (total+1)
    result = ((1 << total)-offset*numerator(word, multiplier))*pow(
        multiplier**len(word), -1, modulus) % modulus
    need(0 < result < modulus and result % 2, 'positive odd source')
    return result


def trace(n, word, multiplier=3, offset=1):
    result = [n]
    for e in word:
        raw = multiplier*result[-1]+offset
        need(raw > 0 and raw % (1 << e) == 0, 'integral row')
        value = raw >> e
        need(value > 0 and value % 2, 'exact row valuation')
        result.append(value)
    return result


def floorq(value):
    return value.numerator//value.denominator


def ceilq(value):
    return -((-value.numerator)//value.denominator)


def normalized_power_bounds(base, power, divisor_exponent, grid):
    """Enclose base**power / 2**divisor_exponent without large powers.

    A triple (l,h,e) encloses its value in [l,h]*2**e/grid.
    Every division rounds outwards; all multiplications are positive.
    """
    def multiply(a, b):
        al, ah, ae = a
        bl, bh, be = b
        lo = (al*bl)//grid
        hi = (ah*bh+grid-1)//grid
        exponent = ae+be
        while hi > 2*grid:
            lo >>= 1
            hi = (hi+1) >> 1
            exponent += 1
        return lo, hi, exponent

    factor = (floorq(base*grid), ceilq(base*grid), 0)
    result = (grid, grid, 0)
    while power:
        if power & 1:
            result = multiply(result, factor)
        power >>= 1
        if power:
            factor = multiply(factor, factor)
    lo, hi, exponent = result
    exponent -= divisor_exponent
    if exponent >= 0:
        return F(lo << exponent, grid), F(hi << exponent, grid)
    return F(lo, grid << -exponent), F(hi, grid << -exponent)


def window_requirements(words, depth):
    """One source threshold per block, covering every cyclic window.

    The two blocks have the same first depth entries. Thus a window crossing
    a boundary depends on its own block only, regardless of the next choice.
    """
    need(words[0][:depth] == words[1][:depth], 'common boundary prefix')
    need(all(len(w) >= depth for w in words), 'window meets at most two blocks')
    requirements, positions = [], []
    for word in words:
        extended = word+words[0][:depth]
        gain, additive = F(1), F(0)
        maximum, arg = F(0), 0
        for i, e in enumerate(word):
            r = least(extended[i:i+depth])
            source = (r-additive)/gain
            if source > maximum:
                maximum, arg = source, i
            gain = 3*gain/(1 << e)
            additive = (3*additive+1)/(1 << e)
        requirements.append(maximum)
        positions.append(arg)
    return requirements, positions


def certify(data, bits=160):
    n, t, ascent = data['anchor'], data['depth'], data['ascent']
    prefix, suffix = data['prefix'], data['suffix']
    drops, count, ones = data['drops'], data['blocks'], data['ones']
    need(type(count) is int and type(ones) is int and 0 < ones < count,
         'mechanical block word')
    need(count >= 2 and ascent >= t and len(prefix) >= t and len(suffix) >= t,
         'protected parts and high windows')
    need(drops[1] == drops[0]+1, 'one-bit block variation')
    words = [prefix+[1]*ascent+[e]+suffix for e in drops]
    length = len(words[0])
    sums = [sum(w) for w in words]
    nums = [numerator(w) for w in words]
    gain_num = 3**length
    period, exponent_sum = length*count, sums[0]*count+ones
    need(gcd(period, exponent_sum) == 1, 'primitive full word')
    pvals = trace(n, prefix)
    # Solve the suffix backwards, then check it in the forward direction.
    qvals = [n]
    for e in reversed(suffix):
        raw = (qvals[-1] << e)-1
        need(raw % 3 == 0, 'literal inverse suffix')
        qvals.append(raw//3)
    qvals.reverse()
    need(trace(qvals[0], suffix) == qvals, 'suffix trace')
    need(min(pvals) > 1 and min(qvals) > 1, 'protected integer values above one')
    requirements, positions = window_requirements(words, t)
    for i in (0, 1):
        gain = F(gain_num, 1 << sums[i])
        additive = F(nums[i], 1 << sums[i])
        need(requirements[i] == max(F(n), (n-additive)/gain),
             'block windows are paid by its two dip endpoints')
    grid = 1 << bits
    rho_lo, rho_hi = normalized_power_bounds(
        F(gain_num, 1 << sums[0]), count, ones, grid)
    need(F(99, 100) < rho_lo <= rho_hi < 1, 'contracting full word')
    height_lo = F(period, 3)/(1-rho_lo)
    height_hi = F(period, 3)/(1-rho_hi)
    need(2**(t-2) < height_lo <= height_hi <= 2**(t-1), 'exact depth')
    need(125488401833 < height_lo <= height_hi < 125488401834,
         'reported height interval')

    def walk(lower, upper, check_sources=False):
        min_dip, max_dip = lower, upper
        margin, arg = None, None
        for i in range(count):
            bit = ((i+1)*ones)//count-(i*ones)//count
            need(bit in (0, 1), 'binary block selection')
            if check_sources:
                slack = F(lower, grid)-requirements[bit]
                if margin is None or slack < margin:
                    margin, arg = slack, i
                need(slack >= 0, f'literal windows in block {i}')
            e = sums[bit]
            lower = (gain_num*lower+nums[bit]*grid) >> e
            upper = (gain_num*upper+nums[bit]*grid+(1 << e)-1) >> e
            min_dip, max_dip = min(min_dip, lower), max(max_dip, upper)
        return lower, upper, min_dip, max_dip, margin, arg

    test = data['test_source']
    image_lo, image_hi, *_ = walk(test*grid, test*grid)
    residuals = [F(image_lo, grid)-test, F(image_hi, grid)-test]
    defects = [1-rho_hi, 1-rho_lo]
    corrections = [r/d for r in residuals for d in defects]
    fixed_lo, fixed_hi = F(test)+min(corrections), F(test)+max(corrections)
    need(floorq(fixed_lo) == floorq(fixed_hi) and fixed_lo > floorq(fixed_lo),
         'nonintegral fixed source')
    need(1678545164 < fixed_lo <= fixed_hi < 1678545165,
         'reported fixed source interval')
    _, _, dip_lo, dip_hi, margin, arg = walk(
        floorq(fixed_lo*grid), ceilq(fixed_hi*grid), True)
    need(F(dip_lo, grid) >= n, 'each protected dip exceeds the anchor')
    need(F(dip_hi, grid) < 3357078850 and margin > 268421221,
         'reported dip ceiling and source margin')
    # The ascent starts above pvals[-1]. The selected point has t more
    # exponent-one edges, hence its window modulus is exactly 2**(t+1).
    high_lower = (pvals[-1]+1)*F(3, 2)**(ascent-t)-1
    exposure_lower = (3*rho_lo*high_lower*(1-1/height_lo)
                      / (2**(t+1)*3**t))
    need(exposure_lower > 1, 'all homogeneous records are steep')
    need(exposure_lower > 2639, 'reported uniform exposure bound')
    # A concrete repair test: every block dip has this same window class,
    # and every dip is below its second positive representative.
    dip_class = least(prefix[:t])
    dip_modulus = 1 << (sum(prefix[:t])+1)
    need(dip_class == n and F(dip_hi, grid) < n+dip_modulus,
         'repeated singleton outgoing source class')
    return dict(period=period, exponent_sum=exponent_sum, depth=t,
                height=(height_lo, height_hi), rho=(rho_lo, rho_hi),
                fixed=(fixed_lo, fixed_hi), dips=(F(dip_lo, grid), F(dip_hi, grid)),
                requirements=requirements, positions=positions,
                margin=margin, margin_block=arg, exposure=exposure_lower,
                singleton_class=dip_class, singleton_modulus=dip_modulus)


def controls():
    """Native signs, multipliers and offsets retain their actual cycles."""
    for seed, multiplier, offset in ((1, 3, 1), (5, 3, -1), (17, 3, -1),
                                    (13, 5, 1), (17, 5, 1), (187, 3, 5),
                                    (217, 3, 59)):
        values, word, seen = [], [], set()
        current = seed
        while current not in seen:
            need(len(word) < 1000, 'control cycle limit')
            seen.add(current)
            values.append(current)
            raw = multiplier*current+offset
            e = (raw & -raw).bit_length()-1
            need(raw > 0 and e >= 1, 'native control row')
            word.append(e)
            current = raw >> e
        need(current == seed, 'native control closes at seed')
        for depth in (1, 2, 5, 13):
            for i, value in enumerate(values):
                block = [word[(i+j) % len(word)] for j in range(depth)]
                r = least(block, multiplier, offset)
                modulus = 1 << (sum(block)+1)
                need(value >= r and (value-r) % modulus == 0,
                     'native literal source, including integrality')
