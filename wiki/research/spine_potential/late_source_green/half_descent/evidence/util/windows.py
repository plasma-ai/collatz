"""Independent symbolic inventories for the paid-window and late-head split."""

from collections import Counter

from heads import half_descent, need, step


def window_inventory(m, horizon):
    direct = Counter()
    x, odds = m, 0
    for t in range(horizon + 1):
        direct[(m, t, odds)] += 1
        odds += x % 2
        x = step(x)

    paid, late, core = Counter(), Counter(), Counter()
    n, clock, prefix_odds = m, 0, 0
    while clock <= horizon:
        sigma, endpoint, reset_odds, _ = half_descent(n)
        length = horizon - clock + 1
        if sigma is not None:
            length = min(length, sigma)
        h = n.bit_length() - 1
        paid_length = length if n == 1 else min(length, h)
        x, local_odds = n, 0
        for j in range(paid_length):
            dest = core if n == 1 else paid
            dest[(m, clock + j, prefix_odds + local_odds)] += 1
            local_odds += x % 2
            x = step(x)
        if n > 1 and length > h:
            # Start afresh at the actual window endpoint; retain the original
            # head threshold n/2 and the incoming coefficient's odd count.
            need(sigma is None or sigma > h, "late atom cannot be a reset endpoint")
            z, boundary_odds = x, local_odds
            tail_odds = 0
            for j in range(length - h):
                need(2 * z > n, "late atom retains its original head threshold")
                late[(m, clock + h + j, prefix_odds + boundary_odds + tail_odds)] += 1
                tail_odds += z % 2
                z = step(z)
        if sigma is None or clock + sigma > horizon:
            break
        clock += sigma
        prefix_odds += reset_odds
        n = endpoint
    need(direct == paid + late + core, ("complete labelled window inventory", m, horizon))


def run(parameters):
    for n, duration, endpoint, odds in parameters['first_half_descents']:
        need(half_descent(n)[:3] == (duration, endpoint, odds), ("retained first reset", n))
    for n in parameters['finite_window_sources']:
        for horizon in parameters['finite_window_horizons']:
            window_inventory(n, horizon)
