"""One literal noncanonical long bridge, with source price and full envelopes."""

from fractions import Fraction
from .recurrence_scope import orbit, order, step, require
from .recurrence_helpers import envelope


def prefix(n, horizon, q=3, c=1):
    x, a, carry, ones = (n, 1, 0, 0)
    word = []
    for t in range(horizon):
        e = x % 2
        word.append(str(e))
        a *= q**e
        carry = q**e * carry + c * e * 2**t
        ones += e
        x = step(x, q, c)
        require(2 ** (t + 1) * x == a * n + carry, ('carry', n, t, q, c))
    return dict(x=x, O=ones, C=carry, word=''.join(word))


def run():
    n, j, t, s = (270271, 5, 146, 65)
    m, rem = (n >> j, n % 2**j)
    a, b = (Fraction(1, 768), Fraction(-43699, 768))
    xp, yp = (prefix(n, t), prefix(m, s))
    x, y, o, q = (xp['x'], yp['x'], xp['O'], yp['O'])
    require(y == a * x + b, 'incidence')
    ac = Fraction(2) ** (t - s - j) * Fraction(3) ** (q - o)
    ratio = a / ac
    alpha = a * Fraction(3) ** (o - q) * Fraction(2) ** (s - t)
    require(ratio == Fraction(3**53, 2**84), ratio)
    require(alpha == Fraction(3**53, 2**89), alpha)
    require(a != ac, 'not noncanonical')
    lhs = (2**t * 3**q - a * 2 ** (s + j) * 3**o) * n
    rhs = (
        2**t * 3**q * rem
        - 2 ** (t + j) * yp['C']
        + a * 2 ** (s + j) * xp['C']
        + b * 2 ** (s + j + t)
    )
    require(lhs == rhs, 'two original carries')
    require(order(m) < order(n), 'source payment')
    xs, done = orbit(n)
    ys, done_y = orbit(m)
    require(done and done_y, 'incomplete full futures')
    loss = next((k for k, z in enumerate(xs) if order(z) < order(n)))
    require(loss == 170 and all((order(z) >= order(n) for z in xs[:170])), loss)
    index_y = {z: k for k, z in enumerate(ys)}
    merger_t = next((k for k, z in enumerate(xs) if z in index_y))
    merger_s = index_y[xs[merger_t]]
    require((merger_t, merger_s) == (250, 104), (merger_t, merger_s))
    dx, dy = (envelope(x), envelope(y))
    require(dy == 7, dy)
    cx = 3**o
    cy = 2 ** (t - j - s) * 3**q
    lift_error = cy - a * cx
    require(lift_error != 0, 'isolated pointwise row')
    frozen_output_clock = t - j
    exact_output_clock = t - j + 8
    frozen_output_weight = prefix(m, frozen_output_clock)['O']
    exact_required_weight = o - 1
    require(
        exact_required_weight > frozen_output_weight + 8,
        (
            'resonance extension not refuted',
            frozen_output_weight,
            exact_required_weight,
        ),
    )
    result = dict(
        n=n,
        m=m,
        j=j,
        remainder=rem,
        source_order=order(n),
        output_order=order(m),
        t=t,
        s=s,
        x=x,
        y=y,
        D_x=dx,
        D_y=dy,
        input_odd=o,
        output_odd=q,
        canonical_slope=str(ac),
        a=str(a),
        b=str(b),
        normalized_label=str(alpha),
        label_ratio=str(ratio),
        source_bit_lengths=(n.bit_length(), m.bit_length()),
        minimum_loss=loss,
        first_merger=(merger_t, merger_s, xs[merger_t]),
        input_word=xp['word'],
        output_word=yp['word'],
        carry_x=xp['C'],
        carry_y=yp['C'],
        lift_error=str(lift_error),
        exact_resonance_repair=dict(
            frozen_output_clock=frozen_output_clock,
            frozen_output_weight=frozen_output_weight,
            required_output_clock=exact_output_clock,
            required_output_weight=exact_required_weight,
            free_output_letters=8,
        ),
    )
    result['controls'] = []
    for odd_mult, sign in ((3, -1), (5, 1)):
        xq, yq = (prefix(n, t, odd_mult, sign), prefix(m, s, odd_mult, sign))
        oq, pq = (xq['O'], yq['O'])
        lhsq = (2**t * odd_mult**pq - a * 2 ** (s + j) * odd_mult**oq) * n
        rhsq = (
            2**t * odd_mult**pq * rem
            - 2 ** (t + j) * yq['C']
            + a * 2 ** (s + j) * xq['C']
            + b * 2 ** (s + j + t)
        )
        hit = yq['x'] == a * xq['x'] + b
        require((lhsq == rhsq) == hit, ('equivalence', odd_mult, sign))
        require(not hit, ('unexpected transferred witness', odd_mult, sign))
        result['controls'].append(
            dict(q=odd_mult, c=sign, x=xq['x'], y=yq['x'], same_row_hit=hit)
        )
    return result
