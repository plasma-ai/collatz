"""Complete scalar search for componentwise literal returns."""

from .algebra import require, source, valuation


def candidates(bound, eps, divisor=1):
    """Enumerate every x' <= bound with bound-divisor*x' integral.

    Literal forcing is uniquely fixed by v_2(x'); the first correction
    determines every subsequent coordinate. The stated finite interval is
    complete. This checks returns, not arbitrary legal firing reachability.
    """
    require(divisor in (1, 2, 3), 'specified divisor domain')
    ceiling = lambda x: (x.numerator + x.denominator - 1) // x.denominator
    radius = (divisor-1)*ceiling(max(bound))
    shifts = range(ceiling(bound[0])) if divisor == 1 else range(-radius, radius+1)
    found = []
    for shift in shifts:
        initial = (bound[0]-shift)/divisor
        current, values, powers = initial, [], []
        for i, exponent in enumerate(eps):
            if current <= 0 or current > bound[i] or current.denominator % 2 == 0:
                break
            correction = bound[i]-divisor*current
            if correction.denominator != 1:
                break
            if divisor != 1 and abs(correction) > radius:
                break
            power = valuation(current.numerator, 2)
            values.append(current)
            powers.append(power)
            current = (3*current+2**power)/2**exponent
        else:
            if current != initial:
                continue
            word = [eps[i]+powers[(i+1) % len(eps)]-powers[i]
                    for i in range(len(eps))]
            require(min(word) >= 1, 'positive literal labels')
            require(source(word)[2] == [v/2**q for v, q in zip(values, powers)],
                    'same closed returned source')
            found.append((word, values))
    return found
