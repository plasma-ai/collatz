"""First tests of record payment, original-source portfolios, and height clocks.

All arithmetic is exact. Finite trajectories close at their literal cycle;
none is used as a divergent integer example.
"""

from fractions import Fraction as Q

from .native import step, word_data
from .obligations import require
from .orbit_depth import discounted_depths, to_cycle


def records(z0, multiplier=3, sign=1):
    orbit, cycle = to_cycle(z0, sign=sign, multiplier=multiplier)
    mu, product, maximum, floor = (Q(1), Q(1), z0, z0)
    result = []
    for t, z in enumerate(orbit):
        require(z == mu * z0 * product, 'z == mu * z0 * product')
        if z > maximum:
            maximum = z
            if sign == 1:
                require(
                    product**2 <= Q(z, floor - 1), 'product ** 2 <= Q(z, floor - 1)'
                )
                require(
                    mu**2 >= Q(z * (floor - 1), z0 * z0),
                    'mu ** 2 >= Q(z * (floor - 1), z0 * z0)',
                )
            result.append(
                dict(time=t, z=z, floor=floor, mu=str(mu), forcing=str(product))
            )
        floor = min(floor, z)
        if z % 2:
            product *= Q(z + sign, z)
            mu /= 2
        else:
            mu *= Q(multiplier, 2)
    return result


def first_crossings(z0, numerator=5, denominator=4):
    orbit, cycle = to_cycle(z0)
    rows = []
    start = 0
    while start < cycle:
        z = orbit[start]
        finish = next(
            (
                j
                for j in range(start + 1, len(orbit))
                if denominator * orbit[j] >= numerator * z
            ),
            None,
        )
        if finish is None:
            break
        endpoint = orbit[finish]
        require(
            numerator * z <= denominator * endpoint,
            'numerator * z <= denominator * endpoint',
        )
        require(
            2 * denominator * endpoint < 3 * numerator * z,
            '2 * denominator * endpoint < 3 * numerator * z',
        )
        R = 2 * z - endpoint
        require(0 < R < z, '0 < R < z')
        _, w, o, E = word_data(z, finish - start)
        require(
            endpoint == Q(3**o * z + E, 2 ** len(w)),
            'endpoint == Q(3 ** o * z + E, 2 ** len(w))',
        )
        rows.append(
            dict(
                start=start,
                finish=finish,
                initial=z,
                endpoint=endpoint,
                remainder=R,
                word=w,
                multiplier=str(Q(3**o, 2 ** len(w))),
            )
        )
        start = finish
    return rows


def portfolio(n, bound):
    best = None
    for m in range(1, n):
        orbit, cycle = to_cycle(m + 1)
        ds, D = discounted_depths(orbit, cycle)
        for t, (z, d, envelope) in enumerate(zip(orbit, ds, D)):
            if envelope <= bound and (best is None or z > best['z']):
                best = dict(m=m, time=t, z=z, depth=d, D3=envelope)
    return best


def guarded_reflections(n):
    """Finite last-exit controls at a growing horizon, not infinite exits."""
    orbit, cycle = to_cycle(n + 1)
    ds, D = discounted_depths(orbit, cycle)
    rows = []
    z0 = n + 1
    record = z0
    for horizon, z in enumerate(orbit):
        if z <= record:
            continue
        record = z
        if z < 2 * z0:
            continue
        exit_time = max((j for j in range(horizon) if orbit[j] < 2 * z0))
        y = orbit[exit_time]
        require(y % 2 == 0 and 3 * y >= 4 * z0, 'y % 2 == 0 and 3 * y >= 4 * z0')
        R = 2 * z0 - y
        require(R % 2 == 0 and 2 <= R < z0, 'R % 2 == 0 and 2 <= R < z0')
        reflected, rc = to_cycle(R)
        rds, rD = discounted_depths(reflected, rc)
        rows.append(
            dict(
                horizon=horizon,
                height=z,
                source_depth=ds[horizon],
                source_D3=D[horizon],
                exit_time=exit_time,
                exit_value=y,
                remainder=R,
                output_steps_to_cycle=rc,
                output_maximum=max(reflected),
                output_start_D3=rD[0],
            )
        )
    return rows


def odd_elapsed(z, quota):
    t, o = (0, 0)
    while o < quota:
        o += int(z % 2 == 0)
        z = step(z)
        t += 1
    return (t, z)


def coupled_height_clock(n):
    z0 = n + 1
    crossings = first_crossings(z0)
    R = [row['remainder'] for row in crossings]
    a, b = (Q(1), Q(0))
    output, output_time, source_odds = (R[0], 0, 0)
    result = []
    for i in range(len(crossings) - 1):
        source_row, source_next = crossings[i : i + 2]
        input_word = source_row['word']
        o = input_word.count('1')
        source_odds += o
        elapsed, end = odd_elapsed(output, o)
        _, w, oo, E = word_data(output, elapsed)
        require(oo == o, 'oo == o')
        p = Q(3**o, 2**elapsed)
        c_out = Q(E, 2**elapsed)
        m_i = Q(source_row['multiplier'])
        m_next = Q(source_next['multiplier'])
        q_i, q_next = (2 - m_i, 2 - m_next)
        c_i = source_row['endpoint'] - m_i * source_row['initial']
        c_next = source_next['endpoint'] - m_next * source_next['initial']
        lam = m_i * q_next / q_i
        H = 2 * c_i * q_next / q_i - c_next
        require(R[i + 1] == lam * R[i] + H, 'R[i + 1] == lam * R[i] + H')
        new_a = a * p / lam
        b = p * b + c_out - new_a * H
        a = new_a
        output_time += elapsed
        source_time = source_row['finish']
        require(end == a * R[i + 1] + b, 'end == a * R[i + 1] + b')
        require(
            a
            == Q(2) ** (source_time - output_time)
            * (2 - Q(crossings[0]['multiplier']))
            / q_next,
            "a == Q(2) ** (source_time - output_time) * (2 - Q(crossings[0]['multiplier'])) / q_next",
        )
        lag = output_time - source_time
        pool_times = [(odd_elapsed(m + 1, source_odds)[0], m) for m in range(1, n)]
        best_time, best_m = min(pool_times)
        best_lag = best_time - source_time
        height = source_row['endpoint']
        result.append(
            dict(
                index=i + 1,
                source_time=source_time,
                source_height=height,
                source_odds=source_odds,
                output_time=output_time,
                output_height=end,
                output_word=w,
                lag=lag,
                a=str(a),
                b=str(b),
                input_return_multiplier=str(lam),
                input_innovation=str(H),
                height_bank_cost_squared=str(Q(2) ** (2 * lag) * Q(z0, height)),
                best_pool_m=best_m,
                best_pool_lag=best_lag,
                best_pool_cost_squared=str(Q(2) ** (2 * best_lag) * Q(z0, height)),
            )
        )
        output = end
    t_final = crossings[-1]['finish']
    z_final, w_final, o_final, _ = word_data(z0, t_final)
    bt, bm = min(((odd_elapsed(m + 1, o_final)[0], m) for m in range(1, n)))
    C = (z0 - 1).bit_length()
    cost_sq = Q(2) ** (2 * (bt - t_final)) * Q(z0, z_final)
    require(cost_sq > 2 ** (2 * C), 'cost_sq > 2 ** (2 * C)')
    return dict(
        rows=result,
        final_pool_test=dict(
            source_time=t_final,
            source_height=z_final,
            source_odds=o_final,
            best_m=bm,
            best_output_time=bt,
            best_lag=bt - t_final,
            cost_squared=str(cost_sq),
            allowed_bank=C,
            allowed_squared=2 ** (2 * C),
        ),
    )


def main():
    orbit, cycle = to_cycle(28)
    ds, D = discounted_depths(orbit, cycle)
    largest_pd = max(
        (
            dict(time=t, z=z, depth=d, D3=env)
            for t, (z, d, env) in enumerate(zip(orbit, ds, D))
            if env == 3 * d
        ),
        key=lambda row: row['z'],
    )
    pools = {str(W): portfolio(27, W) for W in (0, 3, 6, 9, 12, 1000)}
    require(
        max(
            (
                to_cycle(m + 1)[0][t]
                for m in range(1, 27)
                for t in range(len(to_cycle(m + 1)[0]))
            )
        )
        == 81,
        'max((to_cycle(m + 1)[0][t] for m in range(1, 27) for t in range(len(to_cycle(m + 1)[0])))) == 81',
    )
    require(largest_pd['z'] > 81, "largest_pd['z'] > 81")
    source_records = records(28)
    control5_records = records(3 * 13 + 1, multiplier=5)
    minus, mc = to_cycle(4, sign=-1)
    require(minus == [4, 6, 9] and mc == 0, 'minus == [4, 6, 9] and mc == 0')
    require(
        Q(3, 2) ** 2 * Q(1, 2) == Q(9, 8) > 1, 'Q(3, 2) ** 2 * Q(1, 2) == Q(9, 8) > 1'
    )
    out = dict(
        source=27,
        source_cycle_start=cycle,
        largest_pd=largest_pd,
        complete_smaller_portfolios=pools,
        source_records=source_records,
        source_crossings=first_crossings(28),
        coupled_height_clock=coupled_height_clock(27),
        guarded_reflections=guarded_reflections(27),
        control5_records=control5_records,
        control_minus=dict(cycle=minus, product='9/8'),
    )
    return out
